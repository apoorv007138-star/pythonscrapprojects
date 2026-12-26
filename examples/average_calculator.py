"""Calculate the average of numbers entered by the user."""

raw = input("Enter numbers separated by commas: ")
try:
    numbers = [float(value.strip()) for value in raw.split(",") if value.strip()]
    if not numbers:
        raise ValueError("No numbers were provided.")
except ValueError:
    print("Please enter valid numbers separated by commas.")
else:
    print(f"Average: {sum(numbers) / len(numbers):.2f}")
