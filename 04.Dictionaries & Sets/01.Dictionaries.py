# Dictionaries
"""
A dictionary is a built-in Python data type used to store data as key-value
pairs.

Characteristics of dictionaries:
- Mutable: items can be added, changed, and removed.
- Keys must be unique and hashable.
- Values can be any data type.
- Insertion order is preserved.
- Dictionaries can be nested.
"""

# Creating dictionaries
student = {
    "name": "Alice",
    "age": 21,
    "course": "Python",
}

empty_dictionary = {}
dictionary_from_pairs = dict([("language", "Python"), ("version", 3)])

print(student)
# {'name': 'Alice', 'age': 21, 'course': 'Python'}
print(empty_dictionary)
# {}
print(dictionary_from_pairs)
# {'language': 'Python', 'version': 3}

# Accessing values
print(student["name"])
# Alice
print(student.get("age"))
# 21
print(student.get("city", "Unknown"))
# Unknown

# Adding and updating items
student["city"] = "London"
student["age"] = 22
student.update({"course": "Data Science", "grade": "A"})
print(student)
# {'name': 'Alice', 'age': 22, 'course': 'Data Science', 'city': 'London', 'grade': 'A'}

# Checking membership
print("name" in student)
# True
print("phone" not in student)
# True

# Dictionary methods

# clear() - removes all items from a dictionary
clear_example = {"a": 1, "b": 2}
clear_example.clear()
print(clear_example)
# {}

# copy() - creates a shallow copy of a dictionary
student_copy = student.copy()
print(student_copy)

# fromkeys() - creates a dictionary from keys with a shared default value
print(dict.fromkeys(["name", "age"], "not provided"))
# {'name': 'not provided', 'age': 'not provided'}

# get() - returns a value without raising an error for a missing key
print(student.get("course"))
# Data Science

# items() - returns key-value pairs
for key, value in student.items():
    print(key, value)

# keys() - returns all keys
print(list(student.keys()))

# values() - returns all values
print(list(student.values()))

# pop() - removes and returns the value for a key
pop_example = {"name": "Alice", "age": 22}
print(pop_example.pop("age"))
# 22
print(pop_example)
# {'name': 'Alice'}

# popitem() - removes and returns the last inserted key-value pair
popitem_example = {"name": "Alice", "course": "Python"}
print(popitem_example.popitem())
# ('course', 'Python')

# setdefault() - returns a value, or inserts a default when the key is missing
preferences = {"theme": "dark"}
print(preferences.setdefault("language", "English"))
# English
print(preferences)
# {'theme': 'dark', 'language': 'English'}

# update() - adds items or replaces values using another dictionary
update_example = {"name": "Alice"}
update_example.update({"age": 22})
print(update_example)
# {'name': 'Alice', 'age': 22}

# Built-in functions
numbers = {"first": 10, "second": 20, "third": 30}

# len() - returns the number of key-value pairs
print(len(numbers))
# 3

# sorted() - returns a sorted list of keys
print(sorted(numbers))
# ['first', 'second', 'third']

# any() - returns True if at least one key is truthy
print(any(numbers))
# True

# all() - returns True if every key is truthy
print(all(numbers))
# True

# dict() - converts key-value pairs or keyword arguments into a dictionary
print(dict([("language", "Python"), ("level", "beginner")]))
# {'language': 'Python', 'level': 'beginner'}

# Iterating over a dictionary
for key in numbers:
    print(key, numbers[key])

# Nested dictionaries
students = {
    "student1": {"name": "Alice", "score": 90},
    "student2": {"name": "Bob", "score": 85},
}
print(students["student1"]["score"])
# 90
