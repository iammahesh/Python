def employee_details(name, role="Developer", country="India"):
    print(f"Name: {name}")
    print(f"Role: {role}")
    print(f"Country: {country}")


employee_details("Mahesh")
employee_details("Ravi", "Manager")
employee_details("John", "Designer", "USA")

print("================")


def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item("Apple"))  # ['Apple']
print(add_item("Banana"))  # ['Apple', 'Banana']
print("================")


def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


print(add_item("Apple"))  # ['Apple']
print(add_item("Banana"))  # ['Banana']

print("================")


def calculate(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    return addition, subtraction, multiplication


result = calculate(20, 10)

print(result)

print("================")


def calculate(a, b):
    return a + b, a - b, a * b


add, sub, mul = calculate(20, 10)

print("Addition:", add)
print("Subtraction:", sub)
print("Multiplication:", mul)

print("=======*args=========")

"""
*args – Variable-Length Positional Arguments
*args allows a function to accept any number of positional arguments.
"""


def addition(*args):
    print(args)  # (10, 20, 30, 40)
    print(type(args))  # <class 'tuple'>

    total = 0

    for number in args:
        total += number

    return total


print(addition(10, 20))
print(addition(10, 20, 30))
print(addition(10, 20, 30, 40))

print("=======**kwargs=========")
"""
**kwargs – Variable-Length Keyword Arguments
**kwargs allows a function to accept any number of keyword arguments.
"""


def student_details(**kwargs):
    print(kwargs)  # {'name': 'Mahesh', 'age': 36, 'city': 'Hyderabad'}
    print(type(kwargs))  # <class 'dict'>


student_details(name="Mahesh", age=36, city="Hyderabad")


def employee_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")


employee_details(
    name="Mahesh",
    role="Frontend Developer",
    experience=10,
    location="Hyderabad"
)

print("=======*args and **kwargs Together=========")
# Using *args and **kwargs Together
def display_details(*args, **kwargs):
    print("Positional Arguments:")

    for value in args:
        print(value)

    print("Keyword Arguments:")

    for key, value in kwargs.items():
        print(f"{key}: {value}")


display_details(
    "Mahesh",
    36,
    role="Developer",
    city="Hyderabad",
)

print("=======Unpacking Arguments=========")
"""
You can unpack lists and dictionaries when calling functions.
"""

# Unpacking a list using *:
def addition(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

print(addition(*numbers))

# Unpacking a dictionary using **:
def employee(name, role):
    print(name, role)


details = {
    "name": "Mahesh",
    "role": "Developer"
}

employee(**details)

print("===================")

def outer_function():
    message = "Hello from outer function"
    count = 10

    def inner_function():
        print(message)
        nonlocal count
        count += 5

    inner_function()
    print("Count :", count)

outer_function()

print("======Lambda==========")
# A lambda function is a small anonymous function created using the lambda keyword.

# Normal Function
def addition(a, b):
    return a + b


print(addition(10, 20))

# Lambda Function
addition = lambda a, b: a + b

print(addition(10, 20))

# Lambda With One Argument
square = lambda number: number ** 2

print(square(5))

# Lambda With Multiple Arguments
calculate = lambda a, b, c: a + b + c

print(calculate(10, 20, 30))