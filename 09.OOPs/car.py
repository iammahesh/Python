class Car:
    def __init__(self, brand, color, speed = 0):
        self.brand = brand
        self.color = color
        self.speed = speed
        
    def start(self):
        print(f"{self.brand} car stared!")
        print(f"Current speed: {toyotaWhite.speed} km/h")
        
    def accelerate(self, speed = 10):
        self.speed = speed
    
    def stop(self):
        self.speed = 0
        print(f"{self.brand} Car stopped!")
        print(f"Current speed: {toyotaWhite.speed} km/h")
        
    
toyotaWhite = Car('Toyota', 'White')
toyotaRed = Car('Toyota', 'Red')

toyotaWhite.start()
toyotaWhite.accelerate()
print(f"Current speed: {toyotaWhite.speed} km/h")
toyotaWhite.accelerate(50)
print(f"Current speed: {toyotaWhite.speed} km/h")
toyotaWhite.accelerate(90)
print(f"Current speed: {toyotaWhite.speed} km/h")
toyotaWhite.stop()


