import sys

from PySide6.QtWidgets import QApplication
from app.ui.dashboard import Dashboard
from app.database.db import initialize_database


if __name__ == "__main__":

    initialize_database()

    app = QApplication(sys.argv)

    window = Dashboard()
    window.show()

    sys.exit(app.exec())