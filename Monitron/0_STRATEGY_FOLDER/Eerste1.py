
class EMACross(Strategy):
    def init(self):
        close = self.data.Close

        # Wrap x as pd.Series inside the lambda
        self.ema20 = self.I(lambda x: ta.trend.EMAIndicator(pd.Series(x), window=20).ema_indicator(), close)
        self.ema50 = self.I(lambda x: ta.trend.EMAIndicator(pd.Series(x), window=50).ema_indicator(), close)

    def next(self):
        if self.ema20[-2] < self.ema50[-2] and self.ema20[-1] > self.ema50[-1]:
            self.buy()
        elif self.ema20[-2] > self.ema50[-2] and self.ema20[-1] < self.ema50[-1]:
            self.sell()
