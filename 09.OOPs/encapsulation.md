# Encapsulation Example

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
