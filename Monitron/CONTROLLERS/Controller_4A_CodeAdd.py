import os


class CodeAddController:
    def __init__(self, modeldata, modeldatabase, view):
        self.modeldata = modeldata
        self.modeldatabase = modeldatabase
        self.view4A = view

        # Connect button add strategy
        self.view4A.add_button.clicked.connect(self.save_strategy)

    def get_user_input(self):
        user_inputs = {
        "code": self.view4A.code_input.toPlainText(),
        "name_strat":  self.view4A.input_naam.text().strip()
        }
        return user_inputs

    def save_strategy(self):
        user_inputs = self.get_user_input()

        if not user_inputs["name_strat"]:
            print("⚠️ Geef een naam op voor je strategie!")
            return

        if not user_inputs["code"].strip():
            print("⚠️ De strategiecode is leeg!")
            return


        # Sanitize name and get right path
        safe_name = "".join(c for c in user_inputs["name_strat"] if c.isalnum() or c == '_')
        strategy_file = os.path.join(self.modeldata.strategy_folder_path, f"{safe_name}.py")


        try:
            with open(strategy_file, "w", encoding="utf-8") as f:
                f.write(user_inputs["code"])
            print(f"✅ Strategie opgeslagen als: {strategy_file}")
        except Exception as e:
            print(f"❌ Fout bij opslaan: {e}")

        self.add_new_suggestions(safe_name)



    def add_new_suggestions(self, strategy):
        symbol = "NKE"
        timeframe = ['1M', '5M', '15M', '1H', '4H', '1D']
        year =  ['2018', '2019', '2020', '2021', '2022', '2023', '2024']
        for tf in timeframe:
            for yr in year:
                    self.modeldatabase.add_suggestion(strategy, symbol, tf, yr, 0)
