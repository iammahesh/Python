# Data Structures Overview

This lesson demonstrates how Python collections can contain different kinds of
values and summarizes the main operations on lists, sets, tuples, and
dictionaries.

## Lists

Lists are ordered, mutable collections. They can contain mixed data types,
duplicate values, and nested collections.

```python
values = [
    None,
    False,
    3.14,
    "code",
    {"id": 101, "status": "active"},
    [7, 8, 9],
    {2, 4, 6},
    (8, 9),
    42,
]

print(values)
print(type(values))
print(len(values))
```

Common list methods:

| Method | Purpose |
| --- | --- |
| `append()` | Add one item to the end |
| `extend()` | Add multiple items |
| `insert()` | Add an item at an index |
| `remove()` | Remove the first matching item |
| `pop()` | Remove and return an item |
| `clear()` | Remove all items |
| `index()` | Find an item's index |
| `count()` | Count occurrences |
| `sort()` | Sort the list in place |
| `reverse()` | Reverse the list in place |
| `copy()` | Create a shallow copy |

## Sets

Sets contain unique, hashable values and are unordered. Repeated values are
automatically removed.

```python
numbers = {1, 1, 2, 3, 4, 2}
print(numbers)  # {1, 2, 3, 4}
print(2 in numbers)
```

Do not rely on set display order. Set equality is based on members, not order:

```python
print({1, 2, 3} == {3, 2, 1})  # True
```

## Tuples

Tuples are ordered and immutable:

```python
point = (1, 2, 3)
print(len(point))
print((1, 2) == (2, 1))  # False: order matters
```

## Dictionaries

Dictionaries map unique keys to values:

```python
descriptions = {"apple": "A red fruit", "orange": "An orange fruit"}
print(descriptions["apple"])
```

Sets and dictionaries both use curly braces, but sets contain values while
dictionaries contain key-value pairs. Use `set()` for an empty set because `{}`
creates an empty dictionary.
