# Data Structures Overview

## Definition

A **data structure** organizes values so a program can store, retrieve, and
update them. Python's built-in collections differ in order, mutability,
uniqueness, and lookup behavior; choosing the matching structure makes code
clearer and operations more predictable.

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

## Choosing a collection

Choose a list when order and duplicates matter, a tuple for a fixed ordered
record, a set for unique membership, and a dictionary for lookup by key. These
collections can be nested to model real data, such as a list of dictionaries
representing rows:

```python
records = [
    {"name": "Asha", "score": 91},
    {"name": "Bo", "score": 84},
]
top_names = [record["name"] for record in records if record["score"] >= 90]
print(top_names)
```

## Mutability and copying

Lists, sets, and dictionaries are mutable; tuples are immutable as containers.
Assignment creates an alias, so use `.copy()` for a shallow copy when changing
the outer collection. Nested collections still require deliberate copying.

## Common mistakes

- Using a set when output order is important can make examples confusing.
- Using a list for repeated key lookups is less expressive than a dictionary.
- A dictionary key must be hashable; a list is valid as a value but not a key.
- `list(set(values))` removes duplicates but does not guarantee original order.

## Practice and summary

Model a small library with a list of dictionaries, a set of unique categories,
and a tuple for each book's `(title, year)`. Explain why each collection fits
its role. Python collections differ mainly in ordering, mutability, uniqueness,
and lookup style.
