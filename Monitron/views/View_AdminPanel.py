from views.Base_view import BaseView
from MODELS.Model_Table import TableModel

from PyQt6.QtWidgets import (
    QVBoxLayout, QLabel, QHBoxLayout, QPushButton,
    QDialog, QLineEdit, QFormLayout, QListWidgetItem, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt



class AdminPanelView(BaseView):
    def __init__(self, data):
        super().__init__()
        self.logs = []
        self.users_data = data
        self.init_ui()


    def init_ui(self):
        layout = self.default_layout


        # 🧑‍💼 Titel
        title = QLabel("🛠️ ADMINPANEL – Beheeromgeving")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("font-size: 20px; font-weight: bold;")
        layout.addWidget(title)


        # 📦 Actieknoppen
        button_row = QHBoxLayout()
        self.user_mgmt_btn = QPushButton("👥 Gebruiker toevoegen")
        self.user_mgmt_btn.setStyleSheet(self.button_style())
        self.user_mgmt_btn.clicked.connect(self.open_user_dialog)

        self.show_logs_btn = QPushButton("📑 Logboek tonen")
        self.show_logs_btn.setStyleSheet(self.button_style())

        button_row.addStretch()
        button_row.addWidget(self.user_mgmt_btn)
        button_row.addWidget(self.show_logs_btn)
        button_row.addStretch()
        layout.addLayout(button_row)


        # Column names for table
        user_table_columns = [
            "User ID",
            "Username",
            "Email",
            "Admin",
            "First Name",
            "Last Name",
            "Country",
            "City",
            "ZIP Code",
            "Street",
            "Nr",
            ""
        ]

        # 📊 Tabel
        self.users_table = TableModel(
            data= self.users_data,
            start_display=0,  # Index of first visible data column
            end_display=10,  # Index of last visible data column before delete button
            column_names=user_table_columns,
            show_graph_button=False,
            show_favorite_button=False,
            media_path= "niet_nodig"
        )

        # Add table to layout
        layout.addWidget(self.users_table.table)



    def button_style(self):
        return """
            QPushButton {
                background-color: #007acc;
                color: white;
                padding: 8px 18px;
                font-weight: bold;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #005f99;
            }
        """



    def open_user_dialog(self):
        dialog = QDialog(self)
        dialog.setWindowTitle("➕ Nieuwe gebruiker toevoegen")
        dialog.setFixedSize(360, 220)

        layout = QVBoxLayout(dialog)

        form_title = QLabel("👤 Vul de gegevens in")
        form_title.setStyleSheet("font-size: 14px; font-weight: bold;")
        layout.addWidget(form_title)

        form = QFormLayout()

        name_input = QLineEdit()
        name_input.setPlaceholderText("Voornaam + Achternaam")

        role_input = QLineEdit()
        role_input.setPlaceholderText("Bijv. admin, analist, tester...")

        form.addRow("Naam gebruiker:", name_input)
        form.addRow("Gebruikersrol:", role_input)
        layout.addLayout(form)

        layout.addSpacerItem(QSpacerItem(10, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding))

        button_row = QHBoxLayout()
        add_btn = QPushButton("➕ Voeg toe")
        cancel_btn = QPushButton("Annuleer")
        add_btn.setStyleSheet("padding: 6px 16px; font-weight: bold; background-color: #28a745; color: white;")
        cancel_btn.setStyleSheet("padding: 6px 16px; font-weight: bold;")

        button_row.addWidget(add_btn)
        button_row.addWidget(cancel_btn)
        layout.addLayout(button_row)

        add_btn.clicked.connect(lambda: self.add_user(name_input.text(), role_input.text(), dialog))
        cancel_btn.clicked.connect(dialog.reject)

        dialog.exec()


    def add_user(self, naam, rol, dialog):
        if naam.strip() and rol.strip():
            log_entry = f"✅ Gebruiker toegevoegd: {naam} (rol: {rol})"
            self.logs.append(log_entry)
            self.log_list.addItem(QListWidgetItem(log_entry))
            self.console.append(f"[INFO] Gebruiker: {naam} als {rol} toegevoegd.")
            dialog.accept()
        else:
            self.console.append("[WAARSCHUWING] ⚠️ Gebruikersnaam of rol ontbreekt!")



