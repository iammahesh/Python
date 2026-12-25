# String
"""
A string is a sequence of characters enclosed within single quotes, double quotes, or triple quotes.
Strings are represented by the str data type.

1. Strings are ordered collections.
2. Strings are immutable.
3. Strings support indexing.
4. Strings support slicing.
5. Strings allow duplicate characters.
6. Strings support Unicode characters.
7. Strings can be iterated using loops.
8. Strings support concatenation and repetition.
"""

# Single quotes
name = "Mahesh"

# Double quotes
city = "Hyderabad"

# Triple quotes
message = """
Python is a powerful programming language.
It is easy to learn and use.
"""

# Empty string
d = ""

value = "  welcome to python  "

print(value)
print(value.strip())  # Remove surrounding whitespace
print(value.upper())
print(value.lower())
print(value.strip().capitalize())
print(value.strip().title())
print(value.strip().replace("python", "java"))
print(value.strip().find("t"))

# string[start:stop:step]
language = "PythonProgramming"
print(language[0:6])  # Python
print(language[:6])  # Python
print(language[6:])  # Programming
# Copy the complete string
print(language[:])
# Using step
print(language[::2])  # PtoPormig
print(language[::-1])  # gnimmargorPnohtyP

# String length – len()
print(len(language))  # 17
# Center text
print("Python".center(12, "-"))  # ---Python---

# Pad with zeros
print("42".zfill(5))  # 00042

# Remove a prefix
print("Python Programming".removeprefix("Python "))  # Programming

# Remove a suffix
print("report.pdf".removesuffix(".pdf"))  # report

# Split lines
text = "Python\nJavaScript\nTypeScript"
print(text.splitlines())  # ['Python', 'JavaScript', 'TypeScript']


print("*" * 20)
print("PYTHON PROGRAMMING")
print("*" * 20)

# String Membership Operators
message = "Python Programming"

print("Python" in message)
print("Java" in message)

print("Java" not in message)
print("Python" not in message)


text = "Python Programming"

# First five characters
print(text[:5])

# Last eleven characters
print(text[-11:])

# Reverse entire string
print(text[::-1])

# Every second character
print(text[::2])

# Remove first and last characters
print(text[1:-1])
