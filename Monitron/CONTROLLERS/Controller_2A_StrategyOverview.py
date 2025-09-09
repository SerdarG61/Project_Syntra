

class StrategyOverviewController:
    def __init__(self, modeldatabase, view2a):
        self.modeldatabase = modeldatabase
        self.view2a = view2a

        # Connect to the signals that the table in view 2A sends
        self.view2a.backtests_table.delete_row_signal.connect(self.handle_delete_backtest)
        self.view2a.backtests_table.add_favorite_signal.connect(self.handle_add_favorite)
        self.view2a.backtests_table.remove_favorite_signal.connect(self.handle_remove_favorite)


    def handle_delete_backtest(self, backtestid):
        print(f"Backtest {backtestid} is deleted! ")
        self.modeldatabase.delete_backtest(backtestid)

    def handle_add_favorite(self, backtestid):
        print(f"Backtest {backtestid} is added to favorites!")
        self.modeldatabase.add_favorite_backtest(backtestid)

    def handle_remove_favorite(self, backtestid):
        print(f"Backtest {backtestid} is removed from favorites!")
        self.modeldatabase.remove_favorite_backtest(backtestid)
