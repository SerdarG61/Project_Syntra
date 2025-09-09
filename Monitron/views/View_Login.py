from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout,
                             QLabel, QLineEdit, QPushButton,
                             QHBoxLayout, QFrame)
from PyQt6.QtGui import QFont, QPalette, QColor
from PyQt6.QtCore import Qt


class LoginView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setup_ui()

    def setup_ui(self):
        self.setWindowTitle("Moneytron | Log in")
        self.setMinimumSize(450, 400)
        self.set_dark_theme()

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)
        main_layout.addSpacing(40)

        frame = QFrame()
        frame.setFixedWidth(350)
        layout = QVBoxLayout(frame)

        title = QLabel("🔐 Log in op je account")
        title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Emailadres")
        layout.addWidget(self.email_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Wachtwoord")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(self.password_input)

        btn_container = QWidget()
        btn_layout = QHBoxLayout(btn_container)

        self.login_btn = QPushButton("🔑 Inloggen")
        btn_layout.addWidget(self.login_btn)

        self.register_btn = QPushButton("📝 Registreren")
        btn_layout.addWidget(self.register_btn)

        layout.addWidget(btn_container)
        main_layout.addWidget(frame, alignment=Qt.AlignmentFlag.AlignCenter)

        self.setStyleSheet("""
            QMainWindow { background-color: #1E1E1E; }
            QLabel { color: white; }
            QLineEdit {
                background: #2d2d2d; color: white; border: 1px solid #444;
                padding: 8px; border-radius: 4px; margin: 5px;
            }
            QPushButton {
                background-color: #2db92d; color: white; border: none;
                border-radius: 8px; padding: 10px; margin: 5px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #1e7b1e; }
        """)

    def set_dark_theme(self):
        palette = self.palette()
        palette.setColor(QPalette.ColorRole.Window, QColor("#1E1E1E"))
        palette.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)
        self.setPalette(palette)