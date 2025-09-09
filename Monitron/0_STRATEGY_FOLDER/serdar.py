
class RSIStrategy(Strategy):
    def init(self):
        close = self.data.Close
        self.rsi = self.I(lambda x: ta.momentum.RSIIndicator(pd.Series(x), window=14).rsi(), close)

    def next(self):
        if self.rsi[-2] < 30 and self.rsi[-1] > 30:
            self.buy()
        elif self.rsi[-2] > 70 and self.rsi[-1] < 70:
            self.sell()
