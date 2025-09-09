from PyQt6.QtWidgets import QWidget, QVBoxLayout
from MODELS.Model_stijl import STANDAARD_STIJL, LICHT_THEMA, DONKER_THEMA

class BaseView(QWidget):

    def __init__(self):
        super().__init__()
        self.setStyleSheet(STANDAARD_STIJL + LICHT_THEMA)
        self.default_layout = QVBoxLayout(self)
        self.default_layout.setContentsMargins(20, 20, 20, 20)
        self.default_layout.setSpacing(15)
        self.setLayout(self.default_layout)





