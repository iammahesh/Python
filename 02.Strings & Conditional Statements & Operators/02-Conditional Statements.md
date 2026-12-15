# Conditional Statements in Python

## Definition

Conditional statements choose which code to run based on whether expressions are true or false. This lesson covers `if`, `elif`, and `else`, comparisons, logical conditions, indentation, and truth values.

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

## Definition and syntax

A conditional chooses which indented block runs based on a truth value:

```python
if condition:
    statement
elif another_condition:
    statement
else:
    statement
```

Python tests branches from top to bottom and executes only the first matching
branch. `elif` and `else` are optional. Conditions can use comparisons,
membership, Boolean operators, and truthy values.

## Practical example: validation order

```python
score = 82

if not 0 <= score <= 100:
    result = "invalid score"
elif score >= 90:
    result = "A"
elif score >= 80:
    result = "B"
else:
    result = "Keep practicing"

print(result)
```

A conditional expression is useful for a small choice:
`label = "adult" if age >= 18 else "minor"`.

## Common mistakes

- The colon and indentation are required after `if`, `elif`, and `else`.
- Conditions are not assignments: write `if score == 100:`.
- Put specific tests before broad tests, or an earlier branch may hide a later
  one.
- `if value:` tests truthiness, not necessarily whether `value == True`.

## Practice and summary

Write a shipping rule with separate branches for invalid, free, and paid
orders. Conditionals direct program flow; order branches from the specific case
to the general fallback.
