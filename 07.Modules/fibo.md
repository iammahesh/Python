# Fibonacci Module

This module contains two reusable Fibonacci functions.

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

Use `fib()` for display and `fib2()` when the result needs to be reused:

```python
import fibo

fibo.fib(20)
values = fibo.fib2(20)
```
