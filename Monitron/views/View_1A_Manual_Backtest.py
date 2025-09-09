from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QVBoxLayout, QScrollArea, QWidget, QLabel, QPushButton,
    QFormLayout, QComboBox, QLineEdit
)
from PyQt6.QtGui import QFont, QIntValidator
from PyQt6.QtCore import Qt


class ManualBacktestView(BaseView):
    def __init__(self):
        super().__init__()
        self.init_ui()



    def init_ui(self):
        layout = self.default_layout


        # 🔁 Scrollbare inhoud toevoegen
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        inner = QWidget()
        scroll_layout = QVBoxLayout(inner)
        scroll.setWidget(inner)
        layout.addWidget(scroll)

        # 🔹 Titel
        title = QLabel("🧪 MANUELE BACKTEST")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setFont(QFont("Arial", 14, QFont.Weight.Bold))
        scroll_layout.addWidget(title)
        title.setStyleSheet("color: #0078d7;")

        # 🔹 Formulier
        form = QFormLayout()
        input_style = "font-size: 14px; padding: 8px;"

        def create_input(placeholder="", numeric=False):
            inp = QLineEdit()
            inp.setPlaceholderText(placeholder)
            inp.setStyleSheet(input_style)
            if numeric:
                inp.setValidator(QIntValidator())
            return inp

        self.combo_strategie = QComboBox()
        self.combo_strategie.addItems(["Voorbeeld2", "Voorbeeld1"])
        self.combo_strategie.setStyleSheet(input_style)
        form.addRow("📈 Strategie:", self.combo_strategie)
        form.labelForField(self.combo_strategie).setStyleSheet("color: #0078d7;")

        self.combo_symbool = QComboBox()
        self.combo_symbool.addItems(["B", "USDJPY", "NKE", "EURUSD", "GPBUSD", "EURGBP"])
        self.combo_symbool.setStyleSheet(input_style)
        form.addRow("🪙 Symbool:", self.combo_symbool)
        form.labelForField(self.combo_symbool).setStyleSheet("color: #0078d7;")


        self.combo_timeframe = QComboBox()
        self.combo_timeframe.addItems(["1M","5M","15M", "1H", "4H", "1D"])
        self.combo_timeframe.setStyleSheet(input_style)
        form.addRow("⏳ Timeframe:", self.combo_timeframe)
        form.labelForField(self.combo_timeframe).setStyleSheet("color: #0078d7;")

        self.combo_jaar = QComboBox()
        self.combo_jaar.addItems(["2018", "2019", "2020", "2021", "2022", "2023", "2024"])
        self.combo_jaar.setStyleSheet(input_style)
        form.addRow("📅 Jaar:", self.combo_jaar)
        form.labelForField(self.combo_jaar).setStyleSheet("color: #0078d7;")

        self.combo_modellering = QComboBox()
        self.combo_modellering.addItems(["OHLC", "TICK"])
        self.combo_modellering.setStyleSheet(input_style)
        form.addRow("🧠 Modellering:", self.combo_modellering)
        form.labelForField(self.combo_modellering).setStyleSheet("color: #0078d7;")

        self.input_startwaarde = create_input("Bijv. 1000", numeric=True)
        form.addRow("💰 Startwaarde:", self.input_startwaarde)
        form.labelForField(self.input_startwaarde).setStyleSheet("color: #0078d7;")

        self.input_hefboom = create_input("Work In Progress...")
        self.input_hefboom.setEnabled(False)
        form.addRow("🔒 Hefboom:", self.input_hefboom)
        form.labelForField(self.input_hefboom).setStyleSheet("color: #0078d7;")

        self.input_commissie = create_input("Bijv. 0.5")
        form.addRow("📉 Commissie %:", self.input_commissie)
        form.labelForField(self.input_commissie).setStyleSheet("color: #0078d7;")  # Melissa

        scroll_layout.addLayout(form)

        # 🔘 Startknop
        self.start_button = QPushButton("🚀 START")
        self.start_button.setMinimumHeight(42)
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                font-weight: bold;
                font-size: 14px;
                padding: 10px 32px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        scroll_layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignCenter)

