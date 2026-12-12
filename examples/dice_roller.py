"""Roll one or more six-sided dice."""

import random

try:
    count = int(input("How many dice should I roll? "))
    if count < 1:
        raise ValueError
except ValueError:
    print("Please enter a positive whole number.")
else:
    rolls = [random.randint(1, 6) for _ in range(count)]
    print("Rolls:", rolls)
    print("Total:", sum(rolls))
