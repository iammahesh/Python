# Car Class Example

## Definitions

A class defines the shared structure and behavior of objects, and an instance is one object created from it. This example covers instance attributes, initialization, methods, and default parameter values.

This example demonstrates a class with instance attributes and methods.

```python
class Car:
    def __init__(self, brand, color, speed=0):
        self.brand = brand
        self.color = color
        self.speed = speed

    def accelerate(self, speed=10):
        self.speed = speed

    def stop(self):
        self.speed = 0

toyota = Car("Toyota", "White")
toyota.accelerate(50)
print(toyota.speed)
toyota.stop()
```



## Methods

`Car` is a class; `toyota` is an instance. `brand`, `color`, and `speed` are
instance attributes initialized by `__init__()`. `accelerate()` and `stop()`
are instance methods that change the same object's `speed`. The default
parameter in `accelerate(speed=10)` is used when no speed is supplied.

The current `accelerate()` assigns a speed rather than adding to it. If the
intended rule is incremental acceleration, use
`self.speed += amount` and validate that the amount is non-negative. Keep the
chosen behavior clear in the method name or documentation.

## Common mistakes and practice

Do not use `Car.speed` for per-car state, forget `self`, or allow a negative
speed without deciding how it should be handled. Add a `describe()` method
that returns the brand, color, and current speed, then create two cars and
verify that stopping one does not stop the other. Summary: initialization
creates state; methods provide controlled state changes.
