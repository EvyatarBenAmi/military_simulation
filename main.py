from army_inventory import Weapon, Soldier, Unit
from strike_options import StrikeOption

if __name__ == "__main__":

    Weapon1 = Weapon("ozi",20)
    Weapon2 = Weapon("tavor",25)
    soldier1 = Soldier("evyatar", "turay", Weapon1)
    soldier2 = Soldier("ori", "aluf", Weapon2)
    strike1 = StrikeOption("tank", 15)
    unit1 = Unit("8200", soldier1, [soldier1, soldier2],strike1)

    # unit1.briefing()
    # soldier1.report()

# a1 = Agent("momo", 2)
# m1 = Mission("lavi", "eran", a1)
# mis= MissionManager()
# mis.add_mission(m1)
# print(mis.missions) 