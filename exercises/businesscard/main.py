import sys
from PyQt6.QtWidgets import QApplication
# from card_app import CardApp
from card_app_grid import CardApp


def main():

    app = QApplication(sys.argv)

    w = CardApp()

    sys.exit(app.exec())


if __name__ == '__main__':
    main()

