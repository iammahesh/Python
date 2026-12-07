# Encapsulation is about protecting data inside a class.

# It means keeping data (properties) and methods together in a class, while controlling how the data can be accessed from outside the class.

# This prevents accidental changes to your data and hides the internal details of how your class works.

class Person:
    def __init__(self, name, age, email):
        self.name = name     # public attribute
        self.__age = age     # Private property
    
person = Person("Mahesh", 28, "test@gmail.com")

# person.name
# person.__age
        
    
# class BankAccount:
#     def __init__(self, account_holder, balance):
#         self.account_holder = account_holder
#         self.__balance = balance
        
#     @staticmethod
#     def validateAmount(amount):
#         # 1. Check/Validate the values first
#         if not isinstance(amount, (int, float)):
#             raise TypeError("Amount must be a number")

#         elif amount <= 0:
#             raise ValueError("Amount must be greater than zero")

#         return True
        
#     def deposit(self, amount):
#         if BankAccount.validateAmount(amount):
#             self.__balance += amount
#             print("Deposit successful")
#             return
        
#     def withdraw(self, amount):
#         if BankAccount.validateAmount(amount):
#             if amount > self.__balance:
#                 print("Insufficient balance")
#                 return
            
#             self.__balance -= amount
#             print("Withdrawal successful")
#             return
        
#     def display_balance(self):
#         print(f"Balance: ₹{self.__balance}")
        
# account = BankAccount("Ravi", 10000)

# account.display_balance()
# account.deposit(2000)
# account.withdraw(3000)
# account.display_balance()




class Animal:
    def __init__(self, name):
        self.name = name

    def eating(self, food):
        self.food = food
        print(f"{self.name} is eating {self.food}")

    def sound(self, sound):
        self.sound = sound
        print(f"{self.name} makes {self.sound} sound")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        print(f"{self.name} says Woof Woof!")


dog = Dog("Tommy", "Labrador")

dog.eating("Chicken")
dog.sound("Barking")
dog.bark()

print(dog.name)
print(dog.breed)
        
   
class Calculator:
    def add(self, *args):
        print(args)
        return sum(args)

calc = Calculator()

print(calc.add(40))
print(calc.add(30, 40))
print(calc.add(10, 20, 30, 40))


class User:
    def display(self, **kwargs):
        print(kwargs)
        for key, value in kwargs.items():
            print(f"{key}: {value}")


user = User()
# user.display(name="Mahesh")
# user.display(name="Mahesh", age=36)
user.display(name="Mahesh", age=36, city="Hyderabad")
        




    