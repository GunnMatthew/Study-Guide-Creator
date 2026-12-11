from PySide6.QtWidgets import QTableWidgetItem, QAbstractItemView, QHeaderView, QTableWidget, QHBoxLayout, QInputDialog, QMessageBox, QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem, QPushButton
from PySide6.QtCore import Qt, Signal
from database import getConnection
from flashcards import addFlashCard, getFlashcard, editFlashcard, removeFlashcard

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
        
        # Flashcard Table
        self.flashcardList = QTableWidget()
        
        self.flashcardList.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        
        self.flashcardList.setColumnCount(2)
        self.flashcardList.setHorizontalHeaderLabels(["Question", "Answer"])
        
        self.flashcardList.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        
        self.flashcardList.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        
        self.flashcardList.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        
        # Back Button
        backButton = QPushButton("Back to Main Menu")
        
        ## Button Cluster
        self.addButton = QPushButton("Add Flashcard")
        self.editButton = QPushButton("Edit Flashcard")
        self.deleteButton = QPushButton("Delete Flashcard")
        
        buttonCluster = QHBoxLayout()
        
        buttonCluster.addWidget(self.addButton)
        buttonCluster.addWidget(self.editButton)
        buttonCluster.addWidget(self.deleteButton)
        
        
        ## Layout Management
        layout.addWidget(title)
        layout.addWidget(self.flashcardList)
        layout.addLayout(buttonCluster)
        layout.addWidget(backButton)
        
        ## Button Connections
        self.addButton.clicked.connect(self.handleAddFlashcard)
        self.editButton.clicked.connect(self.handleEditFlashcard)
        self.deleteButton.clicked.connect(self.handleDeleteFlashcard)
        backButton.clicked.connect(self.backRequested.emit)
    
    def loadDeck(self, deckID):
            self.deckID = deckID
            self.refreshFlashcards()
            
    def refreshFlashcards(self):
        self.flashcardList.setRowCount(0)
        
        connection = getConnection()
        cursor = connection.cursor()
        
        cursor.execute("""SELECT ID, Question, Answer
                       FROM Flashcards
                       WHERE deckID = ?""", (self.deckID,))
        
        flashcards = cursor.fetchall()
        
        for row, card in enumerate(flashcards):
            self.flashcardList.insertRow(row)
            
            questionItem = QTableWidgetItem(card[1])
            answerItem = QTableWidgetItem(card[2])
            
            questionItem.setData(Qt.ItemDataRole.UserRole, card[0])
            
            self.flashcardList.setItem(row, 0, questionItem)
            self.flashcardList.setItem(row, 1, answerItem)
        
        connection.close()
        
    def handleAddFlashcard(self):
        question, accepted = QInputDialog.getText(self, "Add Flashcard", "Enter Question: ")
        
        if not accepted or not question.strip():
            return
        
        answer, accepted = QInputDialog.getMultiLineText(self, "Add Flashcard", "Enter Answer: ")
        
        if not accepted or not answer.strip():
            return
        
        addFlashCard(self.deckID, question.strip(), answer.strip())
        
        self.refreshFlashcards()
        
    def getSelectedFlashcard(self):
        selectedRow = self.flashcardList.currentRow()
        
        if selectedRow == -1:
            return None
        
        questionItem = self.flashcardList.item(selectedRow, 0)
        
        if questionItem is None:
            return None
        
        return questionItem.data(Qt.ItemDataRole.UserRole)
    
    def handleEditFlashcard(self):
        cardID = self.getSelectedFlashcard()
        
        if cardID is None:
            QMessageBox.warning(self, "No selection", "Please select a flashcard to edit.")
            
            return
        
        flashcard = getFlashcard(cardID)
        
        if flashcard is None:
            QMessageBox.warning(self, "Flashcard not found", "Ensuring you selected a flashcard!")
            
            return
        
        question, accepted = QInputDialog.getText(self, "Edit Flashcard", "Edit Question:", text = flashcard[0])
        
        if not accepted or not question.strip():
            return
        
        answer, accepted = QInputDialog.getMultiLineText(self, "Edit Flashcard", "Edit Answer:", text = flashcard[1])
        
        if not accepted or not answer.strip():
            return
        
        editFlashcard(cardID, question.strip(), answer.strip())
        
        self.refreshFlashcards()
        
    def handleDeleteFlashcard(self):
        cardID = self.getSelectedFlashcard()
        
        if cardID is None:
            QMessageBox.warning(self, "No selection", "Please select a flashcard to delete.")
                    
            return
        
        confirmation = QMessageBox.question(self, "Delete Flashcard", "Are you sure you wish to delete this flashcard?",
                                            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, QMessageBox.StandardButton.No)
        
        if confirmation != QMessageBox.StandardButton.Yes:
            return
        
        removeFlashcard(cardID)
        
        self.refreshFlashcards()