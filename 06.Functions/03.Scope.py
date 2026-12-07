# Scope in Python
"""
Scope determines where a variable can be accessed.

Python searches for a name using LEGB order:
- Local: inside the current function
- Enclosing: inside an outer function
- Global: at the module level
- Built-in: names provided by Python
"""

# Global scope
language = "Python"


def show_language():
    # A function can read a variable from global scope
    print(language)


show_language()
# Python

# Local scope
def show_local_variable():
    message = "This variable exists only inside the function."
    print(message)


show_local_variable()

# A local variable shadows a global variable with the same name
name = "Global Alice"


def show_local_name():
    name = "Local Bob"
    print(name)


show_local_name()
print(name)
# Local Bob
# Global Alice

# A local variable cannot be accessed outside its function
def create_local_value():
    local_value = 100
    return local_value


value = create_local_value()
print(value)
# 100

# global allows a function to reassign a global variable
login_count = 0


def record_login():
    global login_count
    login_count += 1


record_login()
record_login()
print(login_count)
# 2

# Prefer returning a value instead of changing global state
def increment_count(count):
    return count + 1


login_count = increment_count(login_count)
print(login_count)
# 3

# Enclosing scope: an inner function can read from an outer function
def create_greeting(name):
    greeting = "Hello"

    def greet():
        print(f"{greeting}, {name}!")

    return greet


greet_alice = create_greeting("Alice")
greet_alice()
# Hello, Alice!

# nonlocal allows an inner function to modify an enclosing variable
def create_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter = create_counter()
print(counter())
# 1
print(counter())
# 2

# Each call to create_counter() gets an independent enclosed variable
another_counter = create_counter()
print(another_counter())
# 1
print(counter())
# 3

# Built-in scope: len() and sum() are found in Python's built-ins
numbers = [10, 20, 30]
print(len(numbers))
# 3
print(sum(numbers))
# 60

# LEGB name lookup example
message = "global message"


def outer_function():
    message = "enclosing message"

    def inner_function():
        message = "local message"
        print(message)

    inner_function()
    print(message)


outer_function()
print(message)
# local message
# enclosing message
# global message

# Function parameters are local variables
def describe_user(username):
    description = f"User: {username}"
    return description


print(describe_user("alice"))
# User: alice
