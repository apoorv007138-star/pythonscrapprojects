# Python List Comprehensions

List comprehensions offer a concise way to create lists.

```python
numbers = [1, 2, 3, 4, 5]
squares = [number ** 2 for number in numbers]
evens = [number for number in numbers if number % 2 == 0]

print(squares)
print(evens)
```

The general pattern is `[expression for item in iterable if condition]`. Use regular loops when they make complex logic easier to understand.
