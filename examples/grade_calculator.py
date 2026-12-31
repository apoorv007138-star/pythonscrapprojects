"""Calculate a simple letter grade from a percentage."""

try:
    score = float(input("Enter score (0-100): "))
    if not 0 <= score <= 100:
        raise ValueError
except ValueError:
    print("Please enter a score from 0 to 100.")
else:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    print("Grade:", grade)
