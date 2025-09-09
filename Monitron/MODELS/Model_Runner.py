import sys
import pandas as pd
import json
from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from backtesting.test import SMA
import ta
import builtins



# Args: strategy.py, data.csv, cash, commission, graph_name
strategy_file = sys.argv[1]         # e.g. my_strategy.py
data_file = sys.argv[2]             # e.g. data.csv
cash = int(sys.argv[3])             # e.g. 10000
commission = float(sys.argv[4])     # e.g. 0.002
graph_name = sys.argv[5]            # e.g.


# Load data
df = pd.read_csv(data_file, parse_dates=["time"], index_col="time")


# Redefine __builtins__ so user code can't use open, __import__, eval, exec, compile, ...
safe_builtins = {
    # Basic data types and constructors
    'int': int,
    'float': float,
    'str': str,
    'bool': bool,
    'list': list,
    'dict': dict,
    'set': set,
    'tuple': tuple,

    # Common functions
    'abs': abs,
    'min': min,
    'max': max,
    'sum': sum,
    'len': len,
    'range': range,
    'print': print,

    # Type and class support
    'type': type,
    'isinstance': isinstance,
    'issubclass': issubclass,
    '__build_class__': builtins.__build_class__,
    '__name__': '__main__',

    # Common exceptions
    'Exception': Exception,
    'ValueError': ValueError,
    'TypeError': TypeError,
    'IndexError': IndexError,
    'KeyError': KeyError,
    'AttributeError': AttributeError,
    'StopIteration': StopIteration,

    # Utility
    'property': property,
}



# Setup globals for user code execution:
# - Restrict built-ins to safe subset to prevent unsafe operations
# - Preload commonly used modules and classes for convenience
exec_globals = {
    '__builtins__': safe_builtins,
    "Strategy": Strategy,
    "SMA": SMA,
    "crossover": crossover,
    "ta": ta,
    "pd": pd,
}

with open(strategy_file) as f:
    code = f.read()
exec(code, exec_globals)


# Get user strategy class
user_class = None
for v in exec_globals.values():
    if isinstance(v, type) and issubclass(v, Strategy) and v is not Strategy:
        user_class = v
        break

if not user_class:
    raise ValueError("No valid strategy class found.")



# Run backtest
bt = Backtest(df, user_class,
              cash=cash, commission= 0.000,
              exclusive_orders=True)

output = bt.run()


# Extra result calculations on data of each trade
df_trades = output._trades.copy()


# Calculate Gross Profit (sum of positive PnL values)
gross_profit = df_trades.loc[df_trades["PnL"] > 0, "PnL"].sum()

# Calculate Gross Loss (sum of negative PnL values, converted to positive)
gross_loss = abs(df_trades.loc[df_trades["PnL"] < 0, "PnL"].sum())


# Filter profitable trades (PnL > 0)
profitable_trades = df_trades[df_trades["PnL"] > 0]["PnL"]

# Filter losing trades (PnL < 0)
losing_trades = df_trades[df_trades["PnL"] < 0]["PnL"]


# Calculate average profit (mean of profitable trades)
average_profit = profitable_trades.mean() if not profitable_trades.empty else 0

# Calculate average loss (mean of losing trades)
average_loss = losing_trades.mean() if not losing_trades.empty else 0


# Calculate most profitable trade
best_trade = df_trades["PnL"].max()

# Calculate worst trade
worst_trade = df_trades["PnL"].min()


# Calculate the total commission that is paid in dollars
final_equity = float(output["Equity Final [$]"])


df_trades["EntryCommission"] = df_trades["Size"].abs() * df_trades["EntryPrice"] * commission
df_trades["ExitCommission"] = df_trades["Size"].abs() * df_trades["ExitPrice"] * commission

# Total per trade
df_trades["TradeCommission"] = df_trades["EntryCommission"] + df_trades["ExitCommission"]

# Sum of all commissions
commissions_total = df_trades["TradeCommission"].sum()



# Add extra values to ouptu
output["Equity Final [$]"] = float(output["Equity Final [$]"]) - commissions_total
output["Commissions [$]"] = commissions_total
output["Gross Profit"] = gross_profit
output["Gross Loss"] = gross_loss
output["Average Profit"] = average_profit
output["Average Loss"] = average_loss
output["Best Trade"] = best_trade
output["Worst Trade"] = worst_trade

# Removes unnecessary data and rounds up floats
clean_output = output.drop(labels=["_strategy", "_equity_curve", "_trades"], errors="ignore")
clean_output = clean_output.apply(lambda x: round(x, 3) if isinstance(x, (int, float)) else x)
clean_output = clean_output.fillna(0)

bt.plot(filename=f"data/{graph_name}.html", resample = False)


# Output result as JSON string (stdout)
print(json.dumps(clean_output.astype(str).to_dict()))