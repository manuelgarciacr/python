from vehicle import Vehicle

class Car(Vehicle):
    
    # Constructor
    def __init__(self, fuel: str, color: str, brand: str, model: str, gates: int):
        super().__init__(fuel, color, brand, model)
        self.__gates = gates
        self.__isBonnetOpen = False
        
    # Getters
    def getGates(self): return self.__gates
    
    # Setters
    def setGates(self, gates: int): self.__gates = gates
    
    # General methods
    def actionateBonnet(self): 
        self.__isBonnetOpen = not self.__isBonnetOpen

    # Propietary methods
    def __str__(self): 
        return (f"I am a {super().getColor()} car, {super().getFuel()}-powered " +
        f"{super().getBrand()} {super().getModel()} with {self.__gates} doors" +
        f", traveling at a speed of {super().getSpeed()} km/h with the bonnet {'open' if {self.__isBonnetOpen} else 'closed'}.")