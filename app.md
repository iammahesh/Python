# Python Basics Practice Application

## Definitions

Variables are names for values, and data types describe those values. This practice application brings together assignment, conversion, formatted output, arithmetic operators, and conditional decisions in beginner Python examples.

This file combines variables, data types, type conversion, conditions,
formatted output, and arithmetic operators.



## Variables and reassignment

```python
name = "Mahesh Ch"
age = 25
is_student = True
float_number = 3.14

MAX_USERS = 100
MAX_USERS = 200  # reassignment changes the value

full_name, age, city = "Mahesh Chejarla", 36, "Hyderabad"
```

Python variables can be reassigned, and multiple values can be unpacked in one
statement.

## Output and types

```python
print("Hello, World!")
print(type(name))
print(type(age))
print(type(is_student))
print(type(float_number))
print(f"Name: {name}, Age: {age}")
```

## Type conversion and conditions

```python
x = "10"
y = int(x)
print(x == y)  # False: string and integer

if x == str(y):
    print("x and y are equal after conversion.")

if age == 25:
    print("Age is 25.")
```

## Arithmetic operators

```python
a, b = 2, 3
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

```

## Definitions, syntax, and method notes

A **variable** is a name bound to an object; reassignment binds that name to a
different object. `MAX_USERS` is an uppercase naming convention for a value
intended to be constant, not a language-enforced constant. Multiple assignment
uses iterable unpacking, so the number of targets must match the number of
values unless a starred target is used.

`print()` writes text and returns `None`; `type(value)` reports the runtime
type. `input(prompt)` always returns a `str`. Convert at the boundary with
`int()`, `float()`, or `str()` and remember that `bool("False")` is `True`
because any non-empty string is truthy. Use `==` for value comparison and
`is` mainly for identity checks such as `value is None`.

The arithmetic operators have different results: `/` produces true division,
`//` produces floor division, `%` produces a remainder, and `**` raises to a
power. Parentheses make precedence explicit, especially when combining
arithmetic and comparisons.

## Common mistakes

- Comparing `"10"` with `10` without converting one side compares different
  types and is false.
- Using `=` inside a condition is invalid; use `==` for comparison.
- Assuming `//` simply truncates toward zero is wrong for negative operands;
  it floors, so `-3 // 2 == -2`.
- Reassigning `MAX_USERS` is allowed, despite the uppercase convention.
- Dividing by zero raises `ZeroDivisionError`; validate a divisor first.

## Practice and summary

Write a small bill calculator that reads a price and quantity, converts both,
prints the subtotal and a formatted total, and rejects invalid or negative
input. Then add a condition that labels the total as small or large. This file
covers the foundation: names hold values, types describe those values,
conversion changes representation, conditions choose a path, and operators
compute or compare results.
