# Задание 5.
import sys
import sqlite3
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QTableWidget, QTableWidgetItem, QLineEdit, 
                             QComboBox, QPushButton, QMessageBox, QHeaderView)

class Database:
    def __init__(self):
        self.conn = sqlite3.connect("movies.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS movies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                genre TEXT NOT NULL,
                rating TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add(self, title, genre, rating):
        self.cursor.execute(
            "INSERT INTO movies (title, genre, rating) VALUES (?, ?, ?)", 
            (title, genre, rating)
        )
        self.conn.commit()

    def get_all(self):
        self.cursor.execute("SELECT title, genre, rating FROM movies")
        return self.cursor.fetchall()


class MovieApp(QWidget):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Архив Фильмов")
        self.resize(500, 400)
        self.initUI()
        self.load_data()

    def initUI(self):
        self.table = QTableWidget(self)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Название", "Жанр", "Оценка"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.input_title = QLineEdit(self)
        self.input_title.setPlaceholderText("Название фильма...")

        self.combo_genre = QComboBox(self)
        self.combo_genre.addItems(["Фантастика", "Боевик", "Комедия", "Драма", "Ужасы"])

        self.combo_rating = QComboBox(self)
        self.combo_rating.addItems(["⭐", "⭐⭐", "⭐⭐⭐", "⭐⭐⭐⭐", "⭐⭐⭐⭐⭐"])

        self.btn_add = QPushButton("Добавить", self)

        form_layout = QHBoxLayout()
        form_layout.addWidget(self.input_title)
        form_layout.addWidget(self.combo_genre)
        form_layout.addWidget(self.combo_rating)
        form_layout.addWidget(self.btn_add)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.table)
        main_layout.addLayout(form_layout)
        self.setLayout(main_layout)

        self.btn_add.clicked.connect(self.add_movie)

    def load_data(self):
        self.table.setRowCount(0)
        movies = self.db.get_all()
        for row_idx, row_data in enumerate(movies):
            self.table.insertRow(row_idx)
            for col_idx, value in enumerate(row_data):
                self.table.setItem(row_idx, col_idx, QTableWidgetItem(str(value)))

    def add_movie(self):
        title = self.input_title.text().strip()
        genre = self.combo_genre.currentText()
        rating = self.combo_rating.currentText()

        if not title:
            QMessageBox.critical(self, "Ошибка", "Поле 'Название' не может быть пустым!")
            return

        self.db.add(title, genre, rating)
        self.load_data()
        self.input_title.clear()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = MovieApp()
    window.show()
    sys.exit(app.exec())
