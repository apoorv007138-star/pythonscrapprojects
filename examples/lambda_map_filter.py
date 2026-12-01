"""Examples of lambda, map(), and filter()."""
numbers = [1, 2, 3, 4, 5, 6]

double = lambda number: number * 2
doubled = list(map(double, numbers))
evens = list(filter(lambda number: number % 2 == 0, numbers))

print("Original:", numbers)
print("Doubled:", doubled)
print("Even numbers:", evens)
