# Type Conversion in Python

## Definition

Type conversion changes a value from one type to another. This lesson covers explicit conversion with `int()`, `float()`, `str()`, and `bool()`, implicit numeric conversion, and errors caused by invalid input.

Type conversion changes a value from one data type to another. Python provides
common built-in conversion functions such as `int()`, `float()`, `str()`, and
`bool()`.



## Common conversion functions

| Function | Converts a value to |
| --- | --- |
| `int()` | An integer |
| `float()` | A floating-point number |
| `str()` | A string |
| `bool()` | A Boolean value |

## Converting between strings and numbers

```python
text_number = "10"
number = int(text_number)

print(number)       # 10
print(type(number)) # <class 'int'>
```

The string and integer are different values, even though they display similarly:

```python
x = "10"
y = int(x)

print(x == y)  # False: str and int are different types

if x == str(y):
    print("x and y are equal after converting y to a string.")
```

Other examples:

```python
decimal = float("3.14")
message = str(100)
is_available = bool(1)

print(decimal)       # 3.14
print(message)       # 100
print(is_available)  # True
```

## Converting user input

`input()` always returns a string. Convert the result when a number is needed:

```python
age = int(input("Enter your age: "))
print(age + 1)
```

## Conversion errors

Not every value can be converted successfully:

```python
# int("hello")  # ValueError
```

Validate or handle user input before converting it in a production program.

## Definition and conversion syntax

**Type conversion** (or casting) creates a value of another type when the
source value is compatible. The general form is `target_type(value)`. Conversion
does not usually change the original object:

```python
text = "7"
number = int(text)
print(text, type(text))      # 7 <class 'str'>
print(number, type(number))  # 7 <class 'int'>
```

Collections can also be converted: `list("cat")` gives `['c', 'a', 't']`,
`tuple([1, 2])` gives `(1, 2)`, and `set([1, 1, 2])` removes duplicates.

## Truth-value conversion

`bool()` returns `False` for values such as `0`, `0.0`, `""`, `[]`, `{}`,
`set()`, and `None`; most other values are truthy. This is useful in conditions,
but an empty collection may need to be distinguished from missing data.

## Common mistakes

- `int("3.5")` fails; convert through `float` if truncation is intended:
  `int(float("3.5"))`.
- `int(3.9)` truncates toward zero; it does not round to the nearest integer.
- `bool("False")` is `True` because the string is non-empty.
- Conversion can raise `ValueError` or `TypeError`; validate input or handle
  those exceptions at an input boundary.

## Practice and summary

Read a quantity and price as strings, convert them to `int` and `float`, and
calculate a total. Type conversion creates a compatible new representation;
always check what input values are actually allowed.
