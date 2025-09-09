from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QLabel, QPushButton,
    QHBoxLayout, QComboBox
)

from MODELS.Model_Table import TableModel


class StrategyOverviewView(BaseView):
    def __init__(self, data, media_path):
        super().__init__()
        self.is_favoriet = False  # 🧡 Onthoudt of de knop aan of uit staat
        self.media_path = media_path
        self.backtests_data = data
        self.init_ui()


    def init_ui(self):
        layout = self.default_layout  # 📦 Layout = verticale stapel waar alles onder elkaar komt


        # 📛 Titel bovenaan het scherm
        title = QLabel("📊 Strategieoverzicht")
        title.setStyleSheet("font-size: 24px; color: #1a1a1a;")
        layout.addWidget(title)

        # 🔍 Filterbalk – keuzeopties voor sorteren/filtreren
        filter_layout = QHBoxLayout()

        self.combo_timeframe = QComboBox()
        self.combo_timeframe.addItem("⏳ Timeframe")
        self.combo_timeframe.addItems(["15M", "1H", "4H", "1D"])
        filter_layout.addWidget(self.combo_timeframe)

        self.combo_symbool = QComboBox()
        self.combo_symbool.addItem("🪙 Symbool")
        self.combo_symbool.addItems(["BTC", "ETH", "ADA", "XRP"])
        filter_layout.addWidget(self.combo_symbool)

        self.combo_datum = QComboBox()
        self.combo_datum.addItem("📅 Jaar")
        self.combo_datum.addItems(["2018", "2019", "2020", "2021", "2022", "2023"])
        filter_layout.addWidget(self.combo_datum)

        self.combo_strategie = QComboBox()
        self.combo_strategie.addItem("📈 Strategie")
        self.combo_strategie.addItems(["Strategie A", "Strategie B", "Strategie C"])
        filter_layout.addWidget(self.combo_strategie)



        # ⭐ Favoriet-knop – om een strategie te markeren
        self.btn_favoriet = QPushButton("⭐ Toon favorieten")
        self.btn_favoriet.setCheckable(True)
        self.btn_favoriet.setStyleSheet(self.get_fav_stylesheet(False))
        self.btn_favoriet.clicked.connect(self.toggle_favoriet)
        filter_layout.addWidget(self.btn_favoriet)

        layout.addLayout(filter_layout)


        # Column names for the table
        backtests_table_columns = [
            "Strategie",  # name_strategy
            "Symbool",  # symbol
            "Jaar",  # year
            "Timeframe",  # timeframe
            "# Trades",  # number_of_trades
            "Win %",  # win_rate_percent
            "Winst Factor",  # profit_factor
            "Bruto Winst",  # gross_profit
            "Bruto Verlies",  # gross_loss
            "Commissie $",  # commissions in dollar
            "Startbedrag",  # equity_start
            "Eindsaldo",  # equity_final_dollar
            "Opbrengst %",  # return_percent
            "HODL %",  # buy_hold_return_percent
            "Commissie %",  # commission in percentage
            "",  # html graph buttons
            "",  # favorite buttons
            ""  # delete buttons
        ]

        # 📊 Tabel
        self.backtests_table = TableModel(
            data = self.backtests_data,
            start_display = 1, # Index of first visible data column
            end_display = 15,  # Index of last visible data column before graph + favorite + delete buttons
            column_names = backtests_table_columns,
            show_graph_button = True,
            show_favorite_button = True,
            media_path= self.media_path
        )

        # Add table to layout
        layout.addWidget(self.backtests_table.table)




    # ⭐ Wissel de favorietstatus en verander stijl
    def toggle_favoriet(self):
        self.is_favoriet = not self.is_favoriet
        self.btn_favoriet.setStyleSheet(self.get_fav_stylesheet(self.is_favoriet))


    # 🎨 Stijl aanpassen afhankelijk van de status van favoriet
    def get_fav_stylesheet(self, actief):
        if actief:
            return """
                QPushButton {
                    background-color: #ffeb3b;
                    color: black;
                    font-weight: bold;
                    border-radius: 6px;
                    padding: 6px 12px;
                }
                QPushButton:hover {
                    background-color: #fdd835;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #f0f0f0;
                    color: #555;
                    border-radius: 6px;
                    padding: 6px 12px;
                }
                QPushButton:hover {
                    background-color: #ddd;
                }
            """


