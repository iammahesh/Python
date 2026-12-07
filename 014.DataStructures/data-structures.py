# Data Structures
print("=" * 30)
print(f"{'=' * 7} Data Structure {'=' * 7} ")
print("=" * 30)
# Creating a list
fruits = [
    None,
    False,
    3.14,
    "code",
    {"id": 101, "status": "active"},
    [7, 8, 9],
    {2, 4, 6},
    (8, 9),
    42,
]

print(fruits)
# Output: [None, False, 3.14, 'code', {'id': 101, 'status': 'active'}, [7, 8, 9], {2, 4, 6}, (8, 9), 42]
# Lists
my_list = [
    None,
    False,
    3.14,
    "code",
    {"id": 101, "status": "active"},
    [7, 8, 9],
    {2, 4, 6},
    (8, 9),
    42,
]
print(my_list)
print(type(my_list))  # type of list - list

print(len(my_list))  # length List - 11

# Lists are ordered collections that can hold mixed data types, including other lists. They allow duplicates and can be modified (e.g., you can add elements)

# Methods -
# append()	Adds an element to the end
# extend()	Adds multiple elements to the end
# insert()	Inserts an element at a specified index
# remove()	Removes the first matching element
# pop()	    Removes and returns an element
# clear()	Removes all elements
# index()	Returns the index of an element
# count()	Returns the number of occurrences
# sort()	Sorts the list
# reverse()	Reverses the list
# copy()	Returns a shallow copy of the list


# Sets
my_set = {1, 2, 3, 4, 5}
print(my_set)
print(type(my_set))  # type of list - list
print(len(my_set))  # length List - 11

my_set = {1, 1, 2, 3, 4, 2, 4}
print(my_set)  # remove duplicate values automatically

print({1, 2, 3} == {1, 3, 2})  # True, Ordered automatically
print({1, 2, 3} == {1, 1, 3, 2, 3})  # True

# Sets are ordered collection


# Tuples
my_tuple = (1, 2, 3)

print(my_tuple)
print(len(my_tuple))  # length Tuple - 3

print((1, 2) == (2, 1))  # False

# Once a tuple is declared, you can't add to it or change any of the values in it.

# Dictionaries
my_dictionaries = {"apple": "A red", "orange": "A Orange"}

# Sets and Dictionaries both are defined with curly brackets
# Sets have unique values, Dictionaries have unique keys
# The order doesn't matter


print(456 % 10)