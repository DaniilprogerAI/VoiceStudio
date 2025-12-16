import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import MainWindow

DARK_STYLE = """
QWidget {
    background-color: #1e1e1e;
    color: #dddddd;
    font-size: 14px;
}

QPushButton {
    background-color: #2d2d2d;
    border: 1px solid #444;
    padding: 6px;
    border-radius: 6px;
}

QPushButton:hover {
    background-color: #3a3a3a;
}

QListWidget {
    background-color: #252526;
    border: 1px solid #444;
}

QLineEdit {
    background-color: #252526;
    border: 1px solid #444;
    padding: 4px;
}
"""

def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(DARK_STYLE)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
