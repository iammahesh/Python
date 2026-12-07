# Variables and Methods in Classes
"""
Classes can contain different kinds of variables and methods.

Variables:
- Instance variables belong to one object.
- Class variables are shared by all objects of a class.

Methods:
- Instance methods receive self and work with object data.
- Class methods receive cls and work with class data.
- Static methods receive neither self nor cls.
"""


class Employee:
    # Class variable: shared by every Employee object
    company = "Tech Corp"
    employee_count = 0

    def __init__(self, name, role, salary):
        # Instance variables: unique to each Employee object
        self.name = name
        self.role = role
        self.salary = salary
        Employee.employee_count += 1

    # Instance method: receives self and accesses instance variables
    def describe(self):
        return f"{self.name} is a {self.role} earning ${self.salary}."

    def give_raise(self, amount):
        self.salary += amount

    # Class method: receives cls and accesses class variables
    @classmethod
    def get_employee_count(cls):
        return cls.employee_count

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method: related to the class but needs no object or class data
    @staticmethod
    def is_valid_salary(salary):
        return salary >= 0


# Create two objects with different instance variables
alice = Employee("Alice", "Developer", 80000)
bob = Employee("Bob", "Designer", 70000)

print(alice.name, alice.role, alice.salary)
# Alice Developer 80000
print(bob.name, bob.role, bob.salary)
# Bob Designer 70000

# Instance methods operate on one object
print(alice.describe())
# Alice is a Developer earning $80000.
alice.give_raise(5000)
print(alice.salary)
# 85000
print(bob.salary)
# 70000

# Class variables are available through the class or an object
print(Employee.company)
# Tech Corp
print(alice.company)
# Tech Corp
print(Employee.get_employee_count())
# 2

# Changing a class variable through a class method affects shared lookup
Employee.change_company("Open Tech")
print(alice.company)
# Open Tech
print(bob.company)
# Open Tech

# An instance can override a class variable for itself
alice.company = "Alice Consulting"
print(alice.company)
# Alice Consulting
print(bob.company)
# Open Tech
print(Employee.company)
# Open Tech

# Static methods can be called through the class
print(Employee.is_valid_salary(50000))
# True
print(Employee.is_valid_salary(-1))
# False

# Static methods can also be called through an object
print(bob.is_valid_salary(1000))
# True

# Class methods can create objects as alternate constructors
class Product:
    tax_rate = 0.10

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_tax(self):
        return self.price * (1 + Product.tax_rate)

    @classmethod
    def from_string(cls, value):
        name, price = value.split(",")
        return cls(name, float(price))

    @staticmethod
    def is_valid_price(price):
        return price >= 0


product = Product.from_string("Keyboard,50")
print(product.name, product.price)
# Keyboard 50.0
print(product.price_with_tax())
# 55.00000000000001
print(Product.is_valid_price(product.price))
# True

# Summary:
# instance_variable -> self.variable
# class_variable    -> Class.variable or self.variable
# instance_method   -> def method(self)
# class_method      -> @classmethod / def method(cls)
# static_method     -> @staticmethod / def method(...)
