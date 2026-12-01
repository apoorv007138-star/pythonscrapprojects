# Python error handling

Exceptions are errors that happen while a program is running. Use `try` and `except` to handle expected problems gracefully.

## Basic example

```python
try:
    age = int(input("Enter your age: "))
    print(f"Next year you will be {age + 1}.")
except ValueError:
    print("Please enter a whole number.")
```

## Using else and finally

- `else` runs when the `try` block succeeds.
- `finally` runs whether an exception occurred or not.

```python
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Calculation finished.")
```

Catch specific exceptions where possible instead of hiding every error with a bare `except`.
