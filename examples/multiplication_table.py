"""Print a multiplication table for a chosen number."""

try:
    number = int(input("Which number's table? "))
except ValueError:
    print("Please enter a whole number.")
else:
    for multiplier in range(1, 11):
        print(f"{number} x {multiplier} = {number * multiplier}")
