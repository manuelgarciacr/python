from vehicle import Vehicle
from car import Car

vehicle01: Vehicle = Vehicle("diesel", "blue", "kia", "rio")
car01: Car = Car("diesel", 4, "blue", "kia", "rio")
car02: Car = Car("gasoline", 4, "blue", "kia", "rio")
car03: Car = Car("diesel", 2, "blue", "kia", "rio")
car04: Car = Car("diesel", 4, "red", "kia", "rio")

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

"""
blue
2 4 red
I am a red, diesel-powered kia rio with 4 doors, traveling at a speed of 2 km/h.
I am a blue, gasoline-powered kia rio with 4 doors, traveling at a speed of 10 km/h.
I am a blue, diesel-powered kia rio with 2 doors, traveling at a speed of 2 km/h.
I am a red, diesel-powered kia rio with 4 doors, traveling at a speed of 0 km/h.
"""