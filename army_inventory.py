from strike_options import StrikeOption 
class Weapon:
    total_weapon = 0
    def __init__(self, name: str, ammo: int):
        self.name = name 
        self.ammo = ammo
        Weapon.total_weapon += 1

    def __str__(self):
        return f"name weapon: {self.name}. sum ammunition: {self.ammo}."
    
class Soldier:
    def __init__(self, name: str, rank: str, weapon: Weapon):
        self.name = name
        self.rank = rank 
        self.weapon = weapon

    def report(self):
        print(f"name soldier: {self.name}. rank: {self.rank}. your weapon: {self.weapon}. ")

class Unit:
    def __init__(self, unit_name: str, commander: Soldier, soldiers: list[Soldier], strike: StrikeOption):
        self.unit_name = unit_name
        self.commander = commander 
        self.soldries = soldiers
        self.strike = strike 
    def briefing(self):
        print(self.unit_name)
        self.commander.report()

