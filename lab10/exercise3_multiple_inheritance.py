class Vehicle:
    def __init__(self, name, land_speed_kmh):
        self.name = name
        self.land_speed_kmh = land_speed_kmh
    
    def travel_on_land(self):
        return f"{self.name} travels on land at {self.land_speed_kmh} km/h"

class Boat:
    def __init__(self, name, water_speed_kmh):
        self.name = name
        self.water_speed_kmh = water_speed_kmh
    
    def travel_on_water(self):
        return f"{self.name} travels on water at {self.water_speed_kmh} km/h"

class AmphibiousVehicle(Vehicle, Boat):
    def __init__(self, name, land_speed_kmh, water_speed_kmh, capacity):
        Vehicle.__init__(self, name, land_speed_kmh)
        Boat.__init__(self, name, water_speed_kmh)
        self.capacity = capacity
    
    def describe(self):
        return (f"{self.name} is an amphibious vehicle with capacity for {self.capacity} people.\n"
                f"{self.travel_on_land()}\n"
                f"{self.travel_on_water()}")

if __name__ == "__main__":
    print("=== Multiple Inheritance: Amphibious Vehicle ===\n")
    
    car = Vehicle("Sedan", 120)
    print(car.travel_on_land())
    
    boat = Boat("Speedboat", 80)
    print(boat.travel_on_water())
    
    print()
    amphibious = AmphibiousVehicle("LARC-V", 50, 15, 20)
    print(amphibious.describe())
