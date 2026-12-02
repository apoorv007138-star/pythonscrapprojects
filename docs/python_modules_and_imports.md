# Python modules and imports

A module is a Python file containing code that can be reused in another program.

## Import a whole module

```python
import math

print(math.sqrt(81))
```

## Import a specific function

```python
from random import randint

print(randint(1, 10))
```

## Use an alias

```python
import datetime as dt

print(dt.date.today())
```

## Protect code that should only run directly

```python
def main():
    print("Hello from this module!")

if __name__ == "__main__":
    main()
```

Keep related functions and classes together in modules to make projects easier to maintain.
