import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta


# Define supported timeframes and their corresponding resampling rules
resample_timeframes = {
    "5M": "5min",
    "15M": "15min",
    "1H": "1H",
    "4H": "4H",
    "1D": "1D"
}

# Hour schedule (5-hour gaps) so we can check different hours on different days
hour_schedule = {
    0: 0,    # Monday → 00:00
    1: 5,    # Tuesday → 05:00
    2: 10,   # Wednesday → 10:00
    3: 15,   # Thursday → 15:00
    4: 20,   # Friday → 20:00
}

# Timeframes with corresponding timeframe constants for metatrader
timeframes = {
    "1M": mt5.TIMEFRAME_M1,
    "5M": mt5.TIMEFRAME_M5,
    "15M": mt5.TIMEFRAME_M15,
    "1H": mt5.TIMEFRAME_H1,
    "4H": mt5.TIMEFRAME_H4,
    "1D": mt5.TIMEFRAME_D1,
}

# Start dates for getting yearly data, only used in get_metatrader_data
start_dates = {
    2018: '2018-01-01 00:00:00',
    2019: '2019-01-01 00:00:00',
    2020: '2020-01-01 00:00:00',
    2021: '2021-01-01 00:00:00',
    2022: '2022-01-01 00:00:00',
    2023: '2023-01-01 00:00:00',
    2024: '2024-01-01 00:00:00'
}

# End dates for getting yearly data, only used in get_metatrader_data
end_dates = {
    2018: '2018-12-31 23:59:59',
    2019: '2019-12-31 23:59:59',
    2020: '2020-12-31 23:59:59',
    2021: '2021-12-31 23:59:59',
    2022: '2022-12-31 23:59:59',
    2023: '2023-12-31 23:59:59',
    2024: '2024-12-31 23:59:59'
}


#PART 1: GET + TRANSFROM DATA FUNCTIONS

# Transforms 1M data to new
def transform_1M_data(df, tf_label):
    if tf_label not in resample_timeframes:
        raise ValueError(f"❌ Invalid timeframe. Choose from: {', '.join(resample_timeframes)}")

    new_timeframe = resample_timeframes[tf_label]

    # Rename columns so I can resample timeframe
    df.rename(columns={
        'Open': 'open',
        'High': 'high',
        'Low': 'low',
        'Close': 'close',
    }, inplace=True)

    # Removes time column as index so I can change it
    df.reset_index(inplace=True)

    # Convert to datetime only if needed
    if not pd.api.types.is_datetime64_any_dtype(df["time"]):
        df["time"] = pd.to_datetime(df["time"])

    if df.index.name != 'time':
        df.set_index("time", inplace=True)

    # Change timeframe with pandas
    ohlc_df = df.resample(new_timeframe).agg({
        "open": "first",
        "high": "max",
        "low": "min",
        "close": "last"
    }).dropna()

    # Rename back to right column names
    ohlc_df.rename(columns={
        'open': 'Open',
        'high': 'High',
        'low': 'Low',
        'close': 'Close',
    }, inplace=True)

    return ohlc_df


# Sets the right columns of bar data
def transform_bars_data(df):
    # Set column 'time' as index after transforming it to datetime datatype
    df['time'] = pd.to_datetime(df['time'])
    df.set_index('time', inplace=True)

    # Rename columns to correspond with the column names backtesting.py needs
    df.rename(columns={
        'open': 'Open',
        'high': 'High',
        'low': 'Low',
        'close': 'Close',
        'real_volume': 'Volume'
    }, inplace=True)

    return df[['Open', 'High', 'Low', 'Close', 'Volume']]


# Transfroms tick data into 1M data and sets the right column
def transform_tick_data(df):
    # Set column 'time' as index after transforming it to datetime datatype
    df["time"] = pd.to_datetime(df["time"])
    df.set_index("time", inplace=True)

    # Create 1-minute OHLC bars using bid price
    df = df['bid'].resample('1min').ohlc()
    df = df.dropna(how='all')

    # Rename columns to correspond with the column names backtesting.py needs
    df.rename(columns={
        'open': 'Open',
        'high': 'High',
        'low': 'Low',
        'close': 'Close',
    }, inplace=True)

    return df


# This gets ticks_bookdepth from a symbol which indicates if you can only get tick data or only bar data from metatrader
def get_bookdepth_symbol(symbol):
    symbol_info = mt5.symbol_info(symbol)
    if symbol_info is None:
        print(f"⚠️ Symbol info for '{symbol}' not found.")
    else:
        ticks_bookdepth = symbol_info.ticks_bookdepth
        return ticks_bookdepth



# Gets either tick or bar data from metatrader
def get_metatrader_data(symbol, start_date, end_date, bookdepth, timeframe):
    converted_timeframe = timeframes[timeframe]
    # Convert to datetime format
    df = pd.DataFrame()
    from_date = datetime.strptime(start_date, '%Y-%m-%d %H:%M:%S')
    to_date = datetime.strptime(end_date, '%Y-%m-%d %H:%M:%S')


    def fetch_bars_data(start, end):
        if bookdepth == 0:
            # request candle data
            return mt5.copy_rates_range(symbol, converted_timeframe, start, end)
        else:
            print("Ticks_bookdepth is invalid.")
            return []


    if bookdepth > 0:
        # Request tick data
        ticks = mt5.copy_ticks_range(symbol, from_date, to_date, mt5.COPY_TICKS_ALL)
        df = pd.DataFrame(ticks)

    # If we get bar data and the timeframe is M1 or M5 we split the year into 12 parts
    elif bookdepth == 0 and converted_timeframe in [mt5.TIMEFRAME_M1, mt5.TIMEFRAME_M5]:
        dataframes = []

        current_start = from_date
        for _ in range(12):  # 12 chunks * 1 month = 12 months
            current_end = current_start + relativedelta(months=2)
            if current_end > to_date:
                current_end = to_date

            data_chunk = fetch_bars_data(current_start, current_end)
            df_chunk = pd.DataFrame(data_chunk)
            dataframes.append(df_chunk)

            current_start = current_end

        df = pd.concat(dataframes, ignore_index=True)

    elif bookdepth == 0:
        # Request tick data
        bars = fetch_bars_data(from_date, to_date)
        df = pd.DataFrame(bars)


    if not df.empty:
         df['time'] = pd.to_datetime(df['time'], unit='s')
    return df




# PART 2: FUNCTIONS THAT CHECK AVAILABILITY TICK DATA LAST 7 YEARS

def check_week_success(symbol, week_start):
    success_days = 0

    for weekday in range(5):  # Monday to Friday
        check_day = week_start + timedelta(days=weekday)
        hour = hour_schedule[weekday]
        check_time = datetime(check_day.year, check_day.month, check_day.day, hour, 0, 0)
        to_time = check_time + timedelta(minutes=3)

        if check_time > datetime.now():
            continue  # Skip future

        ticks = mt5.copy_ticks_range(symbol, check_time, to_time, mt5.COPY_TICKS_ALL)
        tick_count = len(ticks) if ticks is not None else 0

        if tick_count > 5:
            success_days += 1

    return success_days >= 3  # Week is successful if ≥3 days have >5 ticks

def check_year_quality_ticks(symbol, year):
    print(f"\n📅 Checking year {year} for tick data quality...")
    success_weeks = 0
    current = datetime(year, 1, 1)

    while current.year == year:
        week_start = current - timedelta(days=current.weekday())
        if check_week_success(symbol, week_start):
            success_weeks += 1
        current += timedelta(weeks=1)

    print(f"\n✅ {success_weeks} successful weeks found in {year}")
    if success_weeks >= 45:
        print(f"🎉 Year {year} is a SUCCESS")
        return True
    else:
        print(f"⚠️  Year {year} is a FAILURE")
        return False


def find_available_timeperiod_ticks(symbol):
    print("\n🔍 Searching for available data from 2024 back to 2018...")
    current = datetime(2024, 12, 31)
    first_found = None
    oldest_found = None

    while current >= datetime(2018, 1, 1):
        week_start = current - timedelta(days=current.weekday())
        #print(f"🗓️  Checking week starting {week_start.strftime('%Y-%m-%d')}...")

        if check_week_success(symbol, week_start):
            if not first_found:
                first_found = week_start  # Closest to 2024-12-31
            oldest_found = week_start  # This will be updated every time

        current -= timedelta(weeks=1)

    if first_found:
        print(f"\n✅ Newest available week found: {first_found.strftime('%Y-%m-%d')}")

    if oldest_found:
        print(f"📌 Oldest available week found: {oldest_found.strftime('%Y-%m-%d')}")
    else:
        print(f"\n❌ No successful week found between 2018 and 2024 for symbol {symbol}.")

    print("⚠️ This goes for all timeframes!")




#PART 3: FUNCTIONS THAT CHECK AVAILABILITY BARS DATA LAST 7 YEARS

valid_years = list(range(2018, 2025))
valid_timeframes = list(timeframes.keys())

# Helper: check if one week has usable bars
def is_week_successful(symbol, tf_value, start_time, end_time):
    bars = mt5.copy_rates_range(symbol, tf_value, start_time, end_time)
    return bars is not None and len(bars) > 1

# Check entire year for at least 45 good weeks
def check_year_quality_bars(symbol, year, tf_label):
    print(f"\n📅 Checking {year} data quality for timeframe {tf_label}...")
    tf_value = timeframes[tf_label]
    current = datetime(year, 1, 1)
    end_of_year = datetime(year, 12, 31)
    step = timedelta(weeks=1)

    successful_weeks = 0

    while current <= end_of_year:
        week_end = current + step
        if is_week_successful(symbol, tf_value, current, week_end):
            successful_weeks += 1
        current = week_end

    print(f"✅ {successful_weeks}/52 successful weeks for {tf_label}")
    return successful_weeks >= 45


# Find earliest and latest usable weeks scanning forward from 2018 to 2024
def find_available_timeperiod_bars(symbol, tf_label):
    print(f"\n🔍 Scanning usable weeks for timeframe {tf_label}...")
    tf_value = timeframes[tf_label]
    step = timedelta(weeks=1)
    current = datetime(2018, 1, 1)
    end_date = datetime(2024, 12, 31)

    oldest_found = None
    newest_found = None

    while current <= end_date:
        week_end = current + step
        if is_week_successful(symbol, tf_value, current, week_end):
            if not oldest_found:
                oldest_found = current
            newest_found = current
        current += step


    if newest_found:
        print(f"\n✅ Newest available week found: {newest_found.strftime('%Y-%m-%d')}")

    if oldest_found:
        print(f"📌 Oldest available week found: {oldest_found.strftime('%Y-%m-%d')}")
    else:
        print(f"\n❌ No successful week found between 2018 and 2024 for symbol {symbol}.")

    print("🔁 You can try a different timeframe!")







