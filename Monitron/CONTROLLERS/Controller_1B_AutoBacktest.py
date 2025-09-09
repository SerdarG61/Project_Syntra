

class AutoBacktestController:
    def __init__(self, modeldata, modeldatabase, view1b):
        self.modeldata = modeldata
        self.modeldatabase = modeldatabase
        self.view1b = view1b
        self.view1b.start_btn.clicked.connect(self.handle_start)


    def handle_start(self):
        info = []
        info = self.view1b.remove_selected_rows()

        for automatic in info:
            key_map = {
            'strategie': 'strategy',
            'symbool': 'symbol',
            'datum' : 'year',
            }
            new_data = {key_map.get(k, k): v for k, v in automatic.items()}
            new_data["commission"] = "0.0"
            new_data["cash"] = "10000"

            self.modeldata.auto_run.emit(new_data)


