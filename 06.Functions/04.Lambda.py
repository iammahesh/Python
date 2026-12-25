# Lambda Functions
"""
A lambda function is a small anonymous function created using the lambda keyword.
and lambda function written in one line.

Syntax:
    lambda parameters: expression

The expression is evaluated and returned automatically. Lambda functions are
best suited for short operations used once or passed to another function.
"""

# A lambda with one parameter
square = lambda number: number**2
print(square(5))
# 25

# A lambda with multiple parameters
add = lambda first, second: first + second
print(add(10, 5))
# 15

# A lambda with a default parameter
power = lambda number, exponent=2: number**exponent
print(power(4))
# 16
print(power(2, 3))
# 8

# A lambda with a conditional expression
classify_number = lambda number: "even" if number % 2 == 0 else "odd"
print(classify_number(7))
# odd

# sorted() with a lambda key
students = [
    {"name": "Alice", "score": 85},
    {"name": "Bob", "score": 92},
    {"name": "Charlie", "score": 78},
]
students_by_score = sorted(students, key=lambda student: student["score"], reverse=True)
print(students_by_score)

# Sort strings by their length
words = ["Python", "is", "powerful"]
print(sorted(words, key=lambda word: len(word)))
# ['is', 'Python', 'powerful']

# map() applies a lambda to every item
numbers = [1, 2, 3, 4]
squared_numbers = list(map(lambda number: number**2, numbers))
print(squared_numbers)
# [1, 4, 9, 16]

# map() with two iterables
first_numbers = [1, 2, 3]
second_numbers = [10, 20, 30]
sums = list(map(lambda first, second: first + second, first_numbers, second_numbers))
print(sums)
# [11, 22, 33]

# filter() keeps items for which the lambda returns True
even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
print(even_numbers)
# [2, 4]

# filter() can select strings by length
long_words = list(filter(lambda word: len(word) > 5, words))
print(long_words)
# ['Python', 'powerful']

# reduce() combines items into one result
from functools import reduce

product = reduce(lambda first, second: first * second, numbers)
print(product)
# 24

# A lambda can be passed directly as a callback
def apply_operation(first, second, operation):
    return operation(first, second)


print(apply_operation(8, 3, lambda first, second: first - second))
# 5
print(apply_operation(8, 3, lambda first, second: first / second))
# 2.6666666666666665

# A lambda can capture a value from its enclosing scope
def create_multiplier(factor):
    return lambda number: number * factor


double = create_multiplier(2)
triple = create_multiplier(3)
print(double(10))
# 20
print(triple(10))
# 30

# Use a regular def when logic is complex or needs a helpful name
def is_valid_score(score):
    return 0 <= score <= 100


print(is_valid_score(85))
# True
