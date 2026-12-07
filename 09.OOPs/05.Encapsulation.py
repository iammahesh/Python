# Encapsulation
"""
Encapsulation combines data and the methods that operate on it inside a
class. It protects an object's internal state by controlling how that data
is accessed and changed.

Python uses naming conventions rather than strict access modifiers:
- public: name
- protected by convention: _name
- private through name mangling: __name
"""

# Public attributes can be accessed and changed directly
class PublicUser:
    def __init__(self, name):
        self.name = name


user = PublicUser("Alice")
print(user.name)
# Alice
user.name = "Bob"
print(user.name)
# Bob

# A leading underscore means "internal use" by convention
class User:
    def __init__(self, username):
        self.username = username
        self._login_count = 0

    def login(self):
        self._login_count += 1

    def get_login_count(self):
        return self._login_count


user = User("alice")
user.login()
user.login()
print(user.get_login_count())
# 2

# A double underscore triggers name mangling for private attributes
class SecureAccount:
    def __init__(self, owner, pin, balance=0):
        self.owner = owner
        self.__pin = pin
        self.__balance = balance

    def verify_pin(self, pin):
        return pin == self.__pin

    def get_balance(self, pin):
        if self.verify_pin(pin):
            return self.__balance
        raise PermissionError("Incorrect PIN")

    def deposit(self, amount, pin):
        if not self.verify_pin(pin):
            raise PermissionError("Incorrect PIN")
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount


account = SecureAccount("Alice", "1234", 100)
print(account.verify_pin("1234"))
# True
print(account.get_balance("1234"))
# 100
account.deposit(50, "1234")
print(account.get_balance("1234"))
# 150

# Direct access to __balance is blocked by name mangling
print(hasattr(account, "__balance"))
# False

# Properties provide controlled access with familiar attribute syntax
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self.__celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero")
        self.__celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32


temperature = Temperature(25)
print(temperature.celsius)
# 25
print(temperature.fahrenheit)
# 77.0
temperature.celsius = 30
print(temperature.fahrenheit)
# 86.0

# Validation protects an object's internal state
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = 0
        self.deposit(balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._validate_amount(amount)
        self._balance += amount

    def withdraw(self, amount):
        self._validate_amount(amount)
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @staticmethod
    def _validate_amount(amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")


bank_account = BankAccount("Alice", 100)
bank_account.deposit(50)
bank_account.withdraw(25)
print(bank_account.balance)
# 125

# Encapsulation keeps callers using a safe public interface
class Counter:
    def __init__(self):
        self.__value = 0

    def increment(self):
        self.__value += 1

    def reset(self):
        self.__value = 0

    @property
    def value(self):
        return self.__value


counter = Counter()
counter.increment()
counter.increment()
print(counter.value)
# 2
counter.reset()
print(counter.value)
# 0

# Summary:
# public data       -> accessible directly
# _internal_data    -> protected by convention
# __private_data    -> name-mangled and accessed through methods/properties
