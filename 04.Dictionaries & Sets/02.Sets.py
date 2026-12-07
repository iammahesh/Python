# Sets
"""
A set is a built-in Python data type used to store a collection of unique
items.

Characteristics of sets:
- Unordered: items do not have a fixed index.
- Mutable: items can be added and removed.
- No duplicates: repeated values are stored only once.
- Items must be hashable.
- Sets support mathematical operations such as union and intersection.
"""

# Creating sets
numbers = {1, 2, 3, 4, 4}
fruits = {"apple", "banana", "cherry"}
empty_set = set()
set_from_list = set([1, 2, 2, 3])

print(numbers)
# {1, 2, 3, 4}
print(fruits)
print(empty_set)
# set()
print(set_from_list)
# {1, 2, 3}

# Membership testing
print(2 in numbers)
# True
print(10 not in numbers)
# True

# Adding and removing items
numbers.add(5)
numbers.update([6, 7])
print(numbers)
# {1, 2, 3, 4, 5, 6, 7}

numbers.remove(7)  # Raises KeyError if the item is missing
numbers.discard(100)  # Does nothing if the item is missing
print(numbers)
# {1, 2, 3, 4, 5, 6}

# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

# union() - all items from both sets
print(set_a.union(set_b))
# {1, 2, 3, 4, 5, 6}
print(set_a | set_b)

# intersection() - items present in both sets
print(set_a.intersection(set_b))
# {3, 4}
print(set_a & set_b)

# difference() - items in the first set but not the second
print(set_a.difference(set_b))
# {1, 2}
print(set_a - set_b)

# symmetric_difference() - items in either set, but not both
print(set_a.symmetric_difference(set_b))
# {1, 2, 5, 6}
print(set_a ^ set_b)

# Set relationship methods
small_set = {1, 2}
large_set = {1, 2, 3, 4}
print(small_set.issubset(large_set))
# True
print(large_set.issuperset(small_set))
# True
print(set_a.isdisjoint({10, 20}))
# True

# Set methods that modify the set
update_example = {1, 2}
update_example.update({3, 4})
print(update_example)
# {1, 2, 3, 4}

intersection_example = {1, 2, 3, 4}
intersection_example.intersection_update({3, 4, 5})
print(intersection_example)
# {3, 4}

difference_example = {1, 2, 3, 4}
difference_example.difference_update({3, 4})
print(difference_example)
# {1, 2}

symmetric_example = {1, 2, 3}
symmetric_example.symmetric_difference_update({3, 4})
print(symmetric_example)
# {1, 2, 4}

# copy() - creates a shallow copy of a set
set_copy = set_a.copy()
print(set_copy)

# pop() - removes and returns an arbitrary item
pop_example = {"red", "green", "blue"}
removed_item = pop_example.pop()
print(removed_item in {"red", "green", "blue"})
# True

# clear() - removes all items from a set
clear_example = {1, 2, 3}
clear_example.clear()
print(clear_example)
# set()

# Built-in functions
scores = {10, 20, 30, 40}
print(len(scores))
# 4
print(min(scores))
# 10
print(max(scores))
# 40
print(sum(scores))
# 100
print(sorted(scores))
# [10, 20, 30, 40]
print(any({0, 0, 5}))
# True
print(all({1, 2, 3}))
# True
print(set(("python", "sets", "python")))
# {'python', 'sets'}

# Iterating over a set
for item in sorted(fruits):
    print(item)

# Immutable set with frozenset
immutable_set = frozenset([1, 2, 3])
print(immutable_set)
# frozenset({1, 2, 3})
