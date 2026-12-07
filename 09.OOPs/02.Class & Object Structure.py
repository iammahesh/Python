# Class and Object Structure
"""
A class is a blueprint for creating objects.

Typical class structure:
1. class declaration
2. class attributes
3. __init__() constructor
4. instance attributes
5. instance methods

An object is an instance of a class with its own state and behavior.
"""


class Student:
    # Class attribute: shared by every Student object
    school = "Python Academy"

    # Constructor: runs when a new object is created
    def __init__(self, name, age, subjects):
        # Instance attributes: unique to each object
        self.name = name
        self.age = age
        self.subjects = subjects
        self.scores = {}

    # Instance method: reads object state
    def introduce(self):
        return f"{self.name} is {self.age} years old."

    # Instance method: changes object state
    def add_score(self, subject, score):
        self.scores[subject] = score

    # Instance method: calculates a value from object state
    def average_score(self):
        if not self.scores:
            return 0
        return sum(self.scores.values()) / len(self.scores)

    # Instance method: returns a readable representation
    def __str__(self):
        return f"Student(name={self.name!r}, age={self.age})"


# Creating objects from the class
alice = Student("Alice", 20, ["Python", "Math"])
bob = Student("Bob", 22, ["Python", "Science"])

print(alice)
# Student(name='Alice', age=20)
print(bob)
# Student(name='Bob', age=22)

# Accessing instance attributes
print(alice.name)
# Alice
print(alice.subjects)
# ['Python', 'Math']

# Accessing a shared class attribute
print(alice.school)
# Python Academy
print(bob.school)
# Python Academy
print(Student.school)
# Python Academy

# Calling instance methods
print(alice.introduce())
# Alice is 20 years old.

alice.add_score("Python", 95)
alice.add_score("Math", 88)
print(alice.scores)
# {'Python': 95, 'Math': 88}
print(alice.average_score())
# 91.5

# Each object has independent instance data
bob.add_score("Python", 82)
print(alice.scores)
# {'Python': 95, 'Math': 88}
print(bob.scores)
# {'Python': 82}

# Attributes can be updated after object creation
alice.age = 21
print(alice.age)
# 21

# The __dict__ attribute shows an object's instance attributes
print(alice.__dict__)

# type() returns the object's class
print(type(alice) is Student)
# True

# isinstance() checks whether an object belongs to a class
print(isinstance(alice, Student))
# True

# A class can have a class method for class-level behavior
class Course:
    total_courses = 0

    def __init__(self, name):
        self.name = name
        Course.total_courses += 1

    @classmethod
    def number_of_courses(cls):
        return cls.total_courses


python_course = Course("Python")
data_course = Course("Data Science")
print(python_course.name)
# Python
print(Course.number_of_courses())
# 2

# A static method belongs to the class but does not use object state
class Score:
    @staticmethod
    def is_valid(value):
        return 0 <= value <= 100


print(Score.is_valid(85))
# True
print(Score.is_valid(120))
# False
