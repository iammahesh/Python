# Class With a Constructor

An initializer assigns attributes when an object is created:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

employee = Employee("Ravi", 50000)
print(employee.name)
print(employee.salary)
```

This makes every `Employee` object start with a predictable structure.
