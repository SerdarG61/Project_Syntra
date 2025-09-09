from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QLineEdit, QLabel, QTextEdit,
    QPushButton, QFormLayout, QComboBox, QDateEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class CodeAddView(BaseView):
    def __init__(self):
        super().__init__()
        self.init_ui()  # 🧠 Bouw het scherm zodra het geopend wordt

    def init_ui(self):
        layout = self.default_layout


        # 🔧 Functie om een invoerveld aan te maken
        def styled_input(placeholder=""):
            input_field = QLineEdit()
            input_field.setPlaceholderText(placeholder)  # 🧾 Zegt wat je moet invullen
            input_field.setMinimumHeight(36)
            input_field.setMinimumWidth(460)
            return input_field

        # 🔧 Functie om een vet label aan te maken
        def styled_label(text):
            label = QLabel(text)
            label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            return label

        # 📜 Groot vak om code in te typen of te plakken
        self.code_input = QTextEdit()
        self.code_input.setPlaceholderText("📜 Plak hier je code of schrijf rechtstreeks...")
        self.code_input.setMinimumHeight(100)
        self.code_input.setMinimumWidth(460)
        layout.addWidget(self.code_input)

        # 📋 Formulier met invulvelden
        form = QFormLayout()
        form.setHorizontalSpacing(24)
        form.setVerticalSpacing(14)

        # 📌 Naam van je strategie
        self.input_naam = styled_input("Bijv. Mijn Super Strategie")
        form.addRow(styled_label("Naam:"), self.input_naam)

        # 🌐 Symbool (zoals BTC of AAPL)
        self.input_symbool = styled_input("Bijv. BTC, AAPL...")
        form.addRow(styled_label("Symbool:"), self.input_symbool)

        # ⏲️ Timeframe kiezen uit een lijst
        self.input_timeframe = QComboBox()
        self.input_timeframe.addItems(["1H - Uur", "4H - 4 Uur", "1D - Dagelijks"])
        self.input_timeframe.setMinimumHeight(36)
        self.input_timeframe.setMinimumWidth(460)
        form.addRow(styled_label("Timeframe:"), self.input_timeframe)

        # 🗓️ Datum kiezen via kalender
        self.input_datum = QDateEdit()
        self.input_datum.setCalendarPopup(True)
        self.input_datum.setDisplayFormat("dd-MM-yyyy")
        self.input_datum.setMinimumHeight(36)
        self.input_datum.setMinimumWidth(460)
        form.addRow(styled_label("Datum (dd-mm-jjjj):"), self.input_datum)

        layout.addLayout(form)

        # ➕ Toevoegknop (actieknop)
        self.add_button = QPushButton("➕ Voeg toe")
        self.add_button.setMinimumHeight(40)
        self.add_button.setStyleSheet("background-color: #007bff; color: white; font-weight: bold;")
        layout.addWidget(self.add_button, alignment=Qt.AlignmentFlag.AlignCenter)

        # 🔒 Testknop (nog niet actief)
        self.mini_test_button = QPushButton("Mini test")
        self.mini_test_button.setEnabled(False)
        self.mini_test_button.setMinimumHeight(36)
        self.mini_test_button.setStyleSheet("background-color: #ccc; color: #333;")
        layout.addWidget(self.mini_test_button, alignment=Qt.AlignmentFlag.AlignCenter)



