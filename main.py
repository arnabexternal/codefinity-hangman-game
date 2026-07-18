import random

# List of words used for the Hangman game
WORDS = ['Argentina', 'Spain', 'France', 'Engalnd', 'Switzerland', 'Belgium', 'Norway', 'Morocco']

# Symbol used to represent hidden letters
HIDDEN_SYMBOL = "_"

# Maximum number of incorrect guesses allowed
MAX_GUESSES = 8
MAX_ATTEMPTS = 8


def main():
    # Entry point for the game
    pass


if __name__ == "__main__":
    main()

def choose_word_random():
    return random.choice(WORDS)

def is_word_guessed(secret_word, guessed_letters):
    return all(letter in guessed_letters for letter in secret_word)

def get_guessed_word(secret_word, guessed_letters):
    return "".join([letter if letter in guessed_letters else "_" for letter in secret_word])

def get_available_letters(guessed_letters):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return "".join([char for char in alphabet if char not in guessed_letters])

def hints_match(pattern, candidate):
    if len() != len():
        
    return all(pattern[i] == "_" or pattern[i] == candidate[i] for i in range(len(pattern)))