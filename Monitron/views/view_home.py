from PyQt6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QComboBox, QFrame, QWidget, QListWidget
)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
import random
from datetime import datetime, timedelta
from mplfinance.original_flavor import candlestick_ohlc


class HomeView(QWidget):
    def __init__(self, switch_view_callback, is_admin=False):
        super().__init__()
        self.switch_view_callback = switch_view_callback
        self.is_admin = is_admin
        self.current_symbol = "AAPL"
        self.current_timeframe = "D1"
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)

        # 🔵 Blauwe bovenstrook
        topbar = QHBoxLayout()

        self.logout_button = QPushButton("⬅️ Uitloggen")
        self.logout_button.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: #d9534f;
                font-weight: bold;
                border: 1px solid #d9534f;
                border-radius: 6px;
                padding: 6px 12px;
            }
            QPushButton:hover {
                background-color: #d9534f;
                color: white;
            }
        """)
        topbar.addWidget(self.logout_button)
        topbar.addStretch()

        layout.addLayout(topbar)

        # 🔘 Navigatieknoppen
        button_data = [
            ("🔧 Manuele Backtest", 1),
            ("📊 Auto Backtest", 2),
            ("🧠 Strategieoverzicht", 3),
            ("📘 Voorspellingslijst", 4),
            ("🔬 Detailvoorspelling", 5),
            ("💾 Code toevoegen", 6)
        ]

        if self.is_admin == 1:
            button_data.append(("🛠️ Adminpanel", 7))

        btn_frame = QFrame()
        btn_layout = QHBoxLayout(btn_frame)

        for text, idx in button_data:
            btn = QPushButton(text)
            btn.clicked.connect(lambda _, i=idx: self.switch_view_callback(i))
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #007bff;
                    color: white;
                    padding: 10px;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    background-color: #0056b3;
                }
            """)
            btn_layout.addWidget(btn)

        layout.addWidget(btn_frame)

        # 📈 Chart + marketwatch
        chart_container = QFrame()
        chart_layout = QHBoxLayout(chart_container)

        market_watch_panel = QFrame()
        market_watch_panel.setFixedWidth(200)
        market_layout = QVBoxLayout(market_watch_panel)

        market_layout.addWidget(QLabel("📊 Market Watch"))
        self.symbol_list = QListWidget()
        self.symbol_list.addItems(["AAPL", "MSFT", "AMZN", "GOOGL"])
        self.symbol_list.itemClicked.connect(self.on_symbol_selected)
        market_layout.addWidget(self.symbol_list)

        market_layout.addWidget(QLabel("⏱ Timeframe"))
        self.timeframe_combo = QComboBox()
        self.timeframe_combo.addItems(["M1", "M5", "M15", "H1", "D1", "W1", "MN1"])
        self.timeframe_combo.currentTextChanged.connect(self.on_timeframe_changed)
        market_layout.addWidget(self.timeframe_combo)

        chart_layout.addWidget(market_watch_panel)

        chart_frame = QFrame()
        chart_inner_layout = QVBoxLayout(chart_frame)

        plt.style.use("seaborn-v0_8")
        self.fig = Figure(figsize=(8, 4), tight_layout=True)
        self.canvas = FigureCanvas(self.fig)
        self.ax = self.fig.add_subplot(111)
        chart_inner_layout.addWidget(self.canvas)

        chart_layout.addWidget(chart_frame)
        layout.addWidget(chart_container)

        self.load_chart_data()

    def on_symbol_selected(self, item):
        self.current_symbol = item.text()
        self.load_chart_data()

    def on_timeframe_changed(self, value):
        self.current_timeframe = value
        self.load_chart_data()

    def load_chart_data(self):
        self.ax.clear()
        try:
            data = self.get_sample_data(self.current_symbol, self.current_timeframe)
            if data.empty:
                self.ax.set_title("Geen data beschikbaar")
                self.canvas.draw()
                return

            data['Index'] = mdates.date2num(data['Date'])
            ohlc = data[['Index', 'Open', 'High', 'Low', 'Close']].values
            candlestick_ohlc(self.ax, ohlc, width=0.8, colorup='g', colordown='r')
            self.ax.set_title(f"{self.current_symbol} - {self.current_timeframe}")
            self.ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d %H:%M'))
            self.ax.grid(True)
            self.canvas.draw()
        except Exception as e:
            self.ax.set_title("Fout bij laden grafiek")
            self.canvas.draw()

    def get_sample_data(self, symbol, timeframe):
        base_price = {'AAPL': 175.0, 'MSFT': 300.0, 'AMZN': 120.0, 'GOOGL': 135.0}.get(symbol, 100.0)
        now = datetime.now()
        if timeframe == "M1":
            dates = [now - timedelta(minutes=i) for i in range(10, 0, -1)]
        elif timeframe == "M5":
            dates = [now - timedelta(minutes=i*5) for i in range(10, 0, -1)]
        else:
            dates = [now - timedelta(days=i) for i in range(10, 0, -1)]

        data = []
        price = base_price
        for date in dates:
            change = (random.random() - 0.5) * (0.02 * base_price)
            open_p = price
            close_p = price + change
            high = max(open_p, close_p) + random.random() * 0.005 * base_price
            low = min(open_p, close_p) - random.random() * 0.005 * base_price
            data.append({'Date': date, 'Open': open_p, 'High': high, 'Low': low, 'Close': close_p})
            price = close_p
        return pd.DataFrame(data)
