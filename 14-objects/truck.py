from vehicle import Vehicle

class Truck(Vehicle):
    # Constructor
    def __init__(self, fuel: str, color: str, brand: str, model: str):
        super().__init__(fuel, color, brand, model)
         
    # Propietary methods
    def __str__(self): 
        return (f"I am a {super().getColor()} truck, {super().getFuel()}-powered " +
            f"{super().getBrand()} {super().getModel()}" +
            f", traveling at a speed of {super().getSpeed()}.")