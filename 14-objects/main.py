from vehicle import Vehicle
from car import Car
from motorbike import Motorbike
from truck import Truck

vehicle01: Vehicle = Vehicle("diesel", "blue", "kia", "rio")
car01: Car = Car("diesel", "blue", "kia", "rio", 4)
car02: Car = Car("gasoline", "blue", "kia", "rio", 4)
car03: Car = Car("diesel", "blue", "kia", "rio", 2)
car04: Car = Car("diesel", "red", "kia", "rio", 4)
bike01: Motorbike = Motorbike("diesel", "red", "kia", "rio", 4)
truck01: Truck = Truck("diesel", "red", "kia", "rio")

print(str(vehicle01))

# print(car01.color)
print(car01.getColor())

car01.gates = 2
car01.setColor("red")

print(car01.gates, car01.getGates(), car01.getColor())
car01.accelerate()
car01.brake()
print(str(car01))
car02.accelerate()
car02.accelerate()
print(str(car02))
car03.accelerate()
car03.brake()
print(str(car03))
print(str(car04))

car04.actionateBonnet()
print(str(car04))
print(str(bike01))
bike01.accelerate()
print(str(bike01))
print(str(truck01))

"""
I am a blue vehicle, diesel-powered kia rio, traveling at a speed of 0 km/h.
blue
2 4 red
I am a red car, diesel-powered kia rio with 4 doors, traveling at a speed of 2 km/h with the bonnet open.
I am a blue car, gasoline-powered kia rio with 4 doors, traveling at a speed of 10 km/h with the bonnet open.
I am a blue car, diesel-powered kia rio with 2 doors, traveling at a speed of 2 km/h with the bonnet open.
I am a red car, diesel-powered kia rio with 4 doors, traveling at a speed of 0 km/h with the bonnet open.
I am a red car, diesel-powered kia rio with 4 doors, traveling at a speed of 0 km/h with the bonnet open.
I am a red motorbike, diesel-powered kia rio with 4 panniers, traveling at a speed of 0 km/h.
I am a red motorbike, diesel-powered kia rio with 4 panniers, traveling at a speed of 15 km/h.
I am a red truck, diesel-powered kia rio, traveling at a speed of 0.
"""