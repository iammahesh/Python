# Data Types in Python

A data type describes the kind of value stored in a variable. Python provides
several built-in data types for representing text, numbers, collections, and
the absence of a value.

## Common built-in types

| Type | Description | Example |
| --- | --- | --- |
| `str` | Text | `"John Doe"` |
| `int` | Whole number | `30` |
| `float` | Decimal number | `3.14` |
| `bool` | `True` or `False` | `True` |
| `complex` | Complex number | `2 + 3j` |
| `NoneType` | No value | `None` |
| `list` | Ordered, changeable collection | `[1, 2, 3]` |
| `tuple` | Ordered, unchangeable collection | `(1, 2, 3)` |
| `set` | Unordered collection of unique values | `{1, 2, 3}` |
| `dict` | Key-value collection | `{ "name": "John" }` |

## Examples

```python
name = "John Doe"                  # str
age = 30                           # int
is_student = True                  # bool
float_number = 3.14               # float
complex_number = 2 + 3j           # complex
no_value = None                    # NoneType

numbers = [1, 2, 3, 4, 5]          # list
person = {"name": "John", "age": 30}  # dict
coordinates = (1, 2, 3)           # tuple
unique_numbers = {1, 2, 3, 4, 5}  # set
```

Use `type()` to inspect a value's type:

```python
print(type(name))  # <class 'str'>
print(type(age))   # <class 'int'>
```

## Constants

Python does not enforce constants, but uppercase names communicate that a value
should not be changed:

```python
MAX_USERS = 100
```
