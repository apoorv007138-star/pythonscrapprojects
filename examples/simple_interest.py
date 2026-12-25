"""Calculate simple interest and the final amount."""

try:
    principal = float(input("Principal amount: "))
    rate = float(input("Annual rate (percent): "))
    years = float(input("Time in years: "))
    if principal < 0 or rate < 0 or years < 0:
        raise ValueError
except ValueError:
    print("Please enter valid non-negative numbers.")
else:
    interest = principal * rate * years / 100
    print(f"Simple interest: {interest:.2f}")
    print(f"Final amount: {principal + interest:.2f}")
