
import random
from collections import Counter
from pathlib import Path

def load_dictionary(file_path):
    with open(file_path, encoding='utf-8') as f:
        words = [word for line in f if len(word := line.strip().lower()) == 5 and word.isalpha()]
    return words

def is_valid_guess(g, guesses):
    return len(g) == 5 and g in guesses

def evaluate_guess(g, word):
    remaining = Counter(w for x, w in zip(g, word) if x != w)
    colors = []
    for x, w in zip(g, word):
        if x == w:
            colors.append("\033[32m")
        elif remaining[x] > 0:
            colors.append("\033[33m")
            remaining[x] -= 1
        else:
            colors.append("\033[0m")
    return "".join(color + letter for color, letter in zip(colors, g)) + "\033[0m"

def wordle(guesses, answers):
    print("Welcome to PY_World !!! You Get 6 chances to guess a 5-letter word, To Win the Game!!!")
    s_word = random.choice(answers).lower()

    attempts = 1
    max_attempts = 6

    while attempts <= max_attempts:
        g = input("Enter Guess #" + str(attempts) + ": ").lower()
        
        if not is_valid_guess(g, guesses):
            print("Invalid guess. Please enter an English word with 5 letters.")
            continue

        if g == s_word:
            print("Congratulations!!! You guessed the word:", s_word)
            break

        attempts += 1
        feedback = evaluate_guess(g, s_word)
        print(feedback)
    
    if attempts > max_attempts:
        print("Game over. The secret word was:", s_word)

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    try:
        guesses = load_dictionary(root / "guesses.txt")
        answers = load_dictionary(root / "answer.txt")
        if not guesses or not answers:
            raise ValueError("Dictionary is empty")
        wordle(set(guesses) | set(answers), answers)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"Unable to start game: {exc}")
