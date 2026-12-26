"""Calculate the factorial of a non-negative integer."""

try:
    number = int(input("Enter a non-negative integer: "))
    if number < 0:
        raise ValueError
except ValueError:
    print("Please enter a non-negative whole number.")
else:
    factorial = 1
    for value in range(2, number + 1):
        factorial *= value
    print(f"{number}! = {factorial}")
