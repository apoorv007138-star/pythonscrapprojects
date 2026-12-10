"""Calculate a tip and split a restaurant bill."""

bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percentage: "))
people = int(input("Number of people: "))

if bill < 0 or tip_percent < 0 or people < 1:
    print("Please enter valid positive values.")
else:
    total = bill * (1 + tip_percent / 100)
    print(f"Total with tip: {total:.2f}")
    print(f"Each person pays: {total / people:.2f}")
