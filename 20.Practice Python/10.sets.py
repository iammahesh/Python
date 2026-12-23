fruits = {"apple", "banana", "orange", "apple"}
numbers = {10, 20, 30, 40, 50}
mixed = {10, "Python", 3.14, True}

print(numbers)
print(fruits)
print(mixed)
print(type(numbers))
print(len(numbers))

# Correct way
my_set = set()
print(type(my_set)) # <class 'set'>

# This creates an empty dictionary, NOT a set
my_set = {}
print(type(my_set)) # <class 'dict'>

# Interview important
# set() creates an empty set, whereas {} creates an empty dictionary.


# Sets Do Not Allow Duplicates
numbers = {10, 20, 30, 10, 20, 40}

# Only unique elements are stored.
print(numbers) # {40, 10, 20, 30}


fruits = {"apple", "banana"}

fruits.add("orange")

print(fruits)

fruits = {"apple", "banana"}

fruits.update(["orange", "mango"])

print(fruits)


numbers = {10, 20, 30, 40}

removed = numbers.pop()

print("Removed:", removed)
print("Remaining:", numbers)