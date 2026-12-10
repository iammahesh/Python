# Car Class Example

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
