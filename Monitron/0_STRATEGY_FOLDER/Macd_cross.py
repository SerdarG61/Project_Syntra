
class MACDCrossStrategy(Strategy):
    def init(self):
        close = self.data.Close
        self.macd = self.I(lambda x: ta.trend.MACD(pd.Series(x)).macd(), close)
        self.signal = self.I(lambda x: ta.trend.MACD(pd.Series(x)).macd_signal(), close)

    def next(self):
        if self.macd[-2] < self.signal[-2] and self.macd[-1] > self.signal[-1]:
            self.buy()
        elif self.macd[-2] > self.signal[-2] and self.macd[-1] < self.signal[-1]:
            self.sell()
