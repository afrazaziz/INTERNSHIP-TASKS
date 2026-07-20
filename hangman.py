# Import random module
import random

# Five predefined words
wordList = ["revo", "corolla", "mehran", "coure", "corolla"]

# Select one random word
selectedWord = random.choice(wordList)

# Store the number of incorrect guesses
incorrectGuesses = 0

# Maximum incorrect guesses allowed
maximumGuesses = 6

# Display game heading
print("===== HANGMAN GAME =====")
print("Guess the hidden word.")
print("Maximum incorrect guesses:", maximumGuesses)

# Display one underscore for every letter
for x in range(len(selectedWord)):
    print("_", end=" ")

# Move the cursor to the next line
print()

# Take one letter from the user
userGuess = input("Enter a letter: ")

# Convert capital input into lowercase
userGuess = userGuess.lower()

# Initially assume that the guess is incorrect
correctGuess = False

# Check the user's input against every letter
for x in range(len(selectedWord)):

    if userGuess == selectedWord[x]:
        correctGuess = True

# Display the result
if correctGuess == True:
    print("Correct guess.")

else:
    incorrectGuesses = incorrectGuesses + 1
    print("Incorrect guess.")
    print("Incorrect guesses:", incorrectGuesses)