import sys
from PySide6.QtWidgets import QApplication


from database.db_manager import init_db
from gui.main_window import MainWindow

if __name__ == "__main__":
    init_db()
    
    app = QApplication(sys.argv)
    ventana = MainWindow()
    ventana.show()

    sys.exit(app.exec())