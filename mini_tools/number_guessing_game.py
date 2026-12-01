"""Guess a randomly selected number between 1 and 100."""
import random

def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("I'm thinking of a number from 1 to 100.")
    while True:
        raw = input("Your guess (or q to quit): ").strip()
        if raw.lower() == "q":
            print(f"The number was {secret}.")
            return
        try:
            guess = int(raw)
        except ValueError:
            print("Enter a whole number.")
            continue
        if not 1 <= guess <= 100:
            print("Choose a number between 1 and 100.")
            continue
        attempts += 1
        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"You got it in {attempts} attempts!")
            return

if __name__ == "__main__":
    play()
