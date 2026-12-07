""" 
    String 
        - A String is a sequence of characters enclosed in single quotes (' ') or double quotes (" ").
"""
# String Declaration
string1 = 'Hello, World!'  # Single quotes
string2 = "Hello, World!"  # Double quotes

# String Concatenation or Operations
string3 = string1 + " " + string2 # Concatenating two strings using the + operator
string4 = f"{string1} {string2}"  # Using f-string for concatenation
string5 = "{} {}".format(string1, string2)  # Using format method for concatenation
string6 = string1 * 3  # Repeating the string
string7 = string1[0:5]  # Slicing the string


# String Methods
string8 = string1.lower()  # Converting to lowercase
string9 = string1.upper()  # Converting to uppercase
string10 = string1.replace("World", "Python")  # Replacing a substring
string11 = string1.split(",")  # Splitting the string into a list
string12 = string1.strip()  # Removing leading and trailing whitespace
string13 = string1.startswith("Hello")  # Checking if the string starts with a substring
string14 = string1.endswith("!")  # Checking if the string ends with a substring
string15 = string1.find("World")  # Finding the index of a substring
string16 = string1.count("o")  # Counting occurrences of a substring
string17 = string1.isalpha()  # Checking if the string contains only alphabetic characters
string18 = string1.isdigit()  # Checking if the string contains only digits
string19 = string1.isalnum()  # Checking if the string contains only alphanumeric characters
string20 = string1.isspace()  # Checking if the string contains only whitespace characters
string21 = string1.title()  # Converting to title case
string22 = string1.capitalize()  # Capitalizing the first character
string23 = string1.swapcase()  # Swapping case of all characters
string24 = string1.center(20)  # Centering the string with padding
string25 = string1.ljust(20)  # Left-justifying the string with padding
string26 = string1.rjust(20)  # Right-justifying the string with padding
string27 = string1.zfill(20)  # Padding the string with zeros on the left
string28 = string1.encode()  # Encoding the string to bytes
string29 = string1.decode()  # Decoding bytes back to string
string30 = string1.format_map({"greeting": "Hello", "name": "World"})  # Using format_map for string formatting
string31 = string1.partition(",")  # Partitioning the string into a tuple
string32 = string1.rpartition(",")  # Partitioning the string from the right into a tuple
string33 = string1.splitlines()  # Splitting the string into a list of lines
string34 = string1.expandtabs()  # Expanding tabs in the string
string35 = string1.isprintable()  # Checking if the string is printable
string36 = string1.removeprefix("Hello")  # Removing a prefix from the string
string37 = string1.removesuffix("!")  # Removing a suffix from the string
string38 = string1.translate(str.maketrans("Helo", "Jxyz"))  # Translating characters in the string
string39 = string1.casefold()  # Casefolding the string for case-insensitive comparisons
string40 = string1.encode("utf-8")  # Encoding the string to UTF-8 bytes
string41 = string1.decode("utf-8")  # Decoding UTF-8 bytes back to string
string42 = string1.isidentifier()  # Checking if the string is a valid identifier
string43 = string1.islower()  # Checking if the string is in lowercase
string44 = string1.isupper()  # Checking if the string is in uppercase
string45 = string1.isnumeric()  # Checking if the string contains only numeric characters
string46 = string1.isdecimal()  # Checking if the string contains only decimal characters
string47 = string1.isascii()  # Checking if the string contains only ASCII characters
string48 = string1.rfind("o")  # Finding the last occurrence of a substring
string49 = string1.rindex("o")  # Finding the last index of a substring
string50 = string1.lstrip("H")  # Removing leading characters from the string
string51 = string1.rstrip("!")  # Removing trailing characters from the string
string52 = string1.strip("H!")  # Removing leading and trailing characters from the string
string53 = string1.replace("Hello", "Hi")  # Replacing a substring in the string
string54 = string1.split(",")  # Splitting the string into a list of substrings
string55 = string1.join(["Hello", "World"])  # Joining a list of strings into a single string
string56 = string1.format(greeting="Hello", name="World")  # Using named placeholders for string formatting
string57 = string1.format_map({"greeting": "Hello", "name": "World"})  # Using a mapping for string formatting


# Most of the string methods return a new string and do not modify the original string. Strings are immutable in Python, meaning that once a string is created, it cannot be changed. Any operation that modifies a string will create a new string instead of modifying the original one.


data = "Python also supports negative indexes."
language = "Python"
filename = "Python report.pdf"

# String Indexing
print(language[0]) # P
print(language[1]) # y
print(language[2]) # t
print(language[-1]) # n
print(language[-1]) # n
print(language[-2]) # 0
print(language[-3]) # h

print(filename[-4:]) # .pdf
print(filename[-6:]) # rt.pdf

# String Length
print(len(language))

# Slicing
# string[start:end]
    # start is included, end is excluded.
print(language[0:3]) # Pyt
print(language[2:]) # thon
print(language[:4]) # Pyth
print(language[:]) # Python

# Slicing with Step
# string[start:end:step]
print(language[0:6:1]) # Python
print(language[0:6:2]) # Pto
print(language[0:6:3]) # Ph


# Reverse a String
print(language[::-1]) # nohtyP


# String Fromatting
name = "John"
age = 30
# Using f-string
print(f"My name is {name} and I am {age} years old.")
print("My name is {} and I am {} years old.".format(name, age))
print("My name is %s and I am %d years old." % (name, age))
print("My name is {0} and I am {1} years old.".format(name, age))
print("My name is {name} and I am {age} years old.".format(name=name, age=age))
print("My name is {name} and I am {age} years old.".format_map({"name": name, "age": age}))


# String Membership
print("P" in language)  # True
print("z" not in language)  # True


# String listing all the attributes and methods of the string object
print(dir(language))

