
# Constructor - __init__()
# A constructor-like initializer initializes an object's attributes when an instance is created. In Python, __init__() performs initialization, while __new__() creates the object.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        
    def display(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


emp1 = Employee("Ravi", 50000)
emp2 = Employee("Sita", 60000)

emp1.display()
emp2.display()



