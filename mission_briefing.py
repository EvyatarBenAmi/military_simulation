class Agent:
    def __init__(self, codname: str, clearance_level: int):
        self.codname = codname
        self.clearance_level = clearance_level

    def __str__(self):
        return self.codname
    
class Mission:
    def __init__(self, mission_name: str, target: str, assigned_agent: Agent):
        self.mission_name = mission_name
        self.target = target 
        self.assigned_agent = assigned_agent 
    
    def briefing(self):
        print(f"mission name: {self.mission_name}. target: {self.target}. assigned agent: {self.assigned_agent.codname}.")

class MissionManager:
    def __init__(self):
        self.missions = []
    def __str__(self):
        return self.missions

    def add_mission(self, add: Mission):
        self.add = add
        self.missions.append(self.add)
    
    def del_mission(self, delete: Mission):
        self.delete = delete
        self.missions.remove(self.delete)
        
    def brief(self):
        for i in self.missions:
            print(i.target) 

            
