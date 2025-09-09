from PyQt6.QtWidgets import (
    QWidget, QPushButton, QHeaderView,
    QTableWidget, QTableWidgetItem
)
from PyQt6.QtCore import Qt, QSize, pyqtSignal
from PyQt6.QtGui import QIcon
import subprocess
import os



class TableModel(QWidget):
    delete_row_signal = pyqtSignal(int)
    add_favorite_signal = pyqtSignal(int)
    remove_favorite_signal = pyqtSignal(int)

    def __init__(self, data, start_display, end_display, column_names, show_graph_button=True, show_favorite_button=True, media_path = None):
        super().__init__()
        self.setWindowTitle("PyQt6 Table")

        self.show_graph_button = show_graph_button
        self.show_favorite_button = show_favorite_button
        self.start_display = start_display
        self.end_display = end_display
        self.graph_icon = os.path.join(media_path, "line-chart.png")
        self.hollow_star = os.path.join(media_path, "empty_star.png")
        self.full_star = os.path.join(media_path, "full_star2.png")


        # Setup table
        total_columns = len(column_names)

        self.table = QTableWidget(0, total_columns, self)
        self.table.setHorizontalHeaderLabels(column_names)


        # Make rows
        for row_data in data:
            self.add_row_with_data(row_data)

        # Enable sorting after table is set up
        self.table.setSortingEnabled(True)

        # Enable stretching columns and scrollbars
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        self.table.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        self.table.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)



    def add_row_with_data(self, row_data):
        row_position = self.table.rowCount()
        self.table.insertRow(row_position)

        # The id that is found in the database located in the first column of the 2D data list
        db_row_id = int(row_data[0])

        # To include the column end_display we increase it by 1
        visible_data = row_data[self.start_display:self.end_display + 1]

        current_col = 0
        for value in visible_data:
            item = QTableWidgetItem(str(value))
            if current_col == 0:
                # Give the db_row_id to the first visible column (this property is not shown)
                item.setData(Qt.ItemDataRole.UserRole, db_row_id)
            self.table.setItem(row_position, current_col, item)
            current_col += 1

        if self.show_graph_button:
            graph_btn = QPushButton(self)
            graph_btn.setIcon(QIcon(self.graph_icon))
            graph_btn.setIconSize(QSize(27, 27))
            graph_btn.setProperty("html_path", row_data[-2])  # html path is always in 2nd-to-last column in 2D data list
            graph_btn.clicked.connect(self.open_graph_visual)
            self.table.setCellWidget(row_position, current_col, graph_btn)
            current_col += 1


        if self.show_favorite_button:
            fav_btn = QPushButton(self)

            #If the row is already a favorite set the full star, favorite data is always in the last row of the 2D data list
            is_fav = bool(int(row_data[-1]))  # Last value must be 0 or 1
            icon = QIcon(self.full_star) if is_fav else QIcon(self.hollow_star)
            fav_btn.setIcon(icon)
            fav_btn.setIconSize(QSize(27, 27))
            fav_btn.setProperty("is_favorite", is_fav)
            fav_btn.clicked.connect(self.toggle_favorite)
            self.table.setCellWidget(row_position, current_col, fav_btn)
            current_col += 1

        delete_btn = QPushButton("❌", self)
        delete_btn.clicked.connect(self.remove_row)
        self.table.setCellWidget(row_position, current_col, delete_btn)


    def remove_row(self):
        button = self.sender()
        delete_col = self.table.columnCount() - 1

        for row in range(self.table.rowCount()):
            if self.table.cellWidget(row, delete_col) == button:
                db_row_id = self.get_db_row_id(row)
                self.delete_row_signal.emit(db_row_id)
                self.table.removeRow(row)
                return


    def toggle_favorite(self):
        button = self.sender()
        favorite_col = self.table.columnCount() - 2

        for row in range(self.table.rowCount()):
            if self.table.cellWidget(row, favorite_col) == button:
                is_favorite = button.property("is_favorite")
                db_row_id = self.get_db_row_id(row)

                if is_favorite:
                    button.setIcon(QIcon(self.hollow_star))
                    button.setProperty("is_favorite", False)
                    self.remove_favorite_signal.emit(db_row_id)
                else:
                    button.setIcon(QIcon(self.full_star))
                    button.setProperty("is_favorite", True)
                    self.add_favorite_signal.emit(db_row_id)
                break


    def get_db_row_id(self, row):
        item = self.table.item(row, 0)
        if item:
            return item.data(Qt.ItemDataRole.UserRole)
        return None


    def open_graph_visual(self):
        button = self.sender()
        if button:
            html_path = button.property("html_path")
            if html_path and os.path.exists(html_path):
                chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
                subprocess.Popen([chrome_path, html_path])
            else:
                print("HTML path is missing or doesn't exist.")










