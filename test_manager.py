from manager.rover_manager import RoverManager

manager = RoverManager()

print("========== ALL ROVERS ==========")

for name, rover in manager.get_all_rovers().items():

    print(name)
    print(rover.get_status())
    print()