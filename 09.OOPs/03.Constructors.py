# Constructors
"""
A constructor initializes an object when it is created.

In Python, __init__() is the initializer method commonly called the
constructor. It runs automatically after an object is created.

The self keyword refers to the current object. It must be the first
parameter of every instance method. Writing self.name stores name on the
current object, so different objects can hold different values.
"""

# A constructor without parameters other than self
class Welcome:
    def __init__(self):
        self.message = "Welcome to Python!"


welcome = Welcome()
print(welcome.message)
# Welcome to Python!


# A constructor with parameters
class Person:
    def __init__(self, name, age):
        # name and age are constructor parameters.
        # self.name and self.age are instance attributes.
        self.name = name
        self.age = age

    def describe(self):
        # self lets the method access this object's attributes.
        return f"{self.name} is {self.age} years old."


person = Person("Alice", 21)
print(person.name, person.age)
# Alice 21
print(person.describe())
# Alice is 21 years old.

# These constructor calls create two different objects with separate data.
alice = Person("Alice", 21)
bob = Person("Bob", 25)
alice.age = 22
print(alice.name, alice.age)
# Alice 22
print(bob.name, bob.age)
# Bob 25

# Constructor parameters can have default values
class Product:
    def __init__(self, name, price=0, in_stock=True):
        self.name = name
        self.price = price
        self.in_stock = in_stock


keyboard = Product("Keyboard", 50)
mouse = Product("Mouse")
print(keyboard.name, keyboard.price, keyboard.in_stock)
# Keyboard 50 True
print(mouse.name, mouse.price, mouse.in_stock)
# Mouse 0 True

# Validate values during initialization
class BankAccount:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self.balance = balance


account = BankAccount("Alice", 100)
print(account.owner, account.balance)
# Alice 100

# Create independent mutable attributes for every object
class ShoppingCart:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add_item(self, item):
        self.items.append(item)


alice_cart = ShoppingCart("Alice")
bob_cart = ShoppingCart("Bob")
alice_cart.add_item("Keyboard")
print(alice_cart.items)
# ['Keyboard']
print(bob_cart.items)
# []

# A constructor can call another method during initialization
class User:
    def __init__(self, username):
        self.username = username
        self.display_name = self.format_display_name()

    def format_display_name(self):
        return self.username.replace("_", " ").title()


user = User("alice_smith")
print(user.display_name)
# Alice Smith

# Inheritance: use super() to call the parent constructor
class Vehicle:
    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors


car = Car("Toyota", 4)
print(car.brand, car.doors)
# Toyota 4

# A child constructor can add its own default values
class ElectricCar(Car):
    def __init__(self, brand, doors, battery_capacity=75):
        super().__init__(brand, doors)
        self.battery_capacity = battery_capacity


electric_car = ElectricCar("Tesla", 4)
print(electric_car.brand, electric_car.doors, electric_car.battery_capacity)
# Tesla 4 75

# A classmethod can act as an alternate constructor
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, date_string):
        year, month, day = map(int, date_string.split("-"))
        return cls(year, month, day)

    def __str__(self):
        return f"{self.year:04d}-{self.month:02d}-{self.day:02d}"


date = Date.from_string("2026-12-07")
print(date)
# 2026-12-07

# __repr__ can provide a developer-friendly representation
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __repr__(self):
        return f"Book(title={self.title!r}, author={self.author!r})"


book = Book("Python Basics", "Alex Smith")
print(repr(book))
# Book(title='Python Basics', author='Alex Smith')
