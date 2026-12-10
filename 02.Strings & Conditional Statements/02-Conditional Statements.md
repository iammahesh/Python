# Conditional Statements in Python

Conditional statements execute different code depending on whether a condition
is true or false. Python uses indentation to define each code block.

## `if` statement

```python
x = 10

if x > 5:
    print("x is greater than 5")
```

The indented statement runs only when `x > 5` is `True`.

## `if` and `else`

Use `else` for the alternative path:

```python
y = 3

if y > 5:
    print("y is greater than 5")
else:
    print("y is not greater than 5")
```

## `if`, `elif`, and `else`

Use `elif` to test additional conditions:

```python
z = 7

if z < 5:
    print("z is less than 5")
elif z == 5:
    print("z is equal to 5")
else:
    print("z is greater than 5")
```

Only the first matching branch runs.

## Nested conditions

An `if` statement can appear inside another `if` statement:

```python
a = 15

if a > 10:
    if a < 20:
        print("a is between 10 and 20")
    else:
        print("a is greater than or equal to 20")
```

## Combining conditions

Use logical operators to combine conditions:

```python
age = 20

if age >= 18 and age <= 65:
    print("Working-age adult")
```
