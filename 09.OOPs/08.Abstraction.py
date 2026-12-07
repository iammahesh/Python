# Abstraction
"""
Abstraction hides complex implementation details and exposes only the
essential interface needed by the user.

In Python, abstract base classes (ABCs) define methods that child classes
must implement.
"""

from abc import ABC, abstractmethod
import math


# An abstract class defines an interface
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the shape's area."""

    @abstractmethod
    def perimeter(self):
        """Return the shape's perimeter."""

    def describe(self):
        return f"Area: {self.area()}, Perimeter: {self.perimeter()}"


# Concrete classes implement every abstract method
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


circle = Circle(2)
rectangle = Rectangle(4, 5)
print(circle.area())
# 12.566370614359172
print(rectangle.area())
# 20
print(rectangle.describe())
# Area: 20, Perimeter: 18

# The caller uses the common interface without knowing implementation details
def print_shape_details(shape):
    print(shape.describe())


print_shape_details(circle)
print_shape_details(rectangle)

# An abstract class cannot be instantiated directly:
# shape = Shape()  # TypeError

# Practical example: payment abstraction
class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        """Process a payment."""

    def receipt(self, amount):
        return f"Receipt created for ${amount:.2f}."


class CardPayment(Payment):
    def pay(self, amount):
        return f"Paid ${amount:.2f} by card."


class CashPayment(Payment):
    def pay(self, amount):
        return f"Paid ${amount:.2f} in cash."


payments = [CardPayment(), CashPayment()]
for payment in payments:
    print(payment.pay(50))
    print(payment.receipt(50))
# Paid $50.00 by card.
# Receipt created for $50.00.
# Paid $50.00 in cash.
# Receipt created for $50.00.

# Practical example: a common notification interface
class Notification(ABC):
    @abstractmethod
    def send(self, message):
        """Send a notification."""


class EmailNotification(Notification):
    def send(self, message):
        return f"Email sent: {message}"


class SMSNotification(Notification):
    def send(self, message):
        return f"SMS sent: {message}"


def notify_user(notification, message):
    # This function depends on the interface, not a concrete implementation.
    return notification.send(message)


print(notify_user(EmailNotification(), "Your order shipped."))
# Email sent: Your order shipped.
print(notify_user(SMSNotification(), "Your order shipped."))
# SMS sent: Your order shipped.

# Abstract properties can require data as well as behavior
class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @property
    @abstractmethod
    def monthly_cost(self):
        """Return the employee's monthly cost."""


class SalariedEmployee(Employee):
    def __init__(self, name, annual_salary):
        super().__init__(name)
        self.annual_salary = annual_salary

    @property
    def monthly_cost(self):
        return self.annual_salary / 12


class HourlyEmployee(Employee):
    def __init__(self, name, hourly_rate, hours):
        super().__init__(name)
        self.hourly_rate = hourly_rate
        self.hours = hours

    @property
    def monthly_cost(self):
        return self.hourly_rate * self.hours


employees = [
    SalariedEmployee("Alice", 72000),
    HourlyEmployee("Bob", 25, 160),
]
for employee in employees:
    print(employee.name, employee.monthly_cost)
# Alice 6000.0
# Bob 4000

# Summary:
# abstract class -> defines a common interface
# abstract method -> must be implemented by child classes
# concrete class -> provides the implementation
# abstraction    -> caller uses behavior without managing internal details
