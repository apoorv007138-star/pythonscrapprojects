"""Play rock, paper, scissors against the computer."""

import random

choices = ["rock", "paper", "scissors"]
player = input("Choose rock, paper, or scissors: ").strip().lower()

if player not in choices:
    print("Please choose rock, paper, or scissors.")
else:
    computer = random.choice(choices)
    print("Computer chose:", computer)
    if player == computer:
        print("It's a tie!")
    elif (player, computer) in [("rock", "scissors"), ("paper", "rock"), ("scissors", "paper")]:
        print("You win!")
    else:
        print("Computer wins!")
