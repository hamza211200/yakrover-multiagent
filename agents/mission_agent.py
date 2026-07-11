class MissionAgent:

    def __init__(self):

        self.current_mission = None
        self.saved_mission = None
        self.mission_status = "IDLE"

    def assign_mission(self, destination):

        self.current_mission = destination
        self.mission_status = "ACTIVE"

        return {
            "mission": destination,
            "status": self.mission_status
        }

    def get_current_mission(self):

        return self.current_mission

    def get_status(self):

        return self.mission_status

    def pause_mission(self):

        self.saved_mission = self.current_mission
        self.mission_status = "PAUSED"

    def resume_mission(self):

        self.current_mission = self.saved_mission
        self.saved_mission = None
        self.mission_status = "ACTIVE"

    def complete_mission(self):

        self.mission_status = "COMPLETED"

    def get_saved_mission(self):

        return self.saved_mission