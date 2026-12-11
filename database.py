import sqlite3
from pathlib import Path

def getConnection():
    connection = sqlite3.connect("studyGuide.db")
    connection.execute("PRAGMA foreign_keys = ON") # Enables fk enforcement
    return connection

def initializeDatabase():
    connection = getConnection()
    
    try:
        version = connection.execute("PRAGMA user_version").fetchone()[0]
        # if DB doesnt' exist, version = 0
        if version >= 1: return
        
        # Find migration relative to this file
        migrationPath = (Path(__file__).resolve().parent/"migrations"/"001_initial_schema.sql")
        
        migrationSQL = migrationPath.read_text(encoding="utf-8")
        
        # Apply schema and record version 1
        connection.executescript(f"BEGIN;\n{migrationSQL}\nPRAGMA user_version =1;\nCOMMIT;")
        
    finally:
        connection.close()
    

#def initializeDatabase():
#    connection = getConnection()
#    
#    # Create cursor to send queries, create intial decks table
#    cursor = connection.cursor()
#    
#    # Create Decks table
#    cursor.execute("""CREATE TABLE IF NOT EXISTS Decks (
#                        ID INTEGER PRIMARY KEY,
#                        Name TEXT NOT NULL)""")
#    
#     # Create Flashcards table
#    cursor.execute("""CREATE TABLE IF NOT EXISTS Flashcards (
#                        ID INTEGER PRIMARY KEY,
#                        DeckID INTEGER NOT NULL,
#                        Question TEXT NOT NULL,
#                        Answer TEXT NOT NULL,
#                        FOREIGN KEY (DeckID) REFERENCES Decks(ID))""")
#    
#    connection.commit()
#    connection.close() # close database
    