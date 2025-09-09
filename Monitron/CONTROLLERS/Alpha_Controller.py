import sys
import os
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QStackedWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QTextEdit, QWidget, QComboBox, QLabel, QSpacerItem, QSizePolicy
)
from PyQt6.QtCore import Qt

#Import Models
from MODELS.Model_stijl import LICHT_THEMA, DONKER_THEMA
from MODELS.Model_Database import Database
from MODELS.Model_Data import ModelData
from MODELS.Model_Logger import ConsoleStream

#Import Views
from views.view_home import HomeView
from views.View_1A_Manual_Backtest import ManualBacktestView
from views.View_1B_AutoBacktest import AutoBacktestView
from views.View_2A_StrategyOverview import StrategyOverviewView
from views.View_3A_PredictionsList import PredictionsListView
from views.View_3B_PredictionDetail import PredictionDetailView
from views.View_4A_CodeAdd import CodeAddView
from views.View_AdminPanel import AdminPanelView

#Import Controllers
from CONTROLLERS.Controller_AdminPanel import AdminPanelController
from CONTROLLERS.Controller_1A_Manual_Backtest import ManualBacktestController
from CONTROLLERS.Controller_1B_AutoBacktest import AutoBacktestController
from CONTROLLERS.Controller_2A_StrategyOverview import StrategyOverviewController
from CONTROLLERS.Controller_3A_PredictionsList import PredictionsListController
from CONTROLLERS.Controller_3B_PredictionDetail import PredictionsDetailsController
from CONTROLLERS.Controller_4A_CodeAdd import CodeAddController



class AlphaController(QMainWindow):
    def __init__(self, username, userid, is_admin):
        super().__init__()
        self.setWindowTitle("Monitron – Analyseplatform")
        self.setGeometry(200, 100, 1200, 700)

        # User details
        self.username = username
        self.userid = userid
        self.is_admin = is_admin
        print(username, userid, is_admin)

        # Create Models
        self.modelData = ModelData(self.userid)
        self.modelDatabase = Database(self.userid)


        # Get Data
        if is_admin == 1:
            self.modelData.users_list = self.modelDatabase.get_users()
            print(f"Users list (2D):  {self.modelData.users_list}")

        self.modelData.strategies_list = self.modelDatabase.get_strategies()
        print(f"Strategies list (1D):  {self.modelData.strategies_list}")

        self.modelData.backtests_list = self.modelDatabase.get_backtests()
        print(f"Backtest list (2D):  {self.modelData.backtests_list}")

        self.modelData.predictions_list = self.modelDatabase.get_predictions()
        print(f"Predictions list (2D):  {self.modelData.predictions_list}")

        self.modelData.suggestions_list = self.modelDatabase.get_suggestions()
        print(f"Suggestions list dicts:  {self.modelData.suggestions_list}")

        # Add path user folder name to prediction screenshots to safely open image
        for row in self.modelData.predictions_list:
            row[-1] = os.path.join(self.modelData.user_folder_path,row[-1])

        # Add path user folder and html extension to name of html file to open graph
        for row in self.modelData.backtests_list:
            row[-2] = os.path.join(self.modelData.user_folder_path,row[-2])
            row[-2] += ".html"


        #Create Views
        if is_admin == 1:
            self.adminPanel = AdminPanelView(self.modelData.users_list)

        self.homeView = HomeView(self.switch_view, is_admin)
        self.manualBacktestView = ManualBacktestView()
        self.autoBacktestView = AutoBacktestView(self.modelData.suggestions_list)
        self.strategyOverview = StrategyOverviewView(self.modelData.backtests_list, self.modelData.media_folder_path)
        self.predictionsListView = PredictionsListView(self.modelData.predictions_list, self.modelData.media_folder_path)
        self.predictionDetailsView = PredictionDetailView()
        self.codeAddView = CodeAddView()



        #Create Controllers
        if is_admin == 1:
            self.controllerAdminPanel = AdminPanelController(self.modelDatabase,self.adminPanel)

        #Controller 1A
        self.controllerManualBacktest = ManualBacktestController(self.modelData,self.modelDatabase, self.manualBacktestView)
        #Controller1B
        self.controllerAutoBacktest = AutoBacktestController(self.modelData,self.modelDatabase, self.autoBacktestView)
        #Controller2A
        self.controllerStrategyOverview = StrategyOverviewController(self.modelDatabase, self.strategyOverview)
        #Controller3A
        self.controllerPredictionsList = PredictionsListController(self.modelData, self.modelDatabase, self.predictionsListView)
        #Controller3B
        self.controllerPredictionsDetails = PredictionsDetailsController(self.modelData,self.modelDatabase, self.predictionDetailsView)
        #Controller Add strategy
        self.codeAddController = CodeAddController(self.modelData, self.modelDatabase, self.codeAddView)





        # Create stack to switch views
        self.stack = QStackedWidget()

        self.views = [
            self.homeView,              # index 0
            self.manualBacktestView,    # 1
            self.autoBacktestView,      # 2
            self.strategyOverview,      # 3
            self.predictionsListView,   # 4
            self.predictionDetailsView, # 5
            self.codeAddView            # 6
        ]

        #If user is admin add adminpanel
        if is_admin == 1:
            self.views.append(self.adminPanel) #7


        self.view_namen = [
            "🏠 Home Dashboard",
            "🔧 Manuele Backtest",
            "📊 Auto Backtest",
            "🧠 Strategieoverzicht",
            "📘 Voorspellingslijst",
            "🔬 Detailvoorspelling",
            "💾 Code toevoegen"
        ]
        # If user is admin add adminpanel name
        if is_admin == 1:
            self.view_namen.append("🛠️ Adminpaneel")


        for view in self.views:
            self.stack.addWidget(view)


        # Central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Topbar layout
        topbar = QHBoxLayout()



        # Monitron button (home shortcut)
        self.monitron_btn = QPushButton("📘 Monitron")
        self.monitron_btn.clicked.connect(lambda: self.switch_view(0))
        self.monitron_btn.setStyleSheet("""
            QPushButton {
                font-size: 25px;
                font-weight: bold;
                background-color: transparent;
                color: #2c3e50;
                border: none;
                margin: 8px;
            }
            QPushButton:hover {
                color: #007bff;
                text-decoration: underline;
            }
        """)


        # Create view selector that is used by all views execpt Homeview to switch views
        view_switch_row = QHBoxLayout()
        self.view_selector_label = QLabel("📂 Ga naar:")
        self.view_selector_label.setStyleSheet("""
            font-size: 14px;
        """)
        self.view_selector = QComboBox()
        self.view_selector.setStyleSheet("""
            QComboBox {
                font-size: 14px;
            }
        """)
        self.view_selector.addItems(self.view_namen)
        self.view_selector.currentIndexChanged.connect(self.switch_view)



        # Manage UI elements inside topbar
        view_switch_row.addWidget(self.view_selector_label)
        view_switch_row.addWidget(self.view_selector)
        view_switch_row.addStretch()

        container = QWidget()
        container.setLayout(view_switch_row)

        self.monitron_column = QVBoxLayout()
        self.monitron_column.addWidget(self.monitron_btn, alignment=Qt.AlignmentFlag.AlignLeft)
        self.monitron_column.addSpacing(8)
        self.monitron_column.addWidget(container, alignment=Qt.AlignmentFlag.AlignLeft)
        self.monitron_column.addStretch()





        # Theme toggle button
        self.thema_btn = QPushButton("🌙" if LICHT_THEMA else "☀️")
        self.thema_btn.setFixedWidth(40)
        self.thema_btn.clicked.connect(self.toggle_theme)

        vertical_spacer = QSpacerItem(20, 10, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Fixed)
        topbar.addSpacerItem(vertical_spacer)

        topbar.addLayout(self.monitron_column)  # Adds label + combo box together
        topbar.addStretch()  # Push everything else right
        topbar.addWidget(self.thema_btn)  # Theme button at the far right



        # Add items to the main layout
        main_layout.addLayout(topbar)
        main_layout.addWidget(self.stack)


        # Console at the bottom
        self.console = QTextEdit()
        self.console.setReadOnly(True)
        self.console.setFixedHeight(100)
        self.console.setStyleSheet("""
            background-color: #111;
            color: #eee;
            font-family: Consolas;
            font-size: 11px;
        """)
        main_layout.addWidget(self.console)

        # Redirect all prints to console
        sys.stdout = ConsoleStream(self.log)
        sys.stderr = ConsoleStream(self.log)

        self.log(f"Ingelogd als: {self.username} ({'admin' if is_admin else 'gebruiker'})")

        # Apply theme at start
        self.apply_current_theme()

        # Execute switch once so view selector is hidden in home view
        self.switch_view(0)


    def switch_view(self, index):
        self.stack.setCurrentIndex(index)
        self.log(f"Geswitcht naar view: {self.view_namen[index]}")

        # Show switcher only if NOT HomeView (index 0)
        if index == 0:
            self.view_selector.hide()
            self.view_selector_label.hide()
        else:
            self.view_selector.show()
            self.view_selector_label.show()


        # Update the combo box to reflect current view (avoid triggering signal)
        self.view_selector.blockSignals(True)
        self.view_selector.setCurrentIndex(index)
        self.view_selector.blockSignals(False)


    # Log at the bottom of the views
    def log(self, tekst):
        self.console.append(f"📝 {tekst}")

    def toggle_theme(self):
        if self.thema_btn.text() == "🌙":
            self.thema_btn.setText("☀️")
            self.setStyleSheet(DONKER_THEMA)
        else:
            self.thema_btn.setText("🌙")
            self.setStyleSheet(LICHT_THEMA)

    def apply_current_theme(self):
        # Hier kan je starten met LICHT_THEMA
        self.setStyleSheet(LICHT_THEMA)
        self.thema_btn.setText("🌙")

