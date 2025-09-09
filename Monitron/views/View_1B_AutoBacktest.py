from views.Base_view import BaseView
from PyQt6.QtWidgets import (
    QVBoxLayout, QHBoxLayout, QCheckBox, QLabel, QLineEdit,
    QPushButton, QScrollArea, QFrame, QComboBox, QWidget
)



class AutoBacktestView(BaseView):
    def __init__(self, data):
        super().__init__()
        self.rows = []
        self.checkboxes = []
        self.strategy_data = []
        self.scroll_layout = None
        self.strategy_data = data
        self.init_ui()


    def init_ui(self):
        layout = self.default_layout

        # 🔍 Filters bovenaan met stijlvolle comboboxen
        filter_layout = QHBoxLayout()

        def combo_box(items, placeholder):
            box = QComboBox()
            box.setMinimumWidth(140)
            box.addItem(placeholder)
            box.addItems(items)
            box.setStyleSheet("""
                QComboBox {
                    background-color: #f7f9fc;
                    border: 1px solid #ccc;
                    border-radius: 6px;
                    padding: 4px 10px;
                    font-size: 12px;
                }
            """)
            return box

        self.combo_symbool = combo_box(["BTC", "ETH", "ADA", "XRP"], "🪙 Symbool")
        self.combo_timeframe = combo_box(["15M", "1H", "4H", "1D"], "⏳ Timeframe")
        self.custom_timeframe_input = QLineEdit()
        self.custom_timeframe_input.setPlaceholderText("Custom")
        self.custom_timeframe_input.setFixedWidth(80)

        self.combo_strategie = combo_box(["Strategie A", "Strategie B"], "📈 Strategie")
        self.combo_datum = combo_box(["2020", "2021", "2022", "2023", "2024"], "📅 Jaar")

        filter_layout.addWidget(self.combo_symbool)
        filter_layout.addWidget(self.combo_timeframe)
        filter_layout.addWidget(self.combo_strategie)
        filter_layout.addWidget(self.combo_datum)

        layout.addLayout(filter_layout)

        # 🔢 Bereikveld
        bereik_layout = QHBoxLayout()
        bereik_layout.addWidget(QLabel("Bereik:"))

        self.input_van = QLineEdit()
        self.input_van.setPlaceholderText("van")
        self.input_van.setFixedWidth(60)
        bereik_layout.addWidget(self.input_van)

        bereik_layout.addWidget(QLabel("tot:"))

        self.input_tot = QLineEdit()
        self.input_tot.setPlaceholderText("tot")
        self.input_tot.setFixedWidth(60)
        bereik_layout.addWidget(self.input_tot)

        bereik_layout.addStretch()
        layout.addLayout(bereik_layout)

        # 📜 Scrollbare lijst
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll_content = QFrame()
        self.scroll_layout = QVBoxLayout(scroll_content)


        self.make_rows(self.strategy_data)

        # ✅ Maak checkbox "Alles selecteren"
        self.select_all = QCheckBox("Alles selecteren")
        self.select_all.setStyleSheet("font-size: 12px; margin-left: 5px;")
        self.select_all.stateChanged.connect(self.toggle_all)
        self.scroll_layout.addWidget(self.select_all)

        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)

        # 🎯 Maak knoppen "instellingen" en "start"
        btns = QHBoxLayout()
        self.settings_btn = QPushButton("Instellingen")
        self.start_btn = QPushButton("START")
        btns.addWidget(self.settings_btn)
        btns.addStretch()
        btns.addWidget(self.start_btn)
        layout.addLayout(btns)


    def make_rows(self, data):
        for strat in data:
            block = QWidget()
            block.setStyleSheet("""
                 background-color: #fff;
                 border: 1px solid #e0e0e0;
                 border-radius: 8px;
                 padding: 6px;
             """)
            row = QHBoxLayout(block)
            row.setSpacing(15)

            cb = QCheckBox()
            self.checkboxes.append(cb)
            self.rows.append((cb, block, strat))
            row.addWidget(cb)

            strat_lbl = QLabel(f"📈 Strategie: {strat['strategie']}")
            strat_lbl.setStyleSheet("font-weight: bold; font-size: 13px;")
            strat_lbl.setFixedWidth(150)
            row.addWidget(strat_lbl)

            sym_lbl = QLabel(f"🪙 Symbool: {strat['symbool']}")
            sym_lbl.setStyleSheet("font-size: 12px; color: #555;")
            sym_lbl.setFixedWidth(180)
            row.addWidget(sym_lbl)

            date_lbl = QLabel(f"📅 Jaar: {strat['datum']}")
            date_lbl.setStyleSheet("font-size: 12px; color: #555;")
            date_lbl.setFixedWidth(150)
            row.addWidget(date_lbl)

            tf_lbl = QLabel(f"⏳ Timeframe: {strat['timeframe']}")
            tf_lbl.setStyleSheet("font-size: 12px; color: #555;")
            tf_lbl.setFixedWidth(150)
            row.addWidget(tf_lbl)

            row.addStretch()
            self.scroll_layout.addWidget(block)


    def remove_row(self, cb, block, info):
        block.setParent(None)
        self.rows.remove((cb, block, info))
        self.checkboxes.remove(cb)


    def remove_selected_rows(self):
        strat_info = []
        for cb, block, info in self.rows[:]:
            if cb.isChecked():
                self.remove_row(cb, block, info)
                strat_info.append(info)
        return strat_info


    def remove_row_by_content(self, target_info):
        for cb, block, info in self.rows[:]:
            if info == target_info:
                print("Suggestion removed:", info)
                self.remove_row(cb, block, info)
                return
        print("❌ No match found for:", target_info)


    def update_row_visibility(self, data_to_show):
        for cb, block, info in self.rows:
            if info in data_to_show:
                block.show()
            else:
                block.hide()

    def reset_filters(self):
        for cb, block, info in self.rows:
            block.show()

    def toggle_all(self):
        checked = self.select_all.isChecked()
        for cb in self.checkboxes:
            cb.setChecked(checked)







