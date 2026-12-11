from PySide6.QtWidgets import QInputDialog, QMainWindow, QMessageBox, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QPushButton, QStackedWidget
from PySide6.QtCore import Qt
from database import getConnection
from decks import createDeck, removeDeck
from ui.deckEditor import DeckEditor
from ui.studyWindow import StudyWindow
from pathlib import Path

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        programName = "Study Guide Creator"
        
        # Window properties
        self.setWindowTitle(programName)
        self.resize(900,600)
        
        # Widget Stack
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)
        
        self.deckSelection = QWidget()
        self.stack.addWidget(self.deckSelection)
        
        # Vertical Layout
        layout = QVBoxLayout()
        self.deckSelection.setLayout(layout)
        
        # Title
        title = QLabel(programName)
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Deck List
        self.deckList = QListWidget()
        
        # Horizontal Button Layout
        buttonLayout = QHBoxLayout()
        
        createDecksButton = QPushButton("Create New Deck")
        editDeckButton = QPushButton("Edit Deck")
        studyDeckButton = QPushButton("Study Deck")
        deleteDeckButton = QPushButton("Delete Deck")
        
        ## Layout Management
        layout.addWidget(title)
        layout.addWidget(self.deckList)
        layout.addWidget(createDecksButton)
        layout.addWidget(editDeckButton)
        layout.addWidget(studyDeckButton)
        layout.addWidget(deleteDeckButton) 
        layout.addLayout(buttonLayout)
        
        createDecksButton.clicked.connect(self.handleCreateDeck)
        editDeckButton.clicked.connect(self.handleEditDeck)
        studyDeckButton.clicked.connect(self.handleStudyDeck)
        deleteDeckButton.clicked.connect(self.handleDeleteDeck)
        
        # Retrieve decks/populate list
        self.refreshDecks()
        
        # Widget Stacks
        self.deckEditor = DeckEditor()
        self.studyWindow = StudyWindow()
        
        self.stack.addWidget(self.deckEditor)
        self.stack.addWidget(self.studyWindow)
        
        self.deckEditor.backRequested.connect(self.returnFromDeckEditor)
        self.studyWindow.backRequested.connect(lambda: self.stack.setCurrentWidget(self.deckSelection))
        
    def returnFromDeckEditor(self):
        # Update counts for cards added/removed via editor
        self.refreshDecks()
        self.stack.setCurrentWidget(self.deckSelection)
    
    def refreshDecks(self):
        #Find SQL file
        queryPath = Path(__file__).resolve().parent.parent/"queries"/"cardCount.sql"
        query = queryPath.read_text(encoding = "utf-8")
        
        connection = getConnection()
        try:
            decks = connection.execute(query).fetchall()
        finally:
            connection.close()
        
        self.deckList.clear()
        
        for deckID, deckName, cardCount in decks:
            cardLabel = "card" if cardCount == 1 else "cards"
            item = QListWidgetItem(f"{deckName} ({cardCount} {cardLabel})")
            item.setData(Qt.ItemDataRole.UserRole, deckID)
            self.deckList.addItem(item)
            
    def getSelectedDeck(self):
        selectedItems = self.deckList.selectedItems()
        
        if not selectedItems:
            return None
        
        return selectedItems[0].data(Qt.ItemDataRole.UserRole)
    
    # Behavior of Create Deck button
    def handleCreateDeck(self):
        deckName, accepted = QInputDialog.getText(self, "Create new Deck", "Enter deck name: ")
        
        if not accepted or not deckName.strip():
            return
        
        createDeck(deckName.strip())
        
        self.refreshDecks()
        
    # Behavior of Delete Deck button
    def handleDeleteDeck(self):
        deckID = self.getSelectedDeck()
        
        if deckID is None:
            QMessageBox.warning(self, "No Selection", "Please select a deck you want to delete.")
            return
        
        confirmation = QMessageBox.question(self, "Delete Deck", "Are you sure you want to delete this deck?", QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        
        if confirmation != QMessageBox.StandardButton.Yes:
            return
        
        removeDeck(deckID)
        
        self.refreshDecks()
        
    # Behavior of Edit Deck button
    def handleEditDeck(self):
        deckID = self.getSelectedDeck()
        
        print(f"Selected deck ID: {deckID}")
        
        if deckID is None:
            QMessageBox.warning(self, "No Selection", "Please select a deck to edit.")
            return
        
        self.deckEditor.loadDeck(deckID)
        self.stack.setCurrentWidget(self.deckEditor)
    
    # Behavior of Study Deck button
    def handleStudyDeck(self):
        deckID = self.getSelectedDeck()
        
        if deckID is None:
            QMessageBox.warning(self, "No Selection", "Please select a deck to study.")
            return
        
        
        self.studyWindow.loadDeck(deckID)
        self.stack.setCurrentWidget(self.studyWindow)