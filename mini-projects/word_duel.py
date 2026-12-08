"""Guess the hidden programming word in six tries. Run with Python 3."""
import random
from collections import Counter

WORDS = "array float stack queue tuple class yield range bytes super".split()

def score(secret, guess):
    marks = ["-"] * len(secret)
    left = Counter()
    for i, letter in enumerate(secret):
        if letter == guess[i]:
            marks[i] = "="
        else:
            left[letter] += 1
    for i, letter in enumerate(guess):
        if marks[i] == "-" and left[letter]:
            marks[i] = "+"
            left[letter] -= 1
    return "".join(marks)

if __name__ == "__main__":
    secret = random.choice(WORDS)
    print("Guess a five-letter Python word. = exact, + misplaced, - absent")
    for turn in range(1, 7):
        guess = input(f"{turn}/6 > ").strip().lower()
        while len(guess) != 5 or not guess.isalpha():
            guess = input("Enter five letters > ").strip().lower()
        print(score(secret, guess))
        if guess == secret:
            print("You won!")
            break
    else:
        print("The word was", secret)
