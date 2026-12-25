# Functions
"""
A function is a reusable block of code that performs a specific task.

Instead of writing the same code multiple times, we define a function once and call it whenever needed.

Functions help make programs easier to read, test, and maintain.
"""

# Defining and calling a function
def greet():
    """Print a simple greeting."""
    print("Hello, Python!")


greet()
# Hello, Python!

# Parameters allow a function to receive input
def greet_person(name):
    print(f"Hello, {name}!")


greet_person("Alice")
# Hello, Alice!

# A parameter is the variable in the definition; an argument is the value
# passed when the function is called.

# Multiple positional parameters
def add_numbers(first_number, second_number): # first_number, second_number is a parameters
    return first_number + second_number


result = add_numbers(10, 5)  # "10" and "5" is an arguments
print(result)
# 15


# Keyword arguments make calls more descriptive
def introduce(name, age, city):
    return f"{name} is {age} years old and lives in {city}."


print(introduce(name="Alice", age=21, city="London"))
# Alice is 21 years old and lives in London.

# Default parameters provide a fallback value
def power(number, exponent=2):
    return number**exponent


print(power(4))
# 16
print(power(2, 3))
# 8

# Return values can be stored, printed, or used in another expression
def calculate_area(length, width):
    return length * width


area = calculate_area(8, 5)
print(f"Area: {area}")
# Area: 40

# A function can return multiple values as a tuple
def divide_with_remainder(dividend, divisor):
    quotient = dividend // divisor
    remainder = dividend % divisor
    return quotient, remainder


quotient, remainder = divide_with_remainder(17, 5)
print(quotient, remainder)
# 3 2

# A function without return sends back None
def show_message(message):
    print(message)


message_result = show_message("This function prints a message.")
print(message_result)
# This function prints a message.
# None

# *args accepts any number of positional arguments
def calculate_total(*prices):
    return sum(prices)


print(calculate_total(10, 20, 15))
# 45

# **kwargs accepts any number of keyword arguments
def display_profile(**profile):
    for key, value in profile.items():
        print(f"{key}: {value}")


display_profile(name="Alice", role="Developer", experience=2)

# Combining regular parameters, *args, and **kwargs
def create_order(customer, *items, **details):
    return {
        "customer": customer,
        "items": items,
        "details": details,
    }


order = create_order(
    "Alice",
    "keyboard",
    "mouse",
    delivery="Express",
    gift_wrap=True,
)
print(order)

# Scope: local variables exist inside the function
tax_rate = 0.10


def calculate_price(price):
    tax = price * tax_rate
    return price + tax


print(calculate_price(100))
# 110.0

# Practical example: classify a score
def get_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


print(get_grade(86))
# B

# Practical example: validate a password
def is_valid_password(password):
    return len(password) >= 8 and any(character.isdigit() for character in password)


print(is_valid_password("python123"))
# True
print(is_valid_password("python"))
# False

# Functions can call other functions
def calculate_discount(price, discount_percent):
    discount = price * discount_percent / 100
    return price - discount


def calculate_final_price(price, discount_percent, tax_percent):
    discounted_price = calculate_discount(price, discount_percent)
    tax = discounted_price * tax_percent / 100
    return discounted_price + tax


print(calculate_final_price(100, 20, 10))
# 88.0

# Type hints document expected inputs and outputs
def rectangle_perimeter(length: float, width: float) -> float:
    return 2 * (length + width)


print(rectangle_perimeter(8, 5))
# 26

# A recursive function calls itself
def factorial(number):
    if number <= 1:
        return 1
    return number * factorial(number - 1)


print(factorial(5))
# 120
