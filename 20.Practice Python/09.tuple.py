# Creating a tuple
fruits = ("apple", "banana", "orange")

print(fruits)
print("Data Type:", type(fruits))

# Output:
# ('apple', 'banana', 'orange')

empty_tuple = ()

print(empty_tuple)
print(type(empty_tuple))

# You can also create an empty tuple using the tuple() constructor.
empty_tuple = tuple()

print(empty_tuple)

# Tuple with Different Data Types
person = (
    101,
    "Mahesh",
    85.5,
    True
)

print(person)

# Single-Element Tuple
# To create a tuple containing only one element, you must include a trailing comma.

# Correct
single_tuple = (10,)

print(single_tuple)
print(type(single_tuple))

# Output:
# (10,)
# <class 'tuple'>

# Without the comma:
value = (10)

print(value)
print(type(value))

# Output:
# 10
# <class 'int'>


fruits = ("Apple", "Banana", "Orange")

for index, fruit in enumerate(fruits):
    print(index, fruit)

numbers = (10, 20, 30, 40)

i = 0

while i < len(numbers):
    print(numbers[i])
    i += 1


students = (
    (101, "Mahesh", 85),
    (102, "Rahul", 90),
    (103, "Kiran", 88)
)

for student_id, name, marks in students:
    print(f"ID: {student_id}")
    print(f"Name: {name}")
    print(f"Marks: {marks}")
    print("----------------")