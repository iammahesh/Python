# A list is an ordered, mutable collection that stores multiple elements in a single variable.

# A list can contain different data types, including strings, integers, floats, booleans, and even other lists.

# List of strings
fruits = ["Apple", "Banana", "Orange", "Mango", "Grapes"]

# List of integers
numbers = [10, 20, 30, 40, 50]

# Empty list
empty_list = []

# Mixed data types
data = [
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

# Nested list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

print(numbers)
print(empty_list)
print(fruits)
print(type(fruits))

# Using the list() constructor
numbers = list((10, 20, 30, 40))

print(numbers)  # [10, 20, 30, 40]

data = list(
    (
        None,
        False,
        3.14,
        "code",
        {"id": 101, "status": "active"},
        [7, 8, 9],
        {2, 4, 6},
        (8, 9),
        42,
    )
)

print(data)


text = "Python"

characters = list(text)

print(characters)  # ['P', 'y', 't', 'h', 'o', 'n']

numbers = [0] * 5

print(numbers)  # [0, 0, 0, 0, 0]

# List slicing
# list_name[start:stop:step]
numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print(numbers[1:4])  # [20, 30, 40]
print(numbers[:4])  # [10, 20, 30, 40]
print(numbers[3:])  # [40, 50, 60, 70, 80]
print(numbers[:])  # [10, 20, 30, 40, 50, 60, 70, 80]
print(numbers[::2])  # [10, 30, 50, 70]
print(numbers[1::2])  # [20, 40, 60, 80]

print(numbers[-4:-1])  # [50, 60, 70]
print(numbers[-3:])  # [60, 70, 80]
print(numbers[:-2])  # [10, 20, 30, 40, 50, 60]
print(numbers[::-2])  # [80, 60, 40, 20]


numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [100, 200]

print(numbers)  # [10, 100, 200, 40, 50]

numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [100, 200, 300, 400]

print(numbers)  # [10, 100, 200, 300, 400, 40, 50]

print(len(fruits))  # 4
# Update one element
fruits[1] = "Orange"

print(fruits)

numbers = [10, 20, 30, 40, 50]

numbers[1:3] = [200, 300]

print(numbers)


fruits.append("Mango")

print(fruits)

numbers = [10, 20]

numbers.append([30, 40, 50])
print(numbers)  # [10, 20, [30, 40, 50]]

numbers = [10, 20]

numbers.extend([30, 40, 50])
print(numbers)  # [10, 20, 30, 40, 50]

# Inserts an element at a specified index.

fruits = ["Apple", "Mango"]

fruits.insert(1, "Banana")

print(fruits)


if len(numbers) > 1:
    print(numbers[1])
else:
    print("Invalid index")

fruits = ["Apple", "Banana", "Orange"]

fruits[1] = "Mango"

print(fruits)


numbers = [1, 2, 3, 4, 5]

for index in range(len(numbers)):
    numbers[index] *= 2

print(numbers)

fruits = ["Apple", "Banana", "Orange", "Banana"]

fruits.remove("Banana")  # ['Apple', 'Orange', 'Banana']

print(fruits)

fruits = ["Apple", "Banana", "Orange", "Banana"]

# fruits = [fruit for fruit in fruits if fruit != "Banana"]

# print(fruits)

for fruit in fruits:
    if fruit == "Banana" and fruits.index("Banana"):
        fruits.remove("Banana")

print(fruits)


fruits = ["Apple", "Banana", "Orange"]

for index, fruit in enumerate(fruits):
    print(index, fruit)


fruits = ["Apple", "Banana", "Orange"]

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)


numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number**2)

print(squares)

squares = [number**2 for number in numbers]

print(squares)


numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = [number for number in numbers if number % 2 == 0]

print(even_numbers)

names = ["mahesh", "ravi", "kiran"]

uppercase = [name.upper() for name in names]

print(names)
print(uppercase)

numbers = [1, 2, 3, 4, 5, 6]
result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]
print(result)


original = [10, 20, 30]

copied = original

copied.append(40)

print(original)  # [10, 20, 30, 40]
print(copied)  # [10, 20, 30, 40]

print(original is copied)  # True


original = [10, 20, 30]

copied = original.copy()

copied.append(40)

print(original)  # [10, 20, 30]
print(copied)  # [10, 20, 30, 40]

print(original is copied)  # False


import copy

original = [[10, 20], [30, 40]]

copied = copy.deepcopy(original)

copied[0][0] = 100

print(original)
print(copied)


numbers = [10, 20, 30]

a, b, c = numbers

print(a)
print(b)
print(c)


numbers = [10, 20, 30, 40, 50]

first, *middle, last = numbers

print(first)
print(middle)
print(last)


fruits = ["Apple", "Banana", "Orange"]

print("Apple" in fruits)
print("Mango" in fruits)

print("Mango" not in fruits)


numbers = [10, 20, 30, 40, 50]

print("Length:", len(numbers))  # 5
print("Largest:", max(numbers))  # 50
print("Smallest:", min(numbers))  # 10
print("Total:", sum(numbers))  # 150
print("Order:", sorted(numbers))  # Sorted list
print("is Any:", any(numbers))  # True
print("is All:", all(numbers))  # True

# any() returns True if at least one condition is True.
print(any(number > 5 for number in numbers))  # True

# all() returns True if every condition is True.
print(all(number > 0 for number in numbers))  # True


numbers = [10, 20, 30, 40, 50]

reversed_numbers = numbers[::-1]

print(reversed_numbers)  # [50, 40, 30, 20, 10]


# Remove duplicate elements
numbers = [10, 20, 10, 30, 20, 40]
unique_numbers = list(dict.fromkeys(numbers))
print("Original numbers", unique_numbers)
print("Unique numbers", numbers)


# Find duplicate elements
numbers = [10, 20, 30, 20, 40, 10, 50]

duplicates = []

for number in numbers:
    if numbers.count(number) > 1 and number not in duplicates:
        duplicates.append(number)

print("Duplicates numbers", duplicates)

# Flatten a nested list
nested = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

flattened = [item for row in nested for item in row]

print(flattened)


# Find the frequency of each element
numbers = [10, 20, 10, 30, 20, 10, 40, 50]

frequency = {}

for number in numbers:
    frequency[number] = frequency.get(number, 0) + 1

print(frequency)


# Check whether a list is a palindrome
numbers = [1, 2, 3, 2, 1]

if numbers == numbers[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")