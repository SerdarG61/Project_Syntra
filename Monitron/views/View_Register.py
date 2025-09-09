from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QVBoxLayout, QLineEdit, QLabel, QPushButton, QComboBox,
    QHBoxLayout, QScrollArea, QWidget
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt



class RegisterView(BaseView):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        layout = self.default_layout

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        inner = QWidget()
        scroll_layout = QVBoxLayout(inner)
        scroll_layout.setSpacing(10)  # compacter
        scroll_layout.setContentsMargins(40, 20, 40, 20)
        scroll.setWidget(inner)
        layout.addWidget(scroll)

        def styled_input(placeholder=""):
            input_field = QLineEdit()
            input_field.setPlaceholderText(placeholder)
            input_field.setMinimumHeight(38)
            input_field.setFont(QFont("Arial", 11))
            input_field.setStyleSheet("""
                QLineEdit {
                    background-color: #2D2D2D;
                    color: white;
                    border: 1px solid #555;
                    border-radius: 6px;
                    padding: 8px;
                }
                QLineEdit:focus {
                    border: 1px solid #00cc66;
                }
            """)
            return input_field

        def styled_label(text):
            label = QLabel(text)
            label.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            label.setStyleSheet("color: white; margin-top: 4px;")
            return label

        self.inputs = {}

        # Titel
        title = QLabel("👤 Registreer nieuw account")
        title.setFont(QFont("Arial", 18, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: white;")
        scroll_layout.addWidget(title)

        def add_labeled_input(label_text, input_widget):
            scroll_layout.addWidget(styled_label(label_text))
            scroll_layout.addWidget(input_widget)

        self.inputs["username"] = styled_input("Gebruikersnaam*")
        add_labeled_input("👤 Gebruikersnaam", self.inputs["username"])

        self.inputs["email"] = styled_input("Emailadres*")
        add_labeled_input("📧 Emailadres", self.inputs["email"])

        scroll_layout.addWidget(styled_label("🔒 Wachtwoord"))
        pw_row = QHBoxLayout()
        self.inputs["password"] = styled_input("Wachtwoord*")
        self.inputs["password"].setEchoMode(QLineEdit.EchoMode.Password)
        self.inputs["confirm_password"] = styled_input("Bevestig wachtwoord*")
        self.inputs["confirm_password"].setEchoMode(QLineEdit.EchoMode.Password)
        pw_row.addWidget(self.inputs["password"])
        pw_row.addWidget(self.inputs["confirm_password"])
        pw_container = QWidget()
        pw_container.setLayout(pw_row)
        scroll_layout.addWidget(pw_container)

        scroll_layout.addWidget(styled_label("🪪 Naam"))
        name_row = QHBoxLayout()
        self.inputs["first_name"] = styled_input("Voornaam")
        self.inputs["last_name"] = styled_input("Achternaam")
        name_row.addWidget(self.inputs["first_name"])
        name_row.addWidget(self.inputs["last_name"])
        name_container = QWidget()
        name_container.setLayout(name_row)
        scroll_layout.addWidget(name_container)

        scroll_layout.addWidget(styled_label("🏠 Adres"))
        address_row = QHBoxLayout()
        self.inputs["street_name"] = styled_input("Straatnaam*")
        self.inputs["house_number"] = styled_input("Nr*")
        address_row.addWidget(self.inputs["street_name"])
        address_row.addWidget(self.inputs["house_number"])
        address_container = QWidget()
        address_container.setLayout(address_row)
        scroll_layout.addWidget(address_container)

        scroll_layout.addWidget(styled_label("📮 Locatie"))
        loc_row = QHBoxLayout()
        self.inputs["zipcode"] = styled_input("Postcode*")
        self.inputs["city"] = styled_input("Stad*")
        loc_row.addWidget(self.inputs["zipcode"])
        loc_row.addWidget(self.inputs["city"])
        loc_container = QWidget()
        loc_container.setLayout(loc_row)
        scroll_layout.addWidget(loc_container)

        scroll_layout.addWidget(styled_label("🌍 Land"))
        self.inputs["country"] = QComboBox()
        self.inputs["country"].addItems([
            "België", "Nederland", "Duitsland", "Frankrijk", "Luxemburg",
            "Spanje", "Italië", "Portugal", "Oostenrijk", "Zwitserland",
            "Zweden", "Noorwegen", "Denemarken", "Finland", "Ierland",
            "Polen", "Tsjechië", "Hongarije", "Griekenland"
        ])
        self.inputs["country"].setMinimumHeight(38)
        self.inputs["country"].setFixedWidth(200)  # ⚠️ minder breed
        self.inputs["country"].setStyleSheet("""
            QComboBox {
                background-color: #2D2D2D;
                color: white;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 8px;
            }
            QComboBox QAbstractItemView {
                background-color: #2D2D2D;
                color: white;
            }
        """)
        # zet dropdown in een rij met spacer
        country_row = QHBoxLayout()
        country_row.addWidget(self.inputs["country"])
        country_row.addStretch()
        country_widget = QWidget()
        country_widget.setLayout(country_row)
        scroll_layout.addWidget(country_widget)

        # Registreerknop
        self.submit_btn = QPushButton("✅ Registreer")
        self.submit_btn.setMinimumHeight(40)
        self.submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #2db92d;
                color: white;
                font-size: 14px;
                font-weight: bold;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #28a428;
            }
        """)
        scroll_layout.addWidget(self.submit_btn)

        # Terug naar login
        self.back_btn = QPushButton("🔙 Terug naar login")
        self.back_btn.setMinimumHeight(34)
        self.back_btn.setStyleSheet("""
            QPushButton {
                background-color: #444;
                color: white;
                font-size: 13px;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #666;
            }
        """)
        scroll_layout.addWidget(self.back_btn)

        # Algemene achtergrond
        self.setStyleSheet("background-color: #1E1E1E;")


