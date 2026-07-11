from robot.yakrover import YakRover


class RoverManager:

    def __init__(self):

        self.rovers = {
            "Rover_1": YakRover(),
            "Rover_2": YakRover()
        }

    def get_rover(self, rover_name):

        return self.rovers.get(rover_name)

    def get_all_rovers(self):

        return self.rovers

    def get_available_rovers(self):

        available = []

        for rover_name, rover in self.rovers.items():

            if rover.busy is False:

                available.append(rover_name)

        return available

    def assign_available_rover(self):

        available = self.get_available_rovers()

        if not available:

            return None

        return available[0]