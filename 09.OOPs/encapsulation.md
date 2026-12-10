# Encapsulation Example

## Definition

Encapsulation keeps an object's data and operations together while exposing a controlled interface. This example covers name mangling, validation, and methods or properties that protect a bank account's balance.

Encapsulation keeps data and its operations together and exposes a controlled
interface.

```python
class Person:
    def __init__(self, name, age, email):
        self.name = name
        self.__age = age
        self.email = email

person = Person("Mahesh", 28, "test@example.com")
print(person.name)
```

The double underscore makes `__age` private-style through name mangling. In
larger classes, expose controlled operations with methods or properties.



## Validating a bank account

The source example validates amounts before changing a private balance:

```python
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    @staticmethod
    def validate_amount(amount):
        if not isinstance(amount, (int, float)):
            raise TypeError("Amount must be a number")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

    def deposit(self, amount):
        self.validate_amount(amount)
        self.__balance += amount
```

The same source file also demonstrates `*args` for flexible calculator inputs
and `**kwargs` for displaying flexible user properties.

## Definitions and method syntax

The `Person` example has public `name` and `email` attributes and a
name-mangled `__age`. The `BankAccount` example uses a static validation
method because validation needs neither the account instance nor class state;
`deposit()` then changes the private balance only after validation succeeds.
`*args` collects extra positional arguments as a tuple, while `**kwargs`
collects extra keyword arguments as a dictionary.

Prefer a property when callers should read a value with `account.balance`, and
prefer a method when an operation has an action or may fail. For monetary code,
also decide whether `float` precision is suitable; `Decimal` is often safer.

## Common mistakes and practice

Do not call a validator but ignore its exception, mutate `__balance` directly
from unrelated code, or assume a double underscore prevents deliberate access.
Add a read-only balance property and a validated `withdraw()` method. Then
write calls with a string, zero, and a valid amount and identify the expected
`TypeError` or `ValueError` for each.
