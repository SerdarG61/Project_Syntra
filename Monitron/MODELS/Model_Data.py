import os
from PyQt6.QtCore import QObject, pyqtSignal



class ModelData(QObject):
    auto_run = pyqtSignal(dict)

    def __init__(self, userid):
        super().__init__()
        self.userid = str(userid)
        self.base_path = self.get_base_path()
        self.data_folder_path = self.get_data_folder_path()
        self.user_folder_path = self.get_user_folder_path()
        self.strategy_folder_path = self.get_strategy_folder_path()
        self.media_folder_path = self.get_media_folder_path()
        print(self.media_folder_path)


        self.strategies_list = []
        self.users_list = []
        self.backtests_list = []
        self.suggestions_list = []
        self.predictions_list = []




    # Returns the parent folder of the current Main folder
    def get_base_path(self):
        current_path = os.getcwd()

        # Get parent directory path
        return os.path.dirname(current_path)



    def get_user_folder_path(self):
        path = os.path.join(self.base_path, "0_USER_FOLDER")
        path_user = os.path.join(path,self.userid)
        if os.path.isdir(path_user):
            return path_user
        else:
            print(f"The user {self.userid} has no folder!")
            if os.path.isdir(path):
                os.makedirs(path_user, exist_ok=True)
                print("New folder was made for the user!")
            else:
                print("There is no 0_USER_FOLDER!!")


    def get_data_folder_path(self):
        path = os.path.join(self.base_path,"0_DATA_FOLDER")
        if os.path.isdir(path):
            return path
        else:
            print("No DATA_FOLDER found!")


    def get_strategy_folder_path(self):
        path_strat = os.path.join(self.base_path, "0_STRATEGY_FOLDER")
        if os.path.isdir(path_strat):
            return path_strat
        else:
            print("The strategy folder is not found!")


    def get_media_folder_path(self):
        path_media = os.path.join(self.base_path, "0_MEDIA_FOLDER")
        if os.path.isdir(path_media):
            return path_media
        else:
            print(f"The media folder is not found!")


    # Looks for exact symbol_year_timeframe data locally saved in a csv file
    def check_local_exact_data(self, symbol, year, timeframe):
        filename = f"{symbol}_{year}_{timeframe}.csv"
        filepath = os.path.join(self.data_folder_path, filename)
        if os.path.isfile(filepath):
            return filepath
        else:
            return


    # Looks for right symbol_year_1M data locally saved to later transform into right timeframe
    def check_local_1M_data(self, symbol, year):
        filename_1M = f"{symbol}_{year}_1M.csv"
        filepath = os.path.join(self.data_folder_path, filename_1M)
        if os.path.isfile(filepath):
            return filepath
        else:
            return

    # Saves symbol data into data_folder
    def save_symbol_data(self,df,symbol,year,timeframe):
        new_data_file = f"{symbol}_{year}_{timeframe}.csv"
        new_data_path = os.path.join(self.data_folder_path, new_data_file)
        df.to_csv(new_data_path, index=True)





