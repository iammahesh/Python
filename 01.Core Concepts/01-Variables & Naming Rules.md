# Variables and Naming Rules

A **variable** is a name that refers to a value stored by a program. Variables
make it possible to reuse and change data while a program is running.

## Creating variables

Python creates a variable when a value is assigned to a name using `=`:

```python
name = "John"
age = 30
is_student = True
```

Python determines the type of the value automatically. This is called **dynamic
typing**.

```python
value = 10
print(value)       # 10

value = "Python"
print(value)       # Python
```

The same variable can refer to a value of a different type later, although
using clear and consistent types usually makes code easier to understand.

## Common data values

```python
name = "Alice"       # string (str)
age = 25              # integer (int)
price = 19.99         # floating-point number (float)
is_active = True      # Boolean (bool)
items = ["book", 2]  # list
```

The `type()` function shows the type of a value:

```python
print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(is_active))  # <class 'bool'>
```

## Assigning multiple variables

Python allows multiple assignments in one statement:

```python
first_name, last_name = "John", "Doe"
print(first_name, last_name)
```

The same value can also be assigned to multiple variables:

```python
x = y = z = 0
```

## Valid variable names

A variable name may contain letters, numbers, and underscores, but it cannot
start with a number.

```python
name = "John"
age = 30
is_student = True
user2 = "A-102"
```

Python is case-sensitive, so these are different variables:

```python
name = "Alice"
Name = "Bob"
```

## Invalid variable names

The following names are invalid:

```python
# 2name = "Jane"   # Cannot start with a number
# my-name = "Bob"  # Hyphens are treated as minus operators
# my name = "Alice"  # Spaces are not allowed
```

Variable names also cannot be Python keywords:

```python
# class = "Python"  # Invalid: class is a Python keyword
# if = True          # Invalid: if is a Python keyword
```

To view Python's keywords:

```python
import keyword

print(keyword.kwlist)
```

## Naming conventions

Follow these conventions to make code readable and consistent:

1. Use lowercase letters for ordinary variable names.
2. Separate words with underscores, using `snake_case`.
3. Choose descriptive names.
4. Avoid unnecessary abbreviations.
5. Do not use names that hide the meaning of the value.

```python
first_name = "John"
last_name = "Doe"
user_age = 30
total_price = 49.99
```

Prefer:

```python
number_of_students = 30
```

Instead of:

```python
n = 30
```

Short names such as `i` and `x` are reasonable for small, local examples or
loop counters, but descriptive names are usually better in larger programs.

## Constants

Python does not enforce constants. By convention, a value intended not to
change is written using uppercase letters and underscores:

```python
MAX_USERS = 100
PI = 3.14159
DEFAULT_TIMEOUT = 30
```

The uppercase name communicates the programmer's intention to treat the value
as constant.

## Reassigning variables

Variables can be updated by assigning a new value:

```python
score = 10
score = 15
print(score)  # 15
```

An augmented assignment updates a variable using its existing value:

```python
score = 10
score += 5
print(score)  # 15
```

## Important rule

Use names that explain what the value represents. Clear names make programs
easier to read, debug, and maintain.
