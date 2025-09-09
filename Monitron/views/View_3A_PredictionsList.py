from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QLabel, QPushButton,
    QHBoxLayout, QVBoxLayout, QComboBox, QLineEdit, QDialog
)
from MODELS.Model_Table import TableModel


class PredictionsListView(BaseView):
    def __init__(self, data, media_path):
        super().__init__()
        self.is_favoriet = False
        self.predictions_data = data
        self.media_path = media_path
        self.init_ui()

    def init_ui(self):
        layout = self.default_layout

        # 📛 Titel
        title = QLabel("📘 Voorspellingslijst")
        title.setStyleSheet("font-size: 24px; color: #1a1a1a;")
        layout.addWidget(title)

        # 🔍 Filterbalk
        filter_layout = QHBoxLayout()

        self.combo_account = QComboBox()
        self.combo_account.addItem("👤 Account")
        self.combo_account.addItems(["MainAccount", "TestAccount"])
        self.combo_account.setToolTip("👤 Kies hier een account om enkel de voorspellingen daarvan te zien.")
        filter_layout.addWidget(self.combo_account)

        self.combo_symbol = QComboBox()
        self.combo_symbol.addItem("🪙 Symbool")
        self.combo_symbol.addItems(["BTC", "ETH", "ADA", "XRP", "DOT"])
        self.combo_symbol.setToolTip("🪙 Kies de cryptomunt waarvoor je voorspellingen wil zien.")
        filter_layout.addWidget(self.combo_symbol)

        self.combo_timeframe = QComboBox()
        self.combo_timeframe.addItem("⏳ Timeframe")
        self.combo_timeframe.addItems(["15M", "1H", "4H", "1D"])
        self.combo_timeframe.setToolTip("⏳ Kies hoe lang de voorspelling duurt: minuten, uren of dagen.")
        filter_layout.addWidget(self.combo_timeframe)

        self.btn_favoriet = QPushButton("⭐ Toon favorieten")
        self.btn_favoriet.setCheckable(True)
        self.btn_favoriet.setStyleSheet(self.get_fav_stylesheet(False))
        self.btn_favoriet.setToolTip("⭐ Klik om de favorieten te tonen")
        self.btn_favoriet.clicked.connect(self.toggle_favoriet)
        filter_layout.addWidget(self.btn_favoriet)

        layout.addLayout(filter_layout)



        # Removes the last column from predictions data list which the table doesn't need
        predictions_data_new = [row[:-1] for row in self.predictions_data]

        # Column names for table
        prediction_columns = [
            "Title", "Account", "Post Date", "Page", "Start Price", "TP", "SL",
            "Profit", "Loss", "Symbol", "Timeframe", "Indicator", "Link", "", ""
        ]

        # 📊 Tabel
        self.prediction_table = TableModel(
            data= predictions_data_new,
            start_display=1, # Index of first visible data column
            end_display=13,  # Index of last visible data column before favorite + delete buttons
            column_names=prediction_columns,
            show_graph_button=False,
            show_favorite_button=True,
            media_path= self.media_path
        )

        # Add table to layout
        layout.addWidget(self.prediction_table.table)


        # 🔘 Actieknoppen onderaan
        action_row = QHBoxLayout()
        action_row.addStretch()

        self.voeg_toe_btn = QPushButton("➕ Voeg account toe")
        self.voeg_toe_btn.setStyleSheet("padding: 8px 14px; font-weight: bold;")
        action_row.addWidget(self.voeg_toe_btn)

        self.btn_voortgang = QPushButton("📈 Controleer voortgang")
        self.btn_voortgang.setStyleSheet("padding: 8px 14px; font-weight: bold;")
        self.btn_voortgang.setToolTip("📈 Klik om te zien hoe goed je voorspellingen het doen.")
        action_row.addWidget(self.btn_voortgang)

        layout.addLayout(action_row)


    def open_account_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("Nieuw account toevoegen")
        dialog.setFixedSize(300, 130)
        layout = QVBoxLayout(dialog)

        input_field = QLineEdit()
        input_field.setPlaceholderText("Accountnaam")
        layout.addWidget(input_field)

        btn_row = QHBoxLayout()
        add_btn = QPushButton("➕ Voeg toe")
        cancel_btn = QPushButton("Annuleer")
        cancel_btn.clicked.connect(dialog.reject)
        btn_row.addWidget(add_btn)
        btn_row.addWidget(cancel_btn)
        layout.addLayout(btn_row)

        return dialog, add_btn, input_field



    def toggle_favoriet(self):
        self.is_favoriet = not self.is_favoriet
        self.btn_favoriet.setStyleSheet(self.get_fav_stylesheet(self.is_favoriet))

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


