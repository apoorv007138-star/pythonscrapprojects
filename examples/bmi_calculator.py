"""Calculate BMI from height and weight."""

try:
    weight = float(input("Weight in kilograms: "))
    height = float(input("Height in metres: "))
    if weight <= 0 or height <= 0:
        raise ValueError
except ValueError:
    print("Please enter positive numbers for weight and height.")
else:
    bmi = weight / (height ** 2)
    print(f"Your BMI is {bmi:.1f}")
