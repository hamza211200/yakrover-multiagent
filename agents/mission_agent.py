class MissionAgent:

    def __init__(self):

        self.missions = [
            "Warehouse_A",
            "Warehouse_B",
            "Warehouse_C"
        ]

        self.current_mission = None

    def assign_next_mission(self):

        if len(self.missions) == 0:

            return None

        self.current_mission = self.missions.pop(0)

        return {
            "mission": self.current_mission,
            "status": "MISSION_ASSIGNED"
        }

    def get_current_mission(self):

        return self.current_mission

    def mission_completed(self):

        self.current_mission = None