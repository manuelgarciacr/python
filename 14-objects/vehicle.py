class Vehicle:
    
    # Constructor
    def __init__(self, fuel: str, color: str, brand: str, model: str):
        self.__fuel = fuel
        self.__color = color
        self.__brand = brand
        self.__model = model
        self.__speed = 0
        
    # Getters
    def getFuel(self): return self.__fuel
    def getColor(self): return self.__color
    def getBrand(self): return self.__brand
    def getModel(self): return self.__model
    def getSpeed(self): return self.__speed
    
    # Setters
    def setFuel(self, fuel: str): self.__fuel = fuel
    def setColor(self, color: str): self.__color = color
    def setBrand(self, brand: str): self.__brand = brand
    def setModel(self, model: str): self.__model = model
    def setSpeed(self, speed: int): self.__speed = speed
    
    # General methods
    def accelerate(self): self.__speed += 5
    def brake(self): self.__speed -= 3

    # Propietary methods
    def __str__(self): 
        return (f"I am a {self.__color} vehicle, {self.__fuel}-powered " +
        f"{self.__brand} {self.__model}" +
        f", traveling at a speed of {self.__speed} km/h.")