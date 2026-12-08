"""A tiny number guessing game for the terminal."""

import random

secret = random.randint(1, 10)
print("I'm thinking of a number from 1 to 10.")

while True:
    try:
        guess = int(input("Your guess: "))
    except ValueError:
        print("Please enter a whole number.")
        continue

    if guess == secret:
        print("Correct! You got it.")
        break
    if guess < secret:
        print("Too low. Try again.")
    else:
        print("Too high. Try again.")
