# For Loops
"""
A for loop is used to repeat a block of code for each item in an iterable.
Common iterables include strings, lists, tuples, dictionaries, sets, and
range objects.
"""

# Loop through a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)
# apple
# banana
# cherry

# Loop through a string
for character in "Python":
    print(character)

# Loop through a tuple
coordinates = (10, 20, 30)
for coordinate in coordinates:
    print(coordinate)

# Loop through a set
colors = {"red", "green", "blue"}
for color in sorted(colors):
    print(color)

# Loop through a dictionary's keys and values
student = {"name": "Alice", "age": 21, "course": "Python"}
for key in student:
    print(key, student[key])

for key, value in student.items():
    print(f"{key}: {value}")

# range() - generate a sequence of numbers
for number in range(5):
    print(number)
# 0 1 2 3 4

# range() with start and stop values
for number in range(1, 6):
    print(number)
# 1 2 3 4 5

# range() with a step value
for number in range(0, 11, 2):
    print(number)
# 0 2 4 6 8 10

# Counting backwards with range()
for number in range(5, 0, -1):
    print(number)
# 5 4 3 2 1

# enumerate() - get an index and value while iterating
for index, fruit in enumerate(fruits, start=1):
    print(f"{index}. {fruit}")
# 1. apple
# 2. banana
# 3. cherry

# zip() - iterate over multiple iterables at the same time
names = ["Alice", "Bob", "Charlie"]
scores = [90, 85, 95]
for name, score in zip(names, scores):
    print(f"{name}: {score}")

# Nested for loops
for row in range(1, 3):
    for column in range(1, 4):
        print(f"Row {row}, Column {column}")

# break - stop the loop immediately
for number in range(1, 6):
    if number == 4:
        break
    print(number)
# 1 2 3

# continue - skip the current iteration
for number in range(1, 6):
    if number == 3:
        continue
    print(number)
# 1 2 4 5

# pass - do nothing for the current block
for number in range(3):
    if number == 1:
        pass
    print(number)
# 0 1 2

# for-else - the else block runs when the loop finishes without break
search_numbers = [2, 4, 6, 8]
for number in search_numbers:
    if number == 5:
        print("Found 5")
        break
else:
    print("5 was not found")
# 5 was not found

# Build a list using a for loop
squares = []
for number in range(1, 6):
    squares.append(number**2)
print(squares)
# [1, 4, 9, 16, 25]

# Equivalent list comprehension
squares = [number**2 for number in range(1, 6)]
print(squares)
# [1, 4, 9, 16, 25]
