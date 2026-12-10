# The `input()` Function

## Definition

`input()` displays an optional prompt, waits for the user to enter text, and returns that response as a string. This lesson covers reading input, converting it to other types, and handling invalid values.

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

## Definition and syntax

`input(prompt)` displays an optional prompt, waits for a line, removes the
trailing newline, and returns the remaining text. The return type is always
`str`, so conversion belongs immediately after input when another type is
needed:

```python
year = int(input("Birth year: ").strip())
```

`strip()` removes accidental surrounding whitespace. For repeated input, put
the conversion in a `try` block and explain the expected format when it fails.

## Safer numeric input pattern

```python
try:
    quantity = int(input("Quantity: "))
except ValueError:
    print("Please enter a whole number.")
else:
    print(f"You ordered {quantity} item(s).")
```

## Common mistakes

- `input()` does not automatically return an integer or float.
- Do not compare numeric input to `10` before converting; compare it to `"10"`
  only when text comparison is intended.
- Prompts should state the expected unit or format, such as `"Price in USD"`.
- Input is untrusted text; validate ranges as well as types.

## Practice and summary

Ask for a user's name and age, trim the name, convert the age, and print whether
the user is an adult. `input()` handles text collection; conversion and
validation make that text useful and safe to process.
