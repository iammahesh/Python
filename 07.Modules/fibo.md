# Fibonacci Module

## Definition

This lesson describes a module named fibo. A module is simply a .py file whose
definitions can be imported by another Python file. The module exposes two
functions: fib() prints a sequence for a human reader, while fib2() returns a
list that another part of a program can process.

```python
def fib(n):
    """Print Fibonacci values smaller than n."""
    a, b = 0, 1
    while a < n:
        print(a, end=" ")
        a, b = b, a + b
    print()

def fib2(n):
    """Return Fibonacci values smaller than n as a list."""
    result = []
    a, b = 0, 1
    while a < n:
        result.append(a)
        a, b = b, a + b
    return result
```

The sequence starts with 0, 1 and stops before the first value that is equal to
or greater than n. For example, fib2(20) returns
[0, 1, 1, 2, 3, 5, 8, 13]. With a non-positive limit, both functions produce
no Fibonacci values.



## Importing and choosing a function

Use fib() for display and fib2() when the result needs to be reused:

```python
import fibo

fibo.fib(20)
values = fibo.fib2(20)
print(sum(values))
```

The fibo. prefix makes the source of each function clear. The returned list can
be sorted, filtered, serialized, or passed to another function; a printing
function cannot be reused as data because it returns None.

## Common mistakes

- Calling fib(20) without importing the name or using the fibo. prefix.
- Expecting fib() to return a list; use fib2() for that purpose.
- Assuming the limit is included. The condition a < n excludes n itself.
- Placing fibo.py somewhere outside Python's import path.
- Adding test calls at module level, causing them to run on every import.

## Practice and summary

Add a fib_set(limit) function that returns a set, then compare its behavior with
fib2() when the sequence contains repeated 1 values. Keep reusable functions
free of unnecessary printing and document whether a function returns data or
performs an output side effect.
