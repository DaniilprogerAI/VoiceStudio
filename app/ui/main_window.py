from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QListWidget
)
from PySide6.QtCore import QTimer

from core.model_manager import get_models


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Voice Studio")
        self.setMinimumSize(900, 500)

        central = QWidget()
        main_layout = QHBoxLayout()

        # Левая панель — модели
        left_layout = QVBoxLayout()
        left_title = QLabel("🎭 Модели")
        left_title.setStyleSheet("font-size: 18px;")

        self.model_list = QListWidget()

        refresh_button = QPushButton("🔄 Обновить список")
        refresh_button.clicked.connect(self.load_models)

        left_layout.addWidget(left_title)
        left_layout.addWidget(self.model_list)
        left_layout.addWidget(refresh_button)

        # Правая панель — заглушка
        right_layout = QVBoxLayout()
        right_title = QLabel("🎙 Панель управления")
        right_title.setStyleSheet("font-size: 18px;")

        right_layout.addWidget(right_title)
        right_layout.addStretch()

        main_layout.addLayout(left_layout, 1)
        main_layout.addLayout(right_layout, 2)

        central.setLayout(main_layout)
        self.setCentralWidget(central)

        self.load_models()
        self.start_auto_refresh()

    def load_models(self):
        self.model_list.clear()
        for model in get_models():
            self.model_list.addItem(model)

    def start_auto_refresh(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.load_models)
        self.timer.start(2000)  # обновление каждые 2 секунды
