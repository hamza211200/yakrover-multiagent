import random
import threading
import time


class YakRover:

    def __init__(self):
        self.battery = 100
        self.location = "Base Station"
        self.state = "IDLE"
        self.busy = False
        self.current_mission = None     

    def get_status(self):

        if self.state != "CHARGING":
            self.battery = max(0, self.battery - random.randint(0, 3))

        return {
            "battery": self.battery,
            "temperature": random.randint(20, 45),
            "location": self.location,
            "state": self.state
        }

    def _travel(self, destination):

        print(f"Rover travelling to {destination}...")

        time.sleep(5)

        self.location = destination
        self.state = "INSPECTION"

        print(f"Rover arrived at {destination}")

    def move(self, destination):
        self.busy = True
        self.current_mission = destination
        self.state = "MOVING"

        self.battery = max(0, self.battery - 10)

        thread = threading.Thread(
            target=self._travel,
            args=(destination,),
            daemon=True
        )

        thread.start()

        return {
            "message": f"Moving to {destination}"
        }

    def recharge(self):

        self.state = "CHARGING"

        time.sleep(2)

        self.battery = 100

        self.state = "IDLE"

        return {
            "message": "Battery Recharged"
        }

    def complete_mission(self):

        self.state = "MISSION_COMPLETED"

        self.busy = False
        self.current_mission = None

        return {
            "message": "Mission Completed"
        }
    
    def ready_for_next_mission(self):
        self.state = "IDLE"

        return {
        "message": "Ready for next mission"
        }