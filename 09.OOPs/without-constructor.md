# Class Without a Constructor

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
