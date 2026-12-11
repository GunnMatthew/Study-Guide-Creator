-- Count flashcards, keep empty decks
SELECT
    Decks.ID,
    Decks.Name,
    COUNT(Flashcards.ID) AS CardCount
FROM decks
LEFT JOIN Flashcards ON Flashcards.DeckID = Decks.ID
GROUP BY Decks.ID, Decks.Name
ORDER BY Decks.ID;