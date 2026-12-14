"""Count down from a number of seconds."""

import time

try:
    seconds = int(input("Countdown seconds: "))
    if seconds < 0:
        raise ValueError
except ValueError:
    print("Please enter a non-negative whole number.")
else:
    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds -= 1
    print("Time's up!")
