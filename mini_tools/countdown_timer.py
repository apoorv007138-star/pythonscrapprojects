"""A simple countdown timer."""
import time

def countdown(seconds):
    if seconds < 0:
        raise ValueError("Seconds cannot be negative.")
    while seconds:
        minutes, remaining = divmod(seconds, 60)
        print(f"\rTime left: {minutes:02d}:{remaining:02d}", end="", flush=True)
        time.sleep(1)
        seconds -= 1
    print("\rTime's up!                 ")

def main():
    try:
        countdown(int(input("Countdown seconds: ")))
    except ValueError as error:
        print("Please enter a non-negative whole number.", error)

if __name__ == "__main__":
    main()
