# The `input()` Function

The `input()` function reads text entered by the user. It displays an optional
prompt and returns the user's response as a string.

## Basic example

```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```

If the user enters `Alice`, the output is:

```text
Hello, Alice!
```

## Reading numbers

Because `input()` returns a string, convert numeric input before performing
calculations:

```python
first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

print(first_number + second_number)
```

For decimal numbers, use `float()`:

```python
price = float(input("Enter the price: "))
print(price)
```

## Important points

- `input()` pauses the program until the user enters a response.
- The returned value is always a string unless it is explicitly converted.
- Invalid numeric input can raise a `ValueError`.
