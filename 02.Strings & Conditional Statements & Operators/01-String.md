# Strings in Python

## Definition

A string is an immutable sequence of characters used to represent text. This lesson covers creating strings, combining and repeating them, indexing and slicing, common string methods, formatting, and escaping characters.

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

## Definition and string syntax

A **string** (`str`) is an immutable sequence of Unicode characters. Create one
with matching quotes, triple quotes for multi-line text, or a raw string when
backslashes should remain literal:

```python
message = "Line one\nLine two"
quote = '''A multi-line
string'''
path = r"C:\\temp\\notes.txt"
```

Use an f-string when inserting expressions into text:

```python
item = "notebook"
price = 4.5
print(f"{item}: ${price:.2f}")
```

Normalize text before comparing it, split structured text into pieces, and join
pieces with the separator you want. `find()` returns `-1` when absent; `index()`
raises an error instead. Both `replace()` and other string methods return new
strings.

## Common mistakes

- Indexing beyond the string length raises `IndexError`; slicing safely clips
  many out-of-range bounds.
- Strings cannot be changed with `text[0] = "X"`; build a new string instead.
- `split()` returns a list, while `join()` is called on the separator string.
- Use `==` for text equality; `is` checks object identity.
- Escapes such as `\n` and `\t` are interpreted unless a raw string is used.

## Practice and summary

Ask for a sentence, strip it, count its words with `split()`, and print a
title-cased version. Strings support sequence operations and many methods, but
every transformation returns a new immutable string.
