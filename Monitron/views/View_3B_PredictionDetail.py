from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QVBoxLayout, QLabel, QLineEdit, QPushButton,
    QFormLayout, QHBoxLayout, QComboBox, QWidget, QDialog,
    QScrollArea
)
from PyQt6.QtGui import QIntValidator, QPixmap
from PyQt6.QtCore import Qt


class PredictionDetailView(BaseView):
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

        # 🔹 Afbeeldingsplaceholder
        self.image_label = QLabel("🖼️ AFB")
        self.image_label.setFixedHeight(200)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setStyleSheet("background-color: #ddd; border: 1px solid #999;")
        self.image_label.mousePressEvent = self.open_image_dialog
        scroll_layout.addWidget(self.image_label)

        # 🔹 Formulier met grotere invoervelden
        form_layout = QFormLayout()
        input_style = "font-size: 14px; padding: 8px; color: #007bff;"


        def create_input(placeholder="", numeric=False):
            inp = QLineEdit()
            inp.setPlaceholderText(placeholder)
            inp.setStyleSheet(input_style)
            if numeric:
                inp.setValidator(QIntValidator())
            return inp

        self.accountname_input = create_input("Vul accountnaam in")
        form_layout.addRow("👤 Account Name:", self.accountname_input)

        self.title_input = create_input("Titel van voorspelling")
        form_layout.addRow("📝 Titel:", self.title_input)

        self.symbol_input = create_input("Bijvoorbeeld BTC")
        form_layout.addRow("🪙 Symbool:", self.symbol_input)

        mt_symbol_row = QHBoxLayout()
        self.mt_symbol_combo = QComboBox()
        self.mt_symbol_combo.addItems(["NKE", "EURUSD", "USDJPY", "XRPUSD"])
        self.mt_symbol_combo.setStyleSheet(input_style)
        self.mt_symbol_custom_input = create_input("📈 Custom symbool")
        mt_symbol_row.addWidget(self.mt_symbol_combo)
        mt_symbol_row.addWidget(self.mt_symbol_custom_input)
        mt_symbol_widget = QWidget()
        mt_symbol_widget.setLayout(mt_symbol_row)
        form_layout.addRow("📈 Symbool Metatrader:", mt_symbol_widget)

        timeframe_row = QHBoxLayout()
        self.timeframe_combo = QComboBox()
        self.timeframe_combo.addItems(["1M", "5M", "15M", "4H", "1D"])
        self.timeframe_combo.setStyleSheet(input_style)
        self.timeframe_custom_input = create_input("⏳ Custom timeframe")
        timeframe_row.addWidget(self.timeframe_combo)
        timeframe_row.addWidget(self.timeframe_custom_input)
        tf_widget = QWidget()
        tf_widget.setLayout(timeframe_row)
        form_layout.addRow("⏳ Timeframe:", tf_widget)

        self.startdate_input = create_input("bv. 2025-05-20")
        form_layout.addRow("📅 Startdatum:", self.startdate_input)

        self.postdate_input = create_input("bv. 2025-05-21")
        form_layout.addRow("📅 Datum post:", self.postdate_input)

        self.price_input = create_input("bv. 42000", numeric=True)
        form_layout.addRow("💰 Startprijs:", self.price_input)

        self.tp_input = create_input("bv. 45000", numeric=True)
        form_layout.addRow("🎯 TP:", self.tp_input)

        self.sl_input = create_input("bv. 41000", numeric=True)
        form_layout.addRow("🛑 SL:", self.sl_input)

        self.profit_input = create_input("Totale winst", numeric=True)
        form_layout.addRow("📈 Profit:", self.profit_input)

        self.loss_input = create_input("Totale verlies", numeric=True)
        form_layout.addRow("📉 Loss:", self.loss_input)

        self.indicator_input = create_input("RSI, MACD...")
        form_layout.addRow("📊 Indicatoren:", self.indicator_input)

        self.afwijking_input = create_input("Percentage of pips")
        form_layout.addRow("⚠️ Afwijking:", self.afwijking_input)

        self.comment_input = create_input("Extra notities")
        form_layout.addRow("💬 Commentaar:", self.comment_input)

        scroll_layout.addLayout(form_layout)

        # 🔹 Navigatieknoppen
        nav_layout = QHBoxLayout()
        self.back_btn = QPushButton("← Vorige")
        self.back_btn.setStyleSheet("padding: 8px 16px; font-weight: bold;")
        self.next_btn = QPushButton("Volgende →")
        self.next_btn.setStyleSheet("padding: 8px 16px; font-weight: bold;")
        nav_layout.addWidget(self.back_btn)
        nav_layout.addStretch()
        nav_layout.addWidget(self.next_btn)
        scroll_layout.addLayout(nav_layout)

        # 🔹 Opslaanknop
        self.save_button = QPushButton("📂 OPSLAAN")
        self.save_button.setStyleSheet("font-size: 14px; font-weight: bold; padding: 12px 20px;")
        scroll_layout.addWidget(self.save_button, alignment=Qt.AlignmentFlag.AlignCenter)

    def open_image_dialog(self, event):
        dialog = QDialog(self)
        dialog.setWindowTitle("Vergrote Afbeelding")
        dialog.setWindowModality(Qt.WindowModality.ApplicationModal)
        dialog.resize(1000, 800)

        outer_layout = QVBoxLayout()
        full_image_label = QLabel()
        full_image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        full_image_label.setStyleSheet("background-color: #ddd; border: 1px solid #999;")
        full_image_label.setMinimumSize(800, 600)

        # Get the current image from image_label and place it in full_image_label
        pixmap = self.image_label.pixmap()
        if pixmap:
            # Set new scale of image
            scaled = pixmap.scaled(1000, 800, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            full_image_label.setPixmap(scaled)
        else:
            full_image_label.setText("🖼️ Geen afbeelding geladen")


        outer_layout.addWidget(full_image_label)

        close_button = QPushButton("Sluiten")
        close_button.setFixedSize(120, 40)
        close_button.setStyleSheet("""
            QPushButton {
                font-size: 14px;
                font-weight: bold;
                background-color: #f0f0f0;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #e0e0e0;
            }
        """)
        close_button.clicked.connect(dialog.close)
        outer_layout.addSpacing(20)
        outer_layout.addWidget(close_button, alignment=Qt.AlignmentFlag.AlignCenter)
        outer_layout.addSpacing(10)

        dialog.setLayout(outer_layout)
        dialog.exec()


    def update_image_label(self, image_path):
        pixmap = QPixmap(image_path)
        if not pixmap.isNull():
            scaled_pixmap = pixmap.scaled(self.image_label.width(), self.image_label.height(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            self.image_label.setPixmap(scaled_pixmap)
            self.image_label.setText("")  # Remove placeholder text
        else:
            self.image_label.setText("❌ Image not found")


