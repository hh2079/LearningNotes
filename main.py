import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow
from ui.theme import LIGHT_THEME_QSS


def main():
    app = QApplication(sys.argv)
    app.setStyleSheet(LIGHT_THEME_QSS)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
