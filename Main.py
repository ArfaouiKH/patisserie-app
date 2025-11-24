# main.py

import sys
from PySide6.QtWidgets import QApplication
from window.LoginWindow import LoginWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    login_window = LoginWindow()
    login_window.showMaximized()
    sys.exit(app.exec())
