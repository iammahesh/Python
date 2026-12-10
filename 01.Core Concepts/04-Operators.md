# Operators in Python

Operators perform calculations, comparisons, assignments, and logical tests.

## Operator categories

| Category | Operators | Purpose |
| --- | --- | --- |
| Arithmetic | `+`, `-`, `*`, `/`, `//`, `%`, `**` | Mathematical operations |
| Comparison | `==`, `!=`, `>`, `<`, `>=`, `<=` | Compare values |
| Logical | `and`, `or`, `not` | Combine conditions |
| Assignment | `=`, `+=`, `-=`, `*=`, `/=` | Assign or update values |
| Bitwise | `&`, `\|`, `^`, `~`, `<<`, `>>` | Operate on binary bits |
| Membership | `in`, `not in` | Test collection membership |
| Identity | `is`, `is not` | Test object identity |

## Arithmetic operators

```python
a = 10
b = 3

print(a + b)   # 13: addition
print(a - b)   # 7: subtraction
print(a * b)   # 30: multiplication
print(a / b)   # 3.333...: true division
print(a // b)  # 3: floor division
print(a % b)   # 1: remainder
print(a ** b)  # 1000: exponentiation
```

## Comparison operators

Comparison expressions return `True` or `False`:

```python
x = 5
y = 10

print(x == y)  # False
print(x != y)  # True
print(x > y)   # False
print(x < y)   # True
print(x >= y)  # False
print(x <= y)  # True
```

## Logical operators

```python
p = True
q = False

print(p and q)  # False: both must be true
print(p or q)   # True: at least one must be true
print(not p)    # False: reverses the value
```

## Assignment operators

```python
score = 5
score += 2  # 7
score -= 3  # 4
score *= 2  # 8
score /= 4  # 2.0
print(score)
```

## Bitwise operators

Bitwise operators work on the binary representation of integers:

```python
m = 5  # 0101
n = 3  # 0011

print(m & n)  # 1: bitwise AND
print(m | n)  # 7: bitwise OR
print(m ^ n)  # 6: bitwise XOR
print(~m)     # -6: bitwise NOT
```

## Membership operators

```python
fruits = ["apple", "banana", "cherry"]

print("banana" in fruits)   # True
print("grape" not in fruits)  # True
```

## Identity operators

`is` checks whether two names refer to the same object. It is different from
`==`, which checks whether two values are equal.

```python
first = [1, 2, 3]
second = first
third = [1, 2, 3]

print(first is second)  # True: same object
print(first is third)   # False: different objects
print(first == third)   # True: equal values
```

The complete bitwise group includes AND (`&`), OR (`|`), NOT (`~`), XOR (`^`),
left shift (`<<`), and right shift (`>>`).
