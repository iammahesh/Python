# The `range()` Function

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
total = 1
for number in range(1, 11):
    total += number
print(total)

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
