from PySide6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt, Signal
from database import getConnection

class StudyWindow(QWidget):
    backRequested = Signal()
    
    def __init__(self):
        super().__init__()
        
        layout = QVBoxLayout()
        self.setLayout(layout)
        
        self.questionLabel = QLabel("Question here")
        self.questionLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.questionLabel.setWordWrap(True)
        
        self.answerLabel = QLabel("Answer here")
        self.answerLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.answerLabel.setWordWrap(True)
        
        # Buttons
        self.revealButton = QPushButton("Reveal Answer")
        self.shuffleButton = QPushButton("Shuffle Deck")
        self.nextButton = QPushButton("Next Question")
        self.previousButton = QPushButton("Previous Question")
        self.backButton = QPushButton("Back")
        
        buttonLayout = QHBoxLayout()
        
        buttonLayout.addWidget(self.previousButton)
        buttonLayout.addWidget(self.revealButton)
        buttonLayout.addWidget(self.shuffleButton)
        buttonLayout.addWidget(self.nextButton)
        
        ## Layout Management
        layout.addWidget(self.questionLabel)
        layout.addWidget(self.answerLabel)
        layout.addStretch()
        layout.addLayout(buttonLayout)
        layout.addWidget(self.backButton)
        
        # Button Connections
        self.revealButton.clicked.connect(self.revealAnswer)
        self.nextButton.clicked.connect(self.nextFlashcard)
        self.previousButton.clicked.connect(self.prevFlashcard)
        self.backButton.clicked.connect(self.backRequested.emit)
        
    def loadDeck(self, deckID):
        self.deckID = deckID
        
        connection = getConnection()
        cursor = connection.cursor()
        
        cursor.execute("""SELECT ID, Question, Answer FROM Flashcards
                       WHERE DeckID = ?""", (self.deckID,))
        
        self.flashcards = cursor.fetchall()
        
        connection.close()
        
        self.currentCardIndex = 0
        
        self.displayFlashcard()
        
    def displayFlashcard(self):
        if not self.flashcards:
            self.questionLabel.setText("This deck has no flashcards.")
            self.answerLabel.clear()
            return
        
        flashcard = self.flashcards[self.currentCardIndex]
        
        self.questionLabel.setText(flashcard[1])
        self.answerLabel.hide()
        
    def revealAnswer(self):
        if not self.flashcards:
            return
        
        flashcard = self.flashcards[self.currentCardIndex]
        
        self.answerLabel.setText(flashcard[2])
        self.answerLabel.show()
        
    def nextFlashcard(self):
        if not self.flashcards:
            return
        
        self.currentCardIndex = (self.currentCardIndex + 1) % len(self.flashcards)
        
        self.displayFlashcard()
        
    def prevFlashcard(self):
        if not self.flashcards:
            return
        
        self.currentCardIndex = (self.currentCardIndex - 1) % len(self.flashcards)
        
        self.displayFlashcard()
            