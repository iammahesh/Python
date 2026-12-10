# Python Basics Practice Application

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
