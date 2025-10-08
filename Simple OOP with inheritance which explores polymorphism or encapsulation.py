# Assignment 1: Superhero Class with Inheritance and Encapsulation

class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self._power = power       # Encapsulated attribute
        self.origin = origin

    def show_identity(self):
        print(f"{self.name} is from {self.origin} and has the power of {self._power}.")

    def use_power(self):
        print(f"{self.name} uses {self._power}!")

class FlyingHero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.name} flies at {self.flight_speed} km/h using {self._power}!")

# Activity 2: Polymorphism Challenge

class Car:
    def move(self):
        print("Driving")

class Plane:
    def move(self):
        print("Flying")

class Boat:
    def move(self):
        print("Sailing")

# Demonstration
hero1 = Superhero("Superman", "Super Strength", "Krypton")
hero2 = FlyingHero("Skyblade", "Wind Slash", "Cloud Realm", 800)

hero1.show_identity()
hero1.use_power()

hero2.show_identity()
hero2.use_power()

vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()