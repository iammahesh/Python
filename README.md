# Python: Step-by-Step Guide

## Definitions at a glance

- **Core concepts:** variables are names for values; data types describe values, and operators act on them.
- **Strings and decisions:** strings represent text, while conditions choose which code runs.
- **Collections:** lists, tuples, dictionaries, and sets store groups of values with different rules for order, change, uniqueness, and lookup.
- **Loops and `range()`:** loops repeat work over items or while a condition holds; `range()` supplies integer sequences for counting.
- **Functions and modules:** functions package reusable behavior; modules and packages organize code for reuse and import.
- **Files:** file handling reads and writes data that should persist outside a running program.
- **Object-oriented programming:** classes describe objects with attributes and methods; OOP topics include encapsulation, inheritance, polymorphism, and abstraction.
- **Data structures and CRUD:** data structures organize values for useful operations; CRUD names the create, read, update, and delete actions used to manage student records.



## Learning path

1. Core syntax, values, and operators
2. Strings and decisions
3. Collections: lists, tuples, dictionaries, and sets
4. Loops and `range()`
5. Functions and modules
6. Files
7. Object-oriented programming
8. Data structures and the student CRUD program

## 1. Core concepts — `01.Core Concepts/`

### 1.1 Variables and names

A variable is a name that refers to a value. Use `=` to assign a value. Python names are case-sensitive, cannot start with a digit, and cannot contain spaces or hyphens. By convention, variables use `snake_case`; constants use uppercase names.

```python
first_name = "Mahesh"
age = 36
is_student = False
MAX_RETRIES = 3

print(first_name, age, is_student)
```

You can assign several values at once if the number of names and values matches:

```python
name, city = "Mahesh", "Hyderabad"
```

### 1.2 Values and data types

Every value has a type. Common built-in types include `str` (text), `int` (whole numbers), `float` (decimal numbers), and `bool` (`True` or `False`). `None` means no value is present. Collections are covered in later sections.

```python
name = "Python"       # str
count = 3             # int
price = 19.99         # float
is_ready = True       # bool
result = None         # NoneType

print(type(price))    # <class 'float'>
```

Python also has complex numbers, written with `j`, for example `2 + 3j`. Use `type(value)` to inspect a value's type.

### 1.3 Keywords

Keywords are reserved by Python syntax, so they cannot be used as variable names. Examples include `if`, `for`, `while`, `def`, `class`, `return`, `True`, and `None`.

```python
import keyword

print("class" in keyword.kwlist)  # True
```

### 1.4 Operators

Operators combine values or compare them. Arithmetic operators include `+`, `-`, `*`, `/`, `//` (floor division), `%` (remainder), and `**` (power).

```python
a, b = 10, 3
print(a / b)   # 3.333...
print(a // b)  # 3
print(a % b)   # 1
print(a ** b)  # 1000
```

Comparison operators (`==`, `!=`, `<`, `<=`, `>`, `>=`) produce booleans. Logical operators combine conditions. Assignment operators such as `+=` update a variable.

```python
score = 82
print(score >= 60 and score <= 100)  # True
score += 5
```

Membership checks whether an item is present with `in` or `not in`. Identity checks whether two names refer to the same object with `is` or `is not`; use `==` to compare values.

```python
languages = ["Python", "Go"]
print("Python" in languages)  # True

left = [1, 2]
right = left
print(left is right)  # True: both names refer to the same list
```

Bitwise operators (`&`, `|`, `^`, `~`, `<<`, `>>`) operate on integer bits. They are useful in specific low-level tasks; ordinary application logic usually uses logical operators such as `and` and `or`.

### 1.5 Type conversion

Convert compatible values with constructors such as `int()`, `float()`, `str()`, and `bool()`. Conversion can fail if the input cannot be represented as the requested type.

```python
text = "42"
number = int(text)
print(number + 8)            # 50
print(text == str(number))   # True
```

`input()` always returns text, so convert numeric input before doing arithmetic:

```python
age_text = input("How old are you? ")
age = int(age_text)
print(f"Next year you will be {age + 1}.")
```

### 1.6 Output and input

Use `print()` to display information and `input()` to pause for user-entered text. An f-string inserts expressions inside `{}`.

```python
name = input("Your name: ")
print(f"Hello, {name}!")
```

## 2. Strings and conditions — `02.Strings & Conditional Statements/`

### 2.1 Strings

A string is an immutable sequence of characters. It can use single or double quotes. Indexing starts at zero; negative indexes count from the end. A slice includes its start position and stops before its end position.

```python
word = "Python"
print(word[0])     # P
print(word[-1])    # n
print(word[1:4])   # yth
print(word[::-1])  # nohtyP
```

Join strings with `+`, repeat with `*`, and format values with f-strings. Common methods include `lower()`, `upper()`, `strip()`, `replace()`, `split()`, and `startswith()`.

```python
message = "  Learn Python  "
clean = message.strip().lower()
print(clean)                         # learn python
print(clean.replace("python", "SQL"))
print("a,b,c".split(","))            # ['a', 'b', 'c']
name, points = "Asha", 90
print(f"{name} scored {points} points")
```

Because strings are immutable, a method creates a new string instead of changing the original one.

### 2.2 Conditional statements

Use `if` to run a block only when a condition is true. Add `elif` for another condition and `else` for the fallback. Indentation marks the blocks.

```python
score = 86

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "Keep practicing"

print(grade)  # B
```

Conditions can be combined with `and`, `or`, and `not`. Prefer clear conditions over deeply nested `if` statements.

## 3. Collections — `03.Lists & Tuples/` and `04.Dictionaries & Sets/`

### 3.1 Lists

A list is an ordered, mutable collection. It allows duplicates and can hold values of different types. Use square brackets, indexes, and slices to create and access it.

```python
fruits = ["apple", "banana", "cherry"]
print(fruits[0])       # apple
print(fruits[-1])      # cherry
print(fruits[1:])      # ['banana', 'cherry']

fruits[1] = "mango"    # lists can be changed
fruits.append("pear")  # add one item at the end
fruits.extend(["kiwi", "plum"])
fruits.remove("apple")
last_fruit = fruits.pop()
```

Other useful methods include `insert(index, value)`, `clear()`, `sort()`, `reverse()`, `count(value)`, and `index(value)`. `len(fruits)` returns the item count. Use `for item in fruits:` to visit each item. `enumerate(fruits)` gives both an index and an item.

```python
for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)
```

### 3.2 Tuples

A tuple is ordered like a list but cannot be changed after creation. Use parentheses or comma-separated values. A one-item tuple needs a trailing comma.

```python
point = (4, 7)
single_item = ("Python",)
x, y = point  # unpacking
print(x, y)
```

Tuples support indexing, slicing, iteration, `len()`, `count()`, and `index()`. Use one when a group of values should stay fixed. A tuple can be a dictionary key when all its elements are hashable.

### 3.3 Dictionaries

A dictionary stores key-value pairs. Keys are unique; values can be changed. Create one with braces and access a value by key. `get()` is useful when a key may be absent.

```python
student = {"name": "Asha", "score": 91}
print(student["name"])
print(student.get("city", "Unknown"))

student["city"] = "Hyderabad"  # add a key
student["score"] = 95          # update a value
student.update({"active": True})
```

Use `in` to check keys, `del` or `pop()` to remove an entry, and `.items()` to loop over key-value pairs.

```python
for key, value in student.items():
    print(f"{key}: {value}")
```

Dictionaries can contain other dictionaries or lists, which is useful for structured records:

```python
students = {
    "101": {"name": "Asha", "scores": [91, 95]},
    "102": {"name": "Ravi", "scores": [82, 88]},
}
print(students["101"]["scores"][0])  # 91
```

### 3.4 Sets

A set is a mutable collection of unique, hashable items. It has no positional indexes. Construct an empty set with `set()`; `{}` creates an empty dictionary.

```python
colors = {"red", "blue", "red"}
print(colors)  # duplicates are stored once
colors.add("green")
colors.discard("purple")  # safe if missing
```

Sets are handy for membership checks and comparing groups. Union combines items, intersection finds shared items, and difference finds items only in the first set.

```python
required = {"name", "email", "phone"}
submitted = {"name", "email"}
print(required & submitted)  # shared: {'name', 'email'}
print(required - submitted)  # missing: {'phone'}
print(required | submitted)  # all unique items
```

Use `remove()` if a missing value should raise an error, or `discard()` if it should do nothing. Use `frozenset()` for an immutable set.

### 3.5 Choosing a collection

| Type | Ordered | Changeable | Typical use |
| --- | --- | --- | --- |
| `list` | Yes | Yes | A sequence of items that may change |
| `tuple` | Yes | No | A fixed group of related values |
| `dict` | Insertion order | Yes | Look up values by key |
| `set` | No positional order | Yes | Unique values and set operations |

The `014.DataStructures/` folder brings these collection types together in one example.

## 4. Loops and `range()` — `05.Loop/` and `051.range/`

### 4.1 `for` loops

Use a `for` loop to process each item in an iterable such as a list, string, tuple, set, dictionary, or `range`.

```python
for fruit in ["apple", "banana", "cherry"]:
    print(fruit)
```

`range(stop)` produces integers from zero up to, but not including, `stop`. It can also take a start and step: `range(start, stop, step)`.

```python
for number in range(1, 6):
    print(number)  # 1 through 5

for even in range(2, 11, 2):
    print(even)    # 2, 4, 6, 8, 10
```

Use `enumerate()` for an index and value together, and `zip()` to walk through matching positions in two sequences.

```python
names = ["Asha", "Ravi"]
scores = [91, 82]
for name, score in zip(names, scores):
    print(name, score)
```

### 4.2 `while` loops

A `while` loop repeats as long as its condition is true. Update the condition inside the loop so it eventually ends.

```python
count = 1
while count <= 3:
    print(count)
    count += 1
```

If the condition never becomes false, the loop runs indefinitely. Use `break` to exit immediately and `continue` to skip the rest of the current iteration. `pass` is a placeholder that does nothing.

```python
for number in range(1, 6):
    if number == 2:
        continue
    if number == 5:
        break
    print(number)  # 1, 3, 4
```

An optional loop `else` block runs only if the loop finishes without `break`, which can help with search loops.

```python
target = 7
for number in [1, 3, 5]:
    if number == target:
        print("Found")
        break
else:
    print("Not found")
```

### 4.3 Nested loops and comprehensions

A nested loop puts one loop inside another, for example to process rows and columns. A comprehension is a compact way to build a collection from an iterable.

```python
squares = [number ** 2 for number in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]
```

## 5. Functions — `06.Functions/`

### 5.1 Define, call, and return

A function packages reusable behavior. Define it with `def`; parameters receive input, and `return` sends a result back to the caller. A function without `return` produces `None`.

```python
def rectangle_area(width, height):
    return width * height

area = rectangle_area(5, 3)
print(area)  # 15
```

Arguments can be passed by position or by name. Default parameters provide a value when an argument is omitted.

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Asha"))
print(greet(name="Ravi", greeting="Welcome"))
```

A function can return multiple values; Python packs them into a tuple, which can be unpacked by the caller.

### 5.2 Flexible arguments: `*args` and `**kwargs`

`*args` collects extra positional arguments into a tuple. `**kwargs` collects extra named arguments into a dictionary.

```python
def order_summary(customer, *items, **options):
    return {"customer": customer, "items": items, "options": options}

print(order_summary("Asha", "book", "pen", delivery="express"))
```

Use `*` and `**` when unpacking an existing sequence or dictionary into function arguments.

### 5.3 Scope

Scope describes where a name can be read. Python looks up names in Local, Enclosing, Global, then Built-in scope (LEGB). Prefer passing values into a function and returning results over changing global state.

```python
tax_rate = 0.10  # global

def total_with_tax(price):
    tax = price * tax_rate  # local name `tax`, reads global `tax_rate`
    return price + tax

print(total_with_tax(100))  # 110.0
```

Nested functions can read names from the enclosing function. `nonlocal` allows a nested function to reassign an enclosing variable; `global` allows reassignment at module level. Use them only when needed because they make state changes less visible.

### 5.4 Lambda, `map()`, `filter()`, and recursion

A lambda is a small anonymous function with one expression. It is useful as a short callback, such as a sorting key. Use `def` when the logic needs several steps or a descriptive function name.

```python
students = [{"name": "Asha", "score": 91}, {"name": "Ravi", "score": 82}]
by_score = sorted(students, key=lambda student: student["score"])
```

`map()` transforms each item; `filter()` keeps items that pass a condition. List comprehensions are often easier to read for simple cases.

```python
numbers = [1, 2, 3, 4]
squares = [number ** 2 for number in numbers]
evens = [number for number in numbers if number % 2 == 0]
```

Recursion is when a function calls itself. It needs a base case that stops the calls.

```python
def factorial(number):
    if number <= 1:       # base case
        return 1
    return number * factorial(number - 1)
```

## 6. Modules and packages — `07.Modules/`

A module is a Python file containing reusable code. A package groups modules in a directory. Import the full module to keep names grouped, or import selected names.

```python
import math
from pathlib import Path

print(math.sqrt(25))
print(Path("notes.txt").suffix)
```

The repository's `fibo.py` defines Fibonacci helpers. `runModule.py` imports it, after which its functions can be called as `fibo.fib2(100)`.

Use the `if __name__ == "__main__":` pattern for code that should run only when a file is executed directly, not when imported:

```python
def main():
    print("Run the program")

if __name__ == "__main__":
    main()
```

Avoid wildcard imports (`from module import *`) in projects because they hide where names came from.

## 7. File handling — `08.File Handling/`

Files let a program keep information after it exits. Use `with` so a file is closed automatically. Common modes are `"r"` (read), `"w"` (write and replace), `"a"` (append), and `"x"` (create only if it does not exist). Writing with `"w"` replaces existing contents.

```python
from pathlib import Path

path = Path("notes.txt")
path.write_text("Learn Python\n", encoding="utf-8")
text = path.read_text(encoding="utf-8")
print(text)
```

For more control, open a file and read it line by line:

```python
with path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
```

Use `try`/`except` for expected errors, such as a file not existing. `pathlib.Path` helps build and inspect paths. The lesson also demonstrates JSON for structured text data and bytes for binary files.

```python
import json

person = {"name": "Asha", "age": 21}
with open("person.json", "w", encoding="utf-8") as file:
    json.dump(person, file, indent=2)
```

## 8. Object-oriented programming — `09.OOPs/`

Object-oriented programming groups data and behavior in objects. A class describes a kind of object; an instance is one object created from that class.

### 8.1 Classes, objects, attributes, and methods

Define methods inside a class. An instance method receives the current instance as its first parameter, conventionally named `self`.

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} says woof"

pet = Dog("Milo")
print(pet.speak())
```

`__init__()` initializes an instance's attributes when it is created. Instance attributes belong to one object; class attributes are shared through the class.

```python
class Student:
    school = "Python Academy"  # class attribute

    def __init__(self, name):
        self.name = name       # instance attribute
```

An instance method uses `self`; a class method uses `@classmethod` and receives `cls`; a static method uses `@staticmethod` and receives neither automatically.

### 8.2 Encapsulation and properties

Encapsulation keeps related data and operations together. Python uses naming conventions rather than strict private access: a leading underscore means “internal use,” while a double underscore triggers name mangling. Properties let a class expose attribute-like access while validating or computing values.

```python
class BankAccount:
    def __init__(self, balance=0):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount
```

### 8.3 Inheritance and `super()`

Inheritance lets a child class reuse or specialize a parent class. Call `super()` to use parent behavior without naming the parent class directly.

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says meow"

cat = Cat("Luna")
print(cat.speak())
```

### 8.4 Polymorphism and abstraction

Polymorphism means different objects can respond to the same operation in their own way. Python often uses duck typing: if an object provides the method a caller needs, it can be used there.

```python
class Email:
    def send(self, text):
        return f"Email: {text}"

class SMS:
    def send(self, text):
        return f"SMS: {text}"

for channel in [Email(), SMS()]:
    print(channel.send("Hello"))
```

An abstract base class can define required methods for subclasses. Import `ABC` and `abstractmethod` from `abc`; a concrete child must implement each abstract method before it can be instantiated.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2
```

The advanced OOP example also introduces dataclasses, special methods, composition, and a small student-management design.

## 9. Data structures and CRUD — `014.DataStructures/` and `10.CRUD/`

The data-structures example revisits lists, tuples, sets, and dictionaries together. Choosing a structure depends on how you need to access and change the data: use a dictionary for key-based lookup, a list for an ordered editable sequence, a tuple for a fixed group, and a set for uniqueness.

CRUD means **Create, Read, Update, Delete**. The student management program combines input, conditions, loops, and collections. A record can be represented as a dictionary, indexed by student ID:

```python
students = {}

# Create
students["101"] = {"name": "Asha", "scores": [91, 95], "skills": {"Python"}}

# Read
print(students["101"]["name"])

# Update
students["101"]["name"] = "Asha Kumar"

# Delete
del students["101"]
```

The repository's interactive program also checks for duplicate IDs, validates scores, collects skills, and displays calculated student information. Its records are held in memory and are cleared when the program exits; file handling would be needed to save them between runs.

## Run the examples

From the repository root, run a file with Python. Put paths containing spaces in quotes:

```sh
python "01.Core Concepts/01-Variables & Naming Rules.py"
python "06.Functions/01.Functions.py"
python "09.OOPs/01.OOP Fundamentals.py"
python "10.CRUD/student_management_system.py"
```

Some scripts prompt for input. The CRUD program runs an interactive menu; choose its exit option to finish.

## Review checklist and practice

Use this section as a short recap after working through the examples. Each
topic below names the concept, the syntax or method worth remembering, and a
small task that checks understanding.

### Core syntax

**Definition:** names refer to values, and each value has a runtime type.
Remember assignment with `=`, comparison with `==`, conversion with
`int()`/`float()`/`str()`, and input through `input()`. Common mistakes are
using `is` for ordinary value comparison, forgetting that input is text, and
assuming uppercase constants cannot be reassigned. Practice by reading two
numbers and printing their sum, quotient, and remainder while handling invalid
input.

### Strings and conditions

**Definition:** a string is an immutable sequence; a conditional selects a
branch. Use indexing and slices, methods such as `strip()`, `lower()`,
`replace()`, and `split()`, plus `if`/`elif`/`else`. Avoid expecting a
string method to mutate the original or writing deeply nested conditions.
Practice by normalizing a user-entered name and assigning a grade from a
numeric score.

### Collections

**Definition:** lists are ordered and mutable, tuples are ordered and fixed,
dictionaries map unique keys to values, and sets store unique hashable values.
Key methods include `append()`/`pop()`, `get()`/`items()`, and set operations
`|`, `&`, and `-`. Common mistakes include indexing a set, using an empty
dictionary when an empty set was intended, and changing a list while
iterating over it. Practice by counting repeated words with a dictionary and
listing unique words with a set.

### Loops and comprehensions

**Definition:** a loop repeats work over an iterable or while a condition is
true. Use `range(start, stop, step)`, `enumerate()`, `zip()`, `break`, and
`continue` deliberately. A common mistake is an unchanging `while` condition,
which creates an infinite loop. Practice by finding the first passing score
and using loop `else` to report when none passes; then rewrite a simple
transformation as a comprehension.

### Functions and modules

**Definition:** a function packages reusable behavior and returns a result.
Use parameters, defaults, `*args`, `**kwargs`, and explicit `return` values;
remember the LEGB scope rule. Avoid mutable default arguments, accidental
global state, and recursion without a base case. A module is an importable
Python file, and `if __name__ == "__main__":` protects script-only startup
code. Practice by moving a calculation into a module and importing it from a
second file.

### Files

**Definition:** file handling persists data outside the running process. Use a
`with` block, explicit encoding, and modes such as `"r"`, `"w"`, and `"a"`;
`pathlib.Path` provides useful path methods. The key mistake is using `"w"`
when append or a deliberate replacement was intended. Catch expected
`FileNotFoundError` and validate JSON structure after loading. Practice by
writing a list of names to JSON, reading it back, and handling a missing file.

### OOP

**Definition:** a class groups state and behavior; an instance is one object
created from that class. Use `__init__()`, `self`, properties, class/static
methods, inheritance with `super()`, and abstract interfaces as appropriate.
Common mistakes are shared mutable class attributes, overusing inheritance,
and treating name mangling as security. Practice by building a validated
`Book` class and a polymorphic formatter for two book types.

### Data structures and CRUD

**Definition:** CRUD is Create, Read, Update, Delete. A nested dictionary is
useful for records keyed by ID; use membership checks before direct indexing,
validate scores before storing them, and guard empty lists before averages,
`min()`, or `max()`. The current project is in-memory, so it does not persist
data after exit. Practice by adding an “add score” operation and then compare
the in-memory design with a JSON-backed version using the file-handling
techniques above.
