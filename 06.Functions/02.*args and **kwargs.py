# *args and **kwargs
"""
*args and **kwargs allow a function to accept a flexible number of arguments.

- *args collects extra positional arguments into a tuple.
- **kwargs collects extra keyword arguments into a dictionary.
"""

# *args collects positional arguments into a tuple
def show_numbers(*args):
    print(args)
    print(type(args))


show_numbers(10, 20, 30)
# (10, 20, 30)
# <class 'tuple'>

# Process each value received through *args
def calculate_total(*prices):
    total = 0
    for price in prices:
        total += price
    return total


print(calculate_total(10, 15, 20))
# 45
print(calculate_total(5, 10))
# 15

# **kwargs collects keyword arguments into a dictionary
def show_profile(**kwargs):
    print(kwargs)
    print(type(kwargs))


show_profile(name="Alice", age=21, role="Developer")
# {'name': 'Alice', 'age': 21, 'role': 'Developer'}
# <class 'dict'>

# Process each key-value pair received through **kwargs
def display_settings(**settings):
    for key, value in settings.items():
        print(f"{key}: {value}")


display_settings(theme="dark", language="English", notifications=True)

# Combine regular parameters, *args, and **kwargs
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
# {'customer': 'Alice', 'items': ('keyboard', 'mouse'),
#  'details': {'delivery': 'Express', 'gift_wrap': True}}

# A required parameter must come before *args and **kwargs
def build_message(title, *parts, **options):
    separator = options.get("separator", " ")
    message = separator.join(parts)
    return f"{title}: {message}"


print(build_message("Message", "Hello", "Python"))
# Message: Hello Python
print(build_message("Message", "Hello", "Python", separator="-"))
# Message: Hello-Python

# Unpacking a list or tuple into positional arguments with *
numbers = [10, 20, 30]
print(calculate_total(*numbers))
# 60

# Unpacking a dictionary into keyword arguments with **
profile = {"name": "Bob", "age": 25, "role": "Designer"}
show_profile(**profile)

# Forwarding flexible arguments to another function
def log_message(message, level="INFO"):
    print(f"[{level}] {message}")


def log_from_options(*args, **kwargs):
    log_message(*args, **kwargs)


log_from_options("Server started")
# [INFO] Server started
log_from_options("Connection failed", level="ERROR")
# [ERROR] Connection failed

# Practical example: calculate an average
def calculate_average(*numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


print(calculate_average(80, 90, 100))
# 90.0

# Practical example: create a user profile
def create_profile(username, **details):
    profile = {"username": username}
    profile.update(details)
    return profile


print(create_profile("alice", email="alice@example.com", active=True))
# {'username': 'alice', 'email': 'alice@example.com', 'active': True}
