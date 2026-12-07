# Inheritance
"""
Inheritance allows a child class to acquire attributes and methods from a
parent class. The child can reuse, extend, or override the parent's behavior.
"""

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        return f"{self.name} is eating."

    def sleep(self):
        return f"{self.name} is sleeping."


# Single inheritance: Dog inherits from Animal
class Dog(Animal):
    def bark(self):
        return "Woof!"


dog = Dog("Buddy")
print(dog.name)
# Buddy
print(dog.eat())
# Buddy is eating.
print(dog.bark())
# Woof!

# Another child class can reuse the same parent
class Cat(Animal):
    def meow(self):
        return "Meow!"


cat = Cat("Milo")
print(cat.sleep())
# Milo is sleeping.
print(cat.meow())
# Meow!

# Method overriding: a child replaces inherited behavior
class Bird(Animal):
    def eat(self):
        return f"{self.name} is eating seeds."


bird = Bird("Tweety")
print(bird.eat())
# Tweety is eating seeds.

# super() calls the parent implementation
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def describe(self):
        return f"Vehicle brand: {self.brand}"


class Car(Vehicle):
    def __init__(self, brand, doors):
        super().__init__(brand)
        self.doors = doors

    def describe(self):
        return f"{super().describe()}, doors: {self.doors}"


car = Car("Toyota", 4)
print(car.describe())
# Vehicle brand: Toyota, doors: 4

# A child class can add new attributes and methods
class ElectricCar(Car):
    def __init__(self, brand, doors, battery_capacity):
        super().__init__(brand, doors)
        self.battery_capacity = battery_capacity

    def charge(self):
        return f"{self.brand} is charging."


electric_car = ElectricCar("Tesla", 4, 75)
print(electric_car.brand, electric_car.battery_capacity)
# Tesla 75
print(electric_car.charge())
# Tesla is charging.

# Multilevel inheritance: Animal -> VehicleAnimal -> WorkingDog
class WorkingAnimal(Animal):
    def work(self):
        return f"{self.name} is working."


class WorkingDog(WorkingAnimal):
    def guide(self):
        return f"{self.name} is guiding."


guide_dog = WorkingDog("Rex")
print(guide_dog.eat())
# Rex is eating.
print(guide_dog.work())
# Rex is working.
print(guide_dog.guide())
# Rex is guiding.

# Hierarchical inheritance: several child classes share one parent
class Manager:
    pass


class Developer(Manager):
    def code(self):
        return "Writing code."


class Designer(Manager):
    def design(self):
        return "Creating designs."


developer = Developer()
designer = Designer()
print(developer.code())
# Writing code.
print(designer.design())
# Creating designs.

# Multiple inheritance: a class can inherit from more than one parent
class Flyer:
    def fly(self):
        return "Flying."


class Swimmer:
    def swim(self):
        return "Swimming."


class Duck(Flyer, Swimmer):
    pass


duck = Duck()
print(duck.fly())
# Flying.
print(duck.swim())
# Swimming.

# isinstance() checks an object's inheritance relationship
print(isinstance(dog, Animal))
# True
print(isinstance(dog, Dog))
# True

# issubclass() checks a class's inheritance relationship
print(issubclass(Dog, Animal))
# True
print(issubclass(Animal, Dog))
# False

# Polymorphism: different child classes can share the same method interface
animals = [Dog("Max"), Cat("Luna"), Bird("Sky")]
for animal in animals:
    print(animal.eat())
# Max is eating.
# Luna is eating.
# Sky is eating seeds.
