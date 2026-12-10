# Class With a Constructor

## Definition

A constructor initializer sets an object's starting attributes when it is created. This lesson covers `__init__()`, required parameters, instance attributes, validation, and methods that operate on that state.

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



## Syntax

`__init__()` is the initializer called automatically after `Employee(...)`
creates an object. `self.name` and `self.salary` create instance attributes;
the constructor parameters supply the initial values. Required parameters make
missing data fail early, while defaults can represent genuinely optional data.

## Common mistakes and practice

Do not write `name = name` (which only reassigns a local parameter), return a
non-`None` value from `__init__()`, or use a shared mutable default. Add a
`give_raise(amount)` method that rejects negative raises and test it on an
employee. Summary: constructors establish valid initial state, and methods
operate on that state.
