# Python Tuples and Sets

## Tuples

Tuples store ordered values and cannot be changed after creation.

```python
point = (4, 7)
print(point[0])
```

## Sets

Sets store unique values and are useful for removing duplicates.

```python
colours = {"blue", "green", "blue"}
print(colours)  # blue and green only
colours.add("red")
```

Use a tuple for a fixed collection and a set when uniqueness matters.
