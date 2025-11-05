
class StrikeOption:
    def __init__(self, name: str, ammo: int):
        self.name =name 
        self.ammo = ammo 

    def strike(self):
        pass

class Tank(StrikeOption):
    def strike(self):
        print(f"name: {self.name}. ammo: {self.ammo}.")

class Drone(StrikeOption):
    def strike(self):
        print(f"name: {self.name}. ammo: {self.ammo}.")

