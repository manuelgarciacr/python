from vehicle import Vehicle

class Motorbike(Vehicle):
    # Constructor
    def __init__(self, fuel: str, color: str, brand: str, model: str, panniers: int):
        super().__init__(fuel, color, brand, model)
        self.__panniers = panniers
    
    # Getters
    def getPanniers(self): return self.__panniers
    
    # Setters
    def setPanniers(self, panniers: int): self.__panniers = panniers
    
    # General methods
    # Override
    def accelerate(self): super().setSpeed(super().getSpeed() + 15)
    
    # Propietary methods
    def __str__(self) -> str: 
        return (f"I am a {super().getColor()} motorbike, {super().getFuel()}-powered " +
        f"{super().getBrand()} {super().getModel()} with {self.__panniers} panniers" +
        f", traveling at a speed of {super().getSpeed()} km/h.")
