# OOP Fundamentals
"""
Object-oriented programming (OOP) organizes a program around objects.

An object contains:
- Attributes: data stored on the object.
- Methods: functions that operate on the object.

A class is a blueprint used to create objects.
"""

# A basic class
class Dog:
    def bark(self):
        return "Woof!"


# Create an object from the class
dog = Dog()
print(dog.bark())
# Woof!

# __init__() initializes object attributes
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        return f"My name is {self.name} and I am {self.age} years old."


person = Person("Alice", 21)
print(person.name)
# Alice
print(person.age)
# 21
print(person.introduce())
# My name is Alice and I am 21 years old.

# self refers to the current object
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


rectangle = Rectangle(8, 5)
print(rectangle.area())
# 40
print(rectangle.perimeter())
# 26

# Each object has its own instance attributes
first_person = Person("Alice", 21)
second_person = Person("Bob", 25)
first_person.age = 22
print(first_person.age)
# 22
print(second_person.age)
# 25

# Objects can be changed after they are created
rectangle.width = 10
print(rectangle.area())
# 80

# Class attributes are shared by objects of the class
class Employee:
    company = "Tech Corp"

    def __init__(self, name, role):
        self.name = name
        self.role = role

    def describe(self):
        return f"{self.name} is a {self.role} at {self.company}."


developer = Employee("Alice", "Developer")
designer = Employee("Bob", "Designer")
print(developer.describe())
# Alice is a Developer at Tech Corp.
print(designer.describe())
# Bob is a Designer at Tech Corp.

# Change a class attribute for all objects that do not override it
Employee.company = "Open Tech"
print(developer.company)
# Open Tech
print(designer.company)
# Open Tech

# A method can update an object's state
class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def reset(self):
        self.value = 0


counter = Counter()
counter.increment()
counter.increment()
print(counter.value)
# 2
counter.reset()
print(counter.value)
# 0

# Inheritance lets a child class reuse a parent class
class Animal:
    def eat(self):
        return "The animal is eating."


class Cat(Animal):
    def meow(self):
        return "Meow!"


cat = Cat()
print(cat.eat())
# The animal is eating.
print(cat.meow())
# Meow!

# Method overriding lets a child provide specialized behavior
class Bird(Animal):
    def eat(self):
        return "The bird is eating seeds."


bird = Bird()
print(bird.eat())
# The bird is eating seeds.

# __str__() controls how an object is displayed
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"


book = Book("Python Basics", "Alex Smith")
print(book)
# Python Basics by Alex Smith
