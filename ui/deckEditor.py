from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, Signal

class DeckEditor(QWidget):
    backRequested = Signal()
    
    def __init__(self):
        super().__init__()
        
        # Vertical Layout
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        # Title
        title = QLabel("Deck Editor")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)
        
        # Buttons
        backButton = QPushButton("Back to Main Menu")
        layout.addWidget(backButton)
        
        backButton.clicked.connect(self.backRequested.emit)