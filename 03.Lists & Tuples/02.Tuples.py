# Tuples
"""
A Tuple is a built-in Python data type used to store multiple items in a single variable.
- Tuples are ordered and immutable, meaning once a tuple is created, its elements cannot be changed, added, or removed.

Characteristics of Tuples
- Ordered: Maintains insertion order.
- Immutable: Cannot modify elements after creation.
- Allows duplicates: Duplicate values are permitted.
- Multiple data types: Can contain integers, strings, floats, booleans, etc.
- Nested tuples: Can contain other tuples.
- Supports indexing: Access elements using positive and negative indexes.
- Supports slicing: Extract a portion of a tuple.
- Iterable: Supports for and while loops.
- Memory efficient: Generally uses less memory than an equivalent list.
- Hashable: A tuple containing only hashable elements can be used as a dictionary key or set element.
"""

tuple1 = (1, 2, 3, 4, 5)

print(tuple1)
# (1, 2, 3, 4, 5)

# Tuple of integers
tuple1 = (1, 2, 3, 4, 5)

# Tuple of strings
tuple2 = ("apple", "banana", "cherry")

# Mixed data types
tuple3 = (1, "Python", 3.14, True)

# Nested tuple
tuple4 = ((1, 2), (3, 4), (5, 6))

# Empty tuple
tuple5 = ()

# Tuple without parentheses
tuple6 = 10, 20, 30

# Tuple using tuple() constructor
tuple7 = tuple([1, 2, 3, 4])

print(tuple1)
print(tuple2)
print(tuple3)
print(tuple4)
print(tuple5)
print(tuple6)
print(tuple7)

# Methods

# count() - counts the number of times a value appears in the tuple
tuple8 = (1, 2, 2, 3, 2, 4)
print(tuple8.count(2))
# 3

# index() - finds the index of the first occurrence of a value
print(tuple8.index(2))
# 1

# index() with start and stop positions
print(tuple8.index(2, 2, 5))
# 2

# Built-in functions

# len() - returns the number of items in the tuple
print(len(tuple8))
# 6

# min() - returns the smallest value in the tuple
print(min(tuple8))
# 1

# max() - returns the largest value in the tuple
print(max(tuple8))
# 4

# sum() - returns the total of all numeric values in the tuple
print(sum(tuple8))
# 14

# sorted() - returns a sorted list from the tuple
print(sorted(tuple8))
# [1, 2, 2, 2, 3, 4]

# any() - returns True if at least one item is truthy
print(any((False, 0, "Python")))
# True

# all() - returns True if every item is truthy
print(all((1, "Python", True)))
# True

# tuple() - converts an iterable into a tuple
print((["apple", "banana", "cherry"]))
# ('apple', 'banana', 'cherry')

# enumerate() - returns index-value pairs
for index, value in enumerate(tuple2):
    print(index, value)
# 0 apple
# 1 banana
# 2 cherry

# reversed() - returns a reverse iterator
print((reversed(tuple2)))
# ('cherry', 'banana', 'apple')
