"""
A dictionary is a built-in Python collection that stores data in key-value pairs.

Each item contains:
- Key: Identifies an item.
- Value: Stores the associated data.
Dictionaries are:
1. Ordered – Maintain insertion order (Python 3.7+).
2. Mutable – Can be modified after creation.
3. Dynamic – Can grow or shrink.
4. Unique keys – Duplicate keys are not allowed.
5. Heterogeneous – Values can have different data types.
6. Key-based – Values are accessed using their keys.
"""

student = {"name": "Mahesh", "age": 36, "city": "Hyderabad", "is_active": True}

print(student)
print(type(student))  # <class 'dict'>

student = dict(name="Mahesh", age=36, course="Python")

print(student)  # {'name': 'Mahesh', 'age': 36, 'course': 'Python'}

# Method 1
student = {}

# Method 2
student = dict()

print(student)

# Creating a dictionary using zip()
# The zip() function combines two iterables into key-value pairs.
keys = ["name", "age", "city"]
values = ["Mahesh", 36, "Hyderabad"]

student = dict(zip(keys, values))

print(student)  # {'name': 'Mahesh', 'age': 36, 'city': 'Hyderabad'}


keys = ["name", "age", "city"]

student = dict.fromkeys(keys, None)

print(student)  # {'name': None, 'age': None, 'city': None}

# Important: Be careful when using mutable default values such as lists because every key will reference the same list.

data = dict.fromkeys(["a", "b"], [])

data["a"].append(10)

print(data)


student = {
    "name": "Mahesh",
    "age": 36,
    "marks": 95.5,
    "is_active": True,
    "skills": ["Python", "React", "JavaScript"],
    "address": {"city": "Hyderabad", "state": "Telangana"},
}

print(student)

student = {"name": "Mahesh", "age": 36}

print(student.get("name"))
print(student.get("email"))
print(student.get("email", "Not Available"))  # default value


# Adding a single element
student = {"name": "Mahesh", "age": 36}

student["city"] = "Hyderabad"

print(student)

# Adding multiple elements using update()
student = {"name": "Mahesh", "age": 36}

student.update({"city": "Hyderabad", "course": "Python", "active": True})

print(student)

# Updating an existing value
student = {"name": "Mahesh", "age": 30, "city": "Hyderabad"}

student.update({"age": 36, "city": "Bangalore"})

print(student)

student = {"name": "Mahesh", "age": 36, "city": "Hyderabad"}

keys = list(student.keys())

print(keys)

student = {"name": "Mahesh", "age": 36}

if "name" in student:
    print(student["name"])
else:
    print("Name not available!")

if "email" in student:
    print(student["email"])
else:
    print("Email not available!")


print("email" not in student)


student = {"name": "Mahesh", "age": 36}

print("Mahesh" in student)  # False
print("Mahesh" in student.values())  # True


student = {"name": "Mahesh", "age": 36, "city": "Hyderabad"}

for key in student:
    print(key)


student = {"name": "Mahesh", "age": 36, "city": "Hyderabad"}

for index, (key, value) in enumerate(student.items(), start=1):
    print(index, key, value)


# Program 1: Student Marks Management
students = {"Mahesh": 85, "Ravi": 90, "Kumar": 75, "Suresh": 60}

for name, marks in students.items():
    if marks >= 80:
        grade = "A"
    elif marks >= 60:
        grade = "B"
    elif marks >= 40:
        grade = "C"
    else:
        grade = "Fail"

    print(f"{name}: {marks} - Grade {grade}")


# Program 2: Count Character Frequency
text = "python programming"

frequency = {}

for char in text.upper().strip():
    if char != " ":
        frequency[char] = frequency.get(char, 0) + 1

print(frequency)


# Program 3: Word Frequency Counter

sentence = "python is easy and python is powerful"
words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(frequency)

print("=======Find Maximum Value==========")

# Program 4: Find Maximum Value
marks = {"Mahesh": 85, "Ravi": 90, "Kumar": 75, "Suresh": 95}

topper = max(marks, key=marks.get)

print("Topper:", topper)
print("Marks:", marks[topper])
print("=======Find Maximum Value==========")
newTopperName = ""
newTopperMarks = 0
for name, mark in marks.items():
    if mark > newTopperMarks:
        newTopperMarks = mark
        newTopperName = name

print("Topper:", newTopperName)
print("Marks:", newTopperMarks)

print("=======Merge Two Dictionaries==========")
# Program 5: Merge Two Dictionaries
dict1 = {"name": "Mahesh", "age": 36}

dict2 = {"city": "Hyderabad", "role": "Developer"}

result = dict1 | dict2  # Merge

print(result)

print("=======Remove Duplicate Values==========")
data = {
    "a": 10,
    "b": 20,
    "c": 10,
    "d": 30,
    "e": 20
}

unique = {}

for key, value in data.items():

    if value not in unique.values():
        unique[key] = value

print(unique)

print("=======Sort Dictionary by Values===Asc=======")

# Program 7: Sort Dictionary by Values
marks = {
    "Mahesh": 85,
    "Ravi": 90,
    "Kumar": 75,
    "Suresh": 95
}

sorted_marks = dict(
    sorted(
        marks.items(),
        key=lambda item: item[1]
    )
)

print(sorted_marks)

print("=======Sort Dictionary by Values===Dsc=======")
sorted_marks = dict(
    sorted(
        marks.items(),
        key=lambda item: item[1],
        reverse=True
    )
)

print(sorted_marks)

print("=======Group Data Using Dictionary==========")
# Program 8: Group Data Using Dictionary
employees = [
    {"name": "Mahesh", "department": "IT"},
    {"name": "Ravi", "department": "HR"},
    {"name": "Kumar", "department": "IT"},
    {"name": "Suresh", "department": "HR"}
]

grouped = {}

for employee in employees:

    department = employee["department"]

    if department not in grouped:
        grouped[department] = []

    grouped[department].append(employee["name"])

print(grouped)


print("================")

import json

user = {
    "id": 101,
    "name": "Mahesh",
    "role": "Developer"
}

json_data = json.dumps(user, indent=4)

print(json_data)