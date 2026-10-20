from database import getConnection

# Function to create a new deck
def createDeck(deckName): 
    connection = getConnection()
        
    # Create cursor to send queries, create intial decks table
    cursor = connection.cursor()
    cursor.execute("INSERT INTO Decks (Name) Values (?)", (deckName,))
        
    connection.commit()
    connection.close()

# Function shows decks
def viewDecks():
    connection = getConnection()
    
    cursor = connection.cursor()
    
    cursor.execute("SELECT * FROM Decks")
    decks = cursor.fetchall()
    
    if not decks:
        print('There are no created decks.\n')
        connection.close()
        return
    
    for deck in decks:
        print(f'\nID:{deck[0]} Name:{deck[1]}')
    
    connection.close()
    
def editDeck():
    # Doesn't do anything now.  Later, renaming?
    connection = getConnection()
    
    cursor = connection.cursor()
    
    viewDecks()
    
    deckSelection = input('Enter the ID # of the deck you wish to edit: ')
    
    cursor.execute("""SELECT Name FROM Decks
                            WHERE ID = ?""", (deckSelection,))
    
    selectedDeck = cursor.fetchone()
    
    if selectedDeck is None:
        print('\nDeck not found.\n')
        connection.close()
        return
    
    print(f'\nEditing deck: {selectedDeck[0]}\n')
    
    connection.close()
    
    return deckSelection
    
def studyDeck():
    pass

# Function shows decks, takes user input for which deck to delete, and gives confirmation of deletion
## Need to revisit later to fix logic with fk enforcement, I believe.
def removeDeck(deckID):
    connection = getConnection()
    cursor = connection.cursor()
    
    # Remove flashcards from deck, then remove deck
    cursor.execute("DELETE FROM Flashcards WHERE DeckID = ?", (deckID,))
    cursor.execute("DELETE FROM Decks WHERE ID = ?", (deckID,))
    
    connection.commit()
    connection.close()