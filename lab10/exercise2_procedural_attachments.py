class Animal:
    def __init__(self, name, species, habitat, max_speed_kmh):
        self.name = name
        self.species = species
        self.habitat = habitat
        self.max_speed_kmh = max_speed_kmh
    
    def compute_speed_ms(self):
        return self.max_speed_kmh / 3.6
    
    def describe(self):
        return (f"{self.name} ({self.species}) lives in {self.habitat}. "
                f"Max speed: {self.max_speed_kmh} km/h ({self.compute_speed_ms():.2f} m/s)")

class Cheetah(Animal):
    def __init__(self, name):
        super().__init__(name, "Acinonyx jubatus", "Savanna", max_speed_kmh=120)
    
    def hunting_time(self, distance_meters):
        speed_ms = self.compute_speed_ms()
        return distance_meters / speed_ms

class Sloth(Animal):
    def __init__(self, name):
        super().__init__(name, "Bradypus", "Rainforest", max_speed_kmh=0.24)

if __name__ == "__main__":
    print("=== Procedural Attachments: Speed Computation ===\n")
    
    cheetah = Cheetah("Flash")
    print(cheetah.describe())
    print(f"Time to catch prey 100m away: {cheetah.hunting_time(100):.2f} seconds\n")
    
    sloth = Sloth("Slowpoke")
    print(sloth.describe())
