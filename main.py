import random
import os
# List of words used for the Hangman game
WORDS = ['argentina', 'spain', 'france', 'england', 'switzerland', 'belgium', 'norway', 'morocco']

# Symbol used to represent hidden letters
HIDDEN_SYMBOL = "_"

# Maximum number of incorrect guesses allowed
MAX_ATTEMPTS = 6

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
    if len(pattern) != len(candidate):
        return False
    else:
        return all(pattern[i] == "_" or pattern[i] == candidate[i] for i in range(len(pattern)))

def show_possible_matches(pattern):
    matching_results = []
    for word in WORDS:
        if hints_match(pattern, word):
            matching_results.append(word)
    return matching_results

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def hangman(secret_word):
    guessed_letters = []
    mistakes = 0
    stages = [
        """
           -----
           |   |
               |
               |
               |
               |
        """,
        """
           -----
           |   |
           O   |
               |
               |
               |
        """,
        """
           -----
           |   |
           O   |
           |   |
               |
               |
        """,
        """
           -----
           |   |
           O   |
          /|   |
               |
               |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
               |
               |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          /    |
               |
        """,
        """
           -----
           |   |
           O   |
          /|\\  |
          / \\  |
               |
        """
    ]
    while mistakes < MAX_ATTEMPTS:
        if is_word_guessed(secret_word, guessed_letters):
            print(f'Word {secret_word} guessed successfully')
            break
        else:
            clear_screen()
            print(stages[mistakes])
            print(f'Word: {get_guessed_word(secret_word, guessed_letters)}')
            print(f'Available Letters: {get_available_letters(guessed_letters)}')
            print(f'Please provide your input: ')
            user_input = input().lower()
            if user_input in secret_word:
                guessed_letters.append(user_input)
            elif '?' in user_input:
                print(f'Possible matches are: {show_possible_matches(secret_word)}')
            else:
                mistakes += 1
    else:
        print(f'Maximum attempts Exhausted')

def main():
    # Entry point for the game
    chosen_word = choose_word_random()
    hangman(chosen_word)


if __name__ == "__main__":
    main()