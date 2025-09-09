from MODELS.Model_Metatrader import *
from MODELS.Model_Game import start_game
import os
import subprocess
import json
import pandas as pd
import threading



class ManualBacktestController:
    def __init__(self, modeldata, modeldatabase, view1a):
        self.modeldata = modeldata
        self.modeldatabase = modeldatabase
        self.view1a = view1a

        self.happy_photo = os.path.join(self.modeldata.media_folder_path, "elon_happy.png")
        self.sad_photo = os.path.join(self.modeldata.media_folder_path, "elon_sad.png")
        self.df = pd.DataFrame()

        # Connect button start of view 1A to run a backtest
        self.view1a.start_button.clicked.connect(self.manual_run)

        # Connect to signal emitted from modeldata by controller1B
        self.modeldata.auto_run.connect(self.handle_auto_run)

        # Clear the old items in combobox strategies
        self.view1a.combo_strategie.clear()
        # Add the new items
        self.view1a.combo_strategie.addItems(self.modeldata.strategies_list)


    def manual_run(self):
        user_inputs = self.get_user_input()
        self.run_backtest(user_inputs)

    def handle_auto_run(self, data_dict):
        self.run_backtest(data_dict)


    # Get user inputs from view1A
    def get_user_input(self):
        user_input = {
            "strategy" : self.view1a.combo_strategie.currentText(),
            "symbol" : self.view1a.combo_symbool.currentText(),
            "year": self.view1a.combo_jaar.currentText(),
            "timeframe" : self.view1a.combo_timeframe.currentText(),
            "cash" : self.view1a.input_startwaarde.text(),
            "commission" : self.view1a.input_commissie.text()
        }
        return user_input



    # Function to get data either from local data folder or import from metatrader
    def get_data(self, user_input):
        filepath = self.modeldata.check_local_exact_data(user_input['symbol'], user_input['year'], user_input['timeframe'])
        filepath_1M = ""
        self.df = pd.DataFrame()
        tick_bookdepth = -1

        start = start_dates[int(user_input["year"])]
        end = end_dates[int(user_input["year"])]


        # First we check if the data we need is already available on this computer in the data folder
        if filepath:
            # If the exact symbol, year and timeframe is locally available get this data from the csv
            self.df = pd.read_csv(filepath, parse_dates=["time"], index_col="time")

            print("✅ Data is available on this computer!")


        else:
            # If the symbol, year data with 1-minute timeframe is locally available we can transform this to the needed timeframe
            filepath_1M = self.modeldata.check_local_1M_data(user_input['symbol'], user_input['year'])
            if filepath_1M:
                self.df = pd.read_csv(filepath_1M, parse_dates=["time"], index_col="time")

                self.df = transform_1M_data(self.df, user_input["timeframe"])
                print("🔄 Data is locally available and is being converted to the right timeframe!")
                self.modeldata.save_symbol_data(self.df,user_input['symbol'],user_input['year'],user_input['timeframe'])



        # If the data is not locally available we check if we can import the right data from Metatrader
        if self.df.empty and mt5.initialize():
            print("Data not available on this computer!")
            print("Getting data from Metatrader...")
            tick_bookdepth = get_bookdepth_symbol(user_input['symbol'])

            # If the tick_bookdepth of a specific symbol is equal to zero we can only get bar data from Metatrader
            if tick_bookdepth == 0:
                # Check if the specified year and symbol we want to get data from is available
                is_success_bars = check_year_quality_bars(user_input['symbol'], int(user_input['year']), user_input['timeframe'])

                # If the data is available save it to data folder
                if is_success_bars:
                    # Get bars data from Metatrader
                    self.df = get_metatrader_data(user_input["symbol"],start,end,tick_bookdepth, user_input['timeframe'])

                    # Transform the df to have the right columns needed for a backtest
                    self.df = transform_bars_data(self.df)

                    # Save data to data folder
                    self.modeldata.save_symbol_data(self.df,user_input["symbol"], user_input['year'], user_input['timeframe'])


                # If the bar data you want is not available we check how for back we can get data for the specified symbol and timeframe combo
                else:
                    find_available_timeperiod_bars(user_input['symbol'], user_input['timeframe'])


            # If the tick_bookdepth is greater than zero we can only get tick_data from Metatrader
            elif tick_bookdepth > 0:
                # Check if the specified year and symbol we want to get data from is available
                is_success_ticks = check_year_quality_ticks(user_input['symbol'], int(user_input['year']))

                # If the data is available save it to data folder
                if is_success_ticks:
                    # Get the tick data from Metatrader
                    self.df = get_metatrader_data(user_input["symbol"], start, end, tick_bookdepth, '1M')

                    # Transform the tick data to a 1M timeframe and give the right columns needed for a backtest
                    self.df = transform_tick_data(self.df)

                    # Save the 1M data
                    self.modeldata.save_symbol_data(self.df, user_input["symbol"], user_input['year'], "1M")

                    # If the user chose another timeframe transform the 1M timeframe accordingly and save the data
                    if user_input["timeframe"] != "1M":
                        self.df = transform_1M_data(self.df, user_input['timeframe'])
                        self.modeldata.save_symbol_data(self.df,user_input["symbol"], user_input['year'], user_input['timeframe'])


                # If the tick data you want is not available we check how for back we can get data for the specified symbol and timeframe combo
                else:
                    find_available_timeperiod_ticks(user_input['symbol'])

        return self.df



    def add_new_suggestions(self, strategy, symbol, input_year, input_timeframe):
        timeframe = ['1M', '5M', '15M', '1H', '4H', '1D']
        year =  ['2018', '2019', '2020', '2021', '2022', '2023', '2024']
        for tf in timeframe:
            for yr in year:
                if(yr == input_year and tf == input_timeframe):
                    self.modeldatabase.add_suggestion(strategy, symbol, tf, yr, 1)
                else:
                    self.modeldatabase.add_suggestion(strategy, symbol, tf, yr, 0)

    def run_game(self):
        start_game(self.happy_photo, self.sad_photo)



    def run_backtest(self, user_input):
        print(f"Backtest: Strategy = {user_input['strategy']}, Symbol = {user_input['symbol']}, Timeframe = {user_input['timeframe']}, Year = {user_input['year']}, Cash = {user_input['cash']}, Commission = {user_input['commission']}")
        suggestion = None

        #Step 0: Easter Egg
        if user_input['cash'] == '777':
            # Start the Tkinter game in a new thread
            threading.Thread(target=self.run_game, daemon=True).start()
            return


        #Step 1: get symbol data
        self.df = pd.DataFrame()
        self.df = self.get_data(user_input)

        if self.df is None or self.df.empty:
            print("Can't run a backtest, there is no symbol data!")
            if 'id' in user_input:
                suggestion = user_input['id']
                self.modeldatabase.complete_suggestion(suggestion)
            return


        #Step 2: set symbol data for the backtest in user folder in file Symbol_Data.csv
        data_path = os.path.join(self.modeldata.user_folder_path,"Symbol_Data.csv")
        self.df.to_csv(data_path, index=True)


        #Step 3: choose right (unique) graph name
        next_backtest_id = self.modeldatabase.get_next_backtestid()
        graph_name = f"{user_input['strategy']}_{user_input['symbol']}_{user_input['year']}_{user_input['timeframe']}_{next_backtest_id[0]}"


        #Step 4: get right variables to give to Docker which will run Model_Runner
        strategy_file = f"{user_input['strategy']}.py"
        data_file = "Symbol_Data.csv"
        start_cash = user_input['cash']
        commission = float(user_input['commission']) / 100


        #Step 5: Run potentially dangerous user code in Docker container and capture JSON output
        cmd = [
            "docker", "run", "--rm",
            "-v", self.modeldata.strategy_folder_path + ":/app/strategies",
            "-v", os.path.abspath(self.modeldata.user_folder_path) + ":/app/data",
            "backtest-sandbox",
            "python", "Model_Runner.py",
            f"/app/strategies/{strategy_file}", f"/app/data/{data_file}", start_cash, str(commission), graph_name
        ]


        # Step 6: get raw results from Docker and filter these
        print("\n🚀 Running strategy in Docker...")
        result_json = subprocess.check_output(cmd, text=True)

        # result_json is your raw output string from subprocess.check_output
        lines = result_json.strip().splitlines()

        # Filter raw output: Find the last line that looks like JSON
        json_line = None
        for line in reversed(lines):
            if line.startswith("{") and line.endswith("}"):
                json_line = line
                break

        if json_line is None:
            raise ValueError("No JSON found in output")

        # Transform results from jason into a dictionary
        result_dict = json.loads(json_line)


        if result_dict:
            print(f"🎉 Backtest {graph_name} is a SUCCESS!")


        # Step 7: check --> complete or add suggestion
        if not suggestion:
            suggestion = self.modeldatabase.check_suggestion(user_input['strategy'], user_input['symbol'], user_input['timeframe'], user_input['year'])
        if suggestion:
            print()
            if suggestion[0]['done'] == 0:
                self.modeldatabase.complete_suggestion(suggestion[0]['suggestion_id'])
                print("✅ Completed possible suggestion!")

            if suggestion[0]['done'] == 1:
                print("Backtest has already been run!")
        else:
            self.add_new_suggestions(user_input['strategy'], user_input['symbol'], user_input['year'], user_input['timeframe'])
            print("Adding new suggestions!")


        # Step 8: add results to the database
        self.modeldatabase.add_backtest(result_dict, user_input["strategy"], user_input["symbol"], user_input["timeframe"], user_input["year"], graph_name, float(commission)*100, int(start_cash))







