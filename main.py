import sys

from PySide6.QtWidgets import QApplication
from database import initializeDatabase
from ui.mainWindow import MainWindow

# Run logic below
if __name__ == "__main__":
    initializeDatabase()
    
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())