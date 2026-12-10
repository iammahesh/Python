# Data Types in Python

## Definition

A data type describes what kind of value an object represents and what operations are available for it. This lesson covers common numeric, text, Boolean, collection, and `None` types, along with type checking.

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

## Definition: values and types

A **type** defines what a value represents and which operations are valid for
it. Use `type(value)` for a quick inspection. For a yes/no type check in code,
prefer `isinstance(value, expected_type)` because it also handles subclasses:

```python
value = 42
print(isinstance(value, int))  # True
```

Numbers support arithmetic, strings support text operations, and collections
store multiple values. `None` means “no value”; it is not the same as `0`, an
empty string, or `False`.

## Mutable and immutable values

Lists, sets, and dictionaries are mutable: their contents can change. Numbers,
strings, tuples, and Boolean values are immutable: an apparent change creates a
new value. This distinction matters when two names refer to the same object.

```python
items = ["pen"]
alias = items
alias.append("book")
print(items)  # ['pen', 'book']
```

## Common mistakes

- `type(3.0)` is `float`, even though the value is mathematically whole.
- `None` should be compared with `is None`, not normally with `== None`.
- `{}` is an empty dictionary; use `set()` for an empty set.
- A string such as `"12"` is text until it is explicitly converted to a number.

## Practice and summary

Create one value of each scalar type in the table and print its type. Then make
a list and a tuple, attempting one mutation on each and observing why only the
list can be changed. Types describe values; mutability describes whether their
contents can change.
