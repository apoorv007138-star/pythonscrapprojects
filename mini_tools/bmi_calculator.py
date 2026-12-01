"""Calculate Body Mass Index from weight and height."""
def calculate_bmi(weight_kg, height_m):
    if weight_kg <= 0 or height_m <= 0:
        raise ValueError("Weight and height must be positive.")
    return weight_kg / (height_m ** 2)

def category(bmi):
    if bmi < 18.5:
        return "Underweight"
    if bmi < 25:
        return "Healthy range"
    if bmi < 30:
        return "Overweight"
    return "Obesity range"

def main():
    try:
        weight = float(input("Weight in kg: "))
        height = float(input("Height in metres: "))
        bmi = calculate_bmi(weight, height)
        print(f"Your BMI is {bmi:.1f} ({category(bmi)}).")
        print("BMI is a screening measure, not a diagnosis.")
    except ValueError as error:
        print("Please enter valid positive numbers.", error)

if __name__ == "__main__":
    main()
