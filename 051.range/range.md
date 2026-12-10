# The `range()` Function

## Definition

`range()` represents a sequence of integers, commonly used to repeat work in a `for` loop. This lesson covers its inclusive start, excluded stop, optional step, counting in either direction, and using the sequence for calculations and lists.

`range()` generates a sequence of integers. It is commonly used with `for`
loops and follows this syntax:

```python
range(start, stop, step)
```

- `start` is included and defaults to `0`.
- `stop` is excluded.
- `step` defaults to `1`.



## Examples

```python
for number in range(5):
    print(number)  # 0 through 4

for number in range(1, 6):
    print(number)  # 1 through 5

for number in range(2, 11, 2):
    print(number)  # even numbers from 2 through 10

for number in range(6, 1, -2):
    print(number)  # 6, 4, 2
```

## Calculations and lists

```python
total = 0
for number in range(1, 11):
    total += number
print(total)  # 55

numbers = list(range(1, 44, 5))
print(numbers)
```

## Indexing and patterns

```python
fruits = ["Apple", "Banana", "Mango"]
for index in range(len(fruits)):
    print(index, fruits[index])

for number in range(1, 6):
    print("*" * number)
```

Nested ranges can create number or character patterns:

```python
for row in range(1, 6):
    for number in range(1, row + 1):
        print(number, end="")
    print()
```

## Definition and syntax

`range` is a lazy, immutable sequence-like object representing evenly spaced
integers. Its forms are `range(stop)`, `range(start, stop)`, and
`range(start, stop, step)`. The start is included, the stop is excluded, and
the step cannot be zero.

```python
sequence = range(2, 10, 3)
print(list(sequence))  # [2, 5, 8]
print(len(sequence))
print(5 in sequence)
```

`range` uses little memory because it calculates values as needed. Convert it
to `list` when a concrete collection is required.

## Common mistakes

- The stop value is exclusive, so `range(1, 6)` includes `5`, not `6`.
- A negative step requires a start greater than the stop; `range(1, 6, -1)` is
  empty.
- `step=0` raises `ValueError`.
- Use `enumerate(items)` for values and indexes; `range(len(items))` is mainly
  useful when an index must be manipulated explicitly.

## Practice and summary

Generate the odd numbers from 1 through 15, calculate their sum, and print them
in reverse. `range` describes integer progressions compactly and works well in
loops, indexing patterns, and arithmetic exercises.
