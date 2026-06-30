import random


class YakRover:

    def __init__(self):
        self.battery = 100
        self.location = "Base Station"
        self.state = "IDLE"

    def get_status(self):

        self.battery = max(0, self.battery - random.randint(0, 3))

        return {
            "battery": self.battery,
            "temperature": random.randint(20, 45),
            "location": self.location,
            "state": self.state
        }

    def move(self, destination):
        self.state = "MOVING"
        self.location = destination
        self.battery = max(0, self.battery - 10)
        self.state = "INSPECTION"
        return {
            "message": f"Moving to {destination}"
        }
    def recharge(self):

        self.battery = 100

        return {
            "message": "Battery Recharged"
        }
    
    def complete_mission(self):
        self.state = "MISSION_COMPLETED"
        return {
            "message": "Mission Completed"
        }