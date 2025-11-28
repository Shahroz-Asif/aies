class Animal:
    def __init__(self, name, species, habitat, movement):
        self.name = name
        self.species = species
        self.habitat = habitat
        self.movement = movement
    
    def describe(self):
        return (f"{self.name} is a {self.species} that lives in {self.habitat} "
                f"and moves by {self.movement}.")

class Mammal(Animal):
    def __init__(self, name, species, habitat, fur_color, diet="Herbivore or Carnivore"):
        super().__init__(name, species, habitat, movement="walking")
        self.fur_color = fur_color
        self.diet = diet
    
    def describe(self):
        base_desc = super().describe()
        return f"{base_desc} It has {self.fur_color} fur and is a {self.diet}."

class Dog(Mammal):
    def __init__(self, name, breed, fur_color):
        species = f"Canis lupus familiaris ({breed})"
        super().__init__(name, species, habitat="Human homes", fur_color=fur_color, diet="Omnivore")

if __name__ == "__main__":
    print("=== Animal Frame System with Inheritance ===\n")
    
    lion = Animal("Simba", "Panthera leo", "Savanna", "walking")
    print(lion.describe())
    
    elephant = Mammal("Dumbo", "Loxodonta africana", "Forest", "gray", "Herbivore")
    print(elephant.describe())
    
    dog = Dog("Buddy", "Golden Retriever", "golden")
    print(dog.describe())
