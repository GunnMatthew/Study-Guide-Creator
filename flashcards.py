from database import getConnection
from pathlib import Path

def viewFlashCards(deckID):
    connection = getConnection()
    cursor = connection.cursor()
    
    cursor.execute("""SELECT * FROM Flashcards
                        WHERE deckID = ?""", (deckID,))
    
    flashcards = cursor.fetchall()
    
    if not flashcards:
        print('\nThis deck has no flashcards.  Consider adding some!\n')
        connection.close()
        return
    
    for card in flashcards:
        print(card)
        
    connection.close()

def addFlashCard(deckID, question, answer):
    connection = getConnection()
    cursor = connection.cursor()
    
    cursor.execute("""INSERT INTO Flashcards (DeckID, Question, Answer)
                   VALUES (?, ?, ?)""", (deckID, question, answer))
    
    connection.commit()
    connection.close()

def getFlashcard(cardID):
    connection = getConnection()
    cursor = connection.cursor()
    
    cursor.execute("""SELECT Question, Answer FROM Flashcards
                   WHERE ID = ?""", (cardID,))
    
    flashcard = cursor.fetchone()
    
    connection.close()
    
    return flashcard

def editFlashcard(cardID, question, answer):
    # Get our SQL file
    queryPath = Path(__file__).resolve().parent/"queries"/"updateFlashcards.sql"
    query = queryPath.read_text(encoding = "utf-8")
    
    connection = getConnection()
    
    try:
        connection.execute(query, (question, answer, cardID))
        connection.commit()
    finally:
        connection.close()

def removeFlashcard(cardID):
    connection = getConnection()
    cursor = connection.cursor()
    
    cursor.execute("""DELETE FROM Flashcards
                   WHERE ID = ?""", (cardID,))
    
    connection.commit()
    connection.close()