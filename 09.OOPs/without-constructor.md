# Class Without a Constructor

## Definition

A class without a constructor can receive instance attributes after its object is created. This lesson covers dynamic attributes, the empty `pass` class body, and when an `__init__()` initializer gives objects a more reliable structure.

Python permits attributes to be assigned after an object is created, although
this is usually less consistent than using `__init__()`.

```python
class Employee:
    pass

employee = Employee()
employee.name = "Ravi"
employee.salary = 50000

print(employee.name)
print(employee.salary)
```

Prefer a constructor when every object should have the same required fields.



## Trade-off and practice

`pass` creates an empty class body. Python lets the caller attach attributes
later because normal instances can have a dynamic attribute dictionary. This
is useful for quick experiments, but the object has no guarantee that
`name` or `salary` exists, so a typo may remain unnoticed until a later read.

Common mistakes include forgetting one required assignment, assigning a
misspelled attribute, and assuming every instance has the same shape. Add a
second employee without setting `salary`, observe the resulting
`AttributeError`, and then convert the class to use `__init__()`. Use the
constructor when the class has required fields or invariants.
