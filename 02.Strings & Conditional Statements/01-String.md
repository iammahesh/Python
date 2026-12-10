# Strings in Python

A string is a sequence of characters enclosed in single quotes or double
quotes.

```python
string1 = 'Hello, World!'
string2 = "Hello, World!"
```

Both quote styles create strings. Choose one style and use it consistently.

## Combining and repeating strings

```python
first = "Hello"
second = "Python"

print(first + " " + second)  # Hello Python
print(first * 3)              # HelloHelloHello
```

Modern Python code commonly uses f-strings for formatting:

```python
name = "John"
age = 30
print(f"My name is {name} and I am {age} years old.")
```

The `.format()` method is another option:

```python
print("My name is {} and I am {} years old.".format(name, age))
```

## Indexing

String indexes start at `0`. Negative indexes count from the end.

```python
language = "Python"

print(language[0])   # P
print(language[1])   # y
print(language[-1])  # n
print(language[-2])  # o
```

## Length and slicing

The slice format is `string[start:end:step]`. The start is included and the end
is excluded.

```python
print(len(language))    # 6
print(language[0:3])    # Pyt
print(language[2:])     # thon
print(language[:4])     # Pyth
print(language[::2])    # Pto
print(language[::-1])   # nohtyP
```

## Common string methods

String methods return a new value because strings are immutable.

```python
text = "Hello, World!"

print(text.lower())              # hello, world!
print(text.upper())              # HELLO, WORLD!
print(text.title())              # Hello, World!
print(text.replace("World", "Python"))
print(text.split(","))           # ['Hello', ' World!']
print(text.strip())              # removes outer whitespace
print(text.startswith("Hello"))  # True
print(text.endswith("!"))        # True
print(text.find("World"))        # starting index
print(text.count("o"))           # number of occurrences
```

Other useful checks include `isalpha()`, `isdigit()`, `isalnum()`, `islower()`,
`isupper()`, `isspace()`, `isnumeric()`, and `isidentifier()`.

## Membership

Use `in` or `not in` to test whether text contains a substring:

```python
language = "Python"

print("P" in language)       # True
print("z" not in language)   # True
```

## Notes

- Strings are immutable; string operations do not change the original string.
- Use `encode()` to convert text to bytes.
- Use `bytes.decode()` to convert bytes back to text.

```python
text = "Python"
encoded = text.encode("utf-8")
decoded = encoded.decode("utf-8")

print(decoded)  # Python
```

## Additional string methods

The source lesson also demonstrates these methods and checks:

| Purpose | Methods |
| --- | --- |
| Case conversion | `casefold()`, `capitalize()`, `swapcase()` |
| Padding | `center()`, `ljust()`, `rjust()`, `zfill()` |
| Searching | `find()`, `rfind()`, `rindex()`, `count()` |
| Splitting and joining | `split()`, `splitlines()`, `partition()`, `rpartition()`, `join()` |
| Character checks | `isalpha()`, `isdigit()`, `isalnum()`, `isspace()`, `isprintable()` |
| Numeric checks | `isnumeric()`, `isdecimal()`, `isascii()` |
| Identifier and case checks | `isidentifier()`, `islower()`, `isupper()` |
| Whitespace and text changes | `strip()`, `lstrip()`, `rstrip()`, `replace()` |
| Prefix and suffix changes | `removeprefix()`, `removesuffix()` |
| Formatting | `format()`, `format_map()` |

These methods return new strings; they do not modify the original string.
