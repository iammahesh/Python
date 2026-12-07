# Polymorphism
"""
Polymorphism means "many forms". Different objects can respond to the same
method name in different ways.

Common forms of polymorphism in Python include:
- Method overriding through inheritance
- Duck typing
- Operator overloading
"""

# Method overriding: child classes provide their own implementation
class Animal:
    def speak(self):
        return "The animal makes a sound."


class Dog(Animal):
    def speak(self):
        return "Woof!"


class Cat(Animal):
    def speak(self):
        return "Meow!"


animals = [Dog(), Cat(), Animal()]
for animal in animals:
    print(animal.speak())
# Woof!
# Meow!
# The animal makes a sound.

# One function can work with different object types
def make_animal_speak(animal):
    return animal.speak()


print(make_animal_speak(Dog()))
# Woof!
print(make_animal_speak(Cat()))
# Meow!

# Duck typing: objects do not need the same parent class
class Robot:
    def speak(self):
        return "Beep boop!"


class Parrot:
    def speak(self):
        return "Hello!"


speakers = [Dog(), Robot(), Parrot()]
for speaker in speakers:
    print(speaker.speak())
# Woof!
# Beep boop!
# Hello!

# Duck typing focuses on behavior, not the object's exact type
def announce(speaker):
    print(f"Announcement: {speaker.speak()}")


announce(Robot())
# Announcement: Beep boop!
announce(Parrot())
# Announcement: Hello!

# Duck typing with a shared method name on unrelated classes
class EmailNotification:
    def send(self, message):
        return f"Email sent: {message}"


class SMSNotification:
    def send(self, message):
        return f"SMS sent: {message}"


def notify(service, message):
    return service.send(message)


print(notify(EmailNotification(), "Your order shipped."))
# Email sent: Your order shipped.
print(notify(SMSNotification(), "Your order shipped."))
# SMS sent: Your order shipped.

# Polymorphism with a common interface
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius**2


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


def print_area(shape):
    print(f"Area: {shape.area()}")


print_area(Circle(2))
# Area: 12.56636
print_area(Rectangle(4, 5))
# Area: 20

# Operator overloading: define how operators work with custom objects
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)

    def __str__(self):
        return f"${self.amount:.2f}"


total = Money(25) + Money(15)
print(total)
# $40.00

# __len__ allows an object to work with the built-in len() function
class Playlist:
    def __init__(self, songs):
        self.songs = songs

    def __len__(self):
        return len(self.songs)


playlist = Playlist(["Song A", "Song B", "Song C"])
print(len(playlist))
# 3

# Summary:
# method overriding -> child classes change inherited behavior
# duck typing       -> an object is accepted if it supports the needed method
# operator overload -> custom objects define behavior for operators
