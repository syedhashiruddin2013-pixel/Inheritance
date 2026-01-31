class Vehicle:
    def __init__(self,name,speed,mileage):
        self.name=name
        self.speed=speed
        self.mileage=mileage

class Bus(Vehicle):
    pass

bus=Bus("school bus",180,12)
print("Vehicle name", bus.name)
print("speed",bus.speed)
print("mileage", bus.mileage)