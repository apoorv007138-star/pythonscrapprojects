"""Remove duplicate values while preserving their order."""

values = input("Enter items separated by commas: ").split(",")
unique_values = list(dict.fromkeys(item.strip() for item in values if item.strip()))

print("Unique items:")
for item in unique_values:
    print("-", item)
