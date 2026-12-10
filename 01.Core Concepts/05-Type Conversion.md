# Type Conversion in Python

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
