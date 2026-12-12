# Python Dictionaries

A dictionary stores information as key-value pairs.

```python
student = {"name": "Asha", "year": 1}

print(student["name"])
student["course"] = "Python"

for key, value in student.items():
    print(key, value)
```

- Keys are used to look up values.
- Use `dict.get()` when a key might be missing.
- Use `.items()` to loop over keys and values together.
