# Modules and Packages
"""
A module is a Python file containing reusable code such as functions,
classes, and variables.

A package is a directory containing related modules. Packages help organize
larger projects into meaningful groups.
"""

# Import a complete module
import math

print(math.sqrt(25))
# 5.0
print(math.pi)
# 3.141592653589793

# Import selected names from a module
from math import ceil, floor, sqrt

print(sqrt(36))
# 6.0
print(ceil(4.2))
# 5
print(floor(4.8))
# 4

# Import a module with an alias
import datetime as dt

today = dt.date.today()
print(today)

# Import a name with an alias
from collections import Counter as WordCounter

word_counts = WordCounter("banana")
print(word_counts["a"])
# 3

# Import and use a standard-library package
from pathlib import Path

current_file = Path(__file__)
print(current_file.name)
# 01.Modules and Packages.py

# A module can contain reusable functions
def calculate_circle_area(radius):
    return math.pi * radius**2


print(calculate_circle_area(2))
# 12.566370614359172

# __name__ identifies how this file is being used
print(__name__)
# __main__ when this file is run directly
# 07.Modules.01.Modules and Packages when imported using a valid module name


def main():
    """Run the examples that belong to this script."""
    print("This code runs when the module is executed directly.")


if __name__ == "__main__":
    main()

# Example custom module structure:
#
# project/
# ├── main.py
# ├── math_utils.py
# └── tools/
#     ├── __init__.py
#     └── text_utils.py
#
# In main.py:
# from math_utils import calculate_circle_area
# from tools.text_utils import capitalize_words

# Example math_utils.py:
# def calculate_circle_area(radius):
#     return 3.14159 * radius**2

# A package groups related modules:
#
# from tools import text_utils
# print(text_utils.capitalize_words("hello python"))

# __init__.py marks and configures a package.
# It can be empty, or it can expose selected package-level names:
# from .text_utils import capitalize_words

# Common import patterns:
# import module_name
# from module_name import function_name
# import module_name as alias
# from package_name.module_name import function_name

# Avoid wildcard imports because they hide where names came from:
# from module_name import *
