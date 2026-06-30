import requests
import time

from agents.monitoring_agent import MonitoringAgent
from agents.maintenance_agent import MaintenanceAgent
from agents.navigation_agent import NavigationAgent
from agents.mission_agent import MissionAgent


# Create Agent Objects


monitor = MonitoringAgent()
maintenance = MaintenanceAgent()
navigation = NavigationAgent()
mission = MissionAgent()


# Assign Initial Mission


mission_info = mission.assign_next_mission()

print("\n========== MISSION ==========")
print(mission_info)

destination = mission.get_current_mission()

print("\nMISSION EXECUTION:")
mission_result = navigation.execute(destination)
print(mission_result)

print("=============================\n")


# Continuous Monitoring Loop


while True:

    # Get latest rover telemetry
    status = requests.get(
        "http://127.0.0.1:8000/status"
    ).json()

    # Analyze rover status
    alerts = monitor.analyze(status)

    # Generate maintenance actions
    actions = maintenance.execute(alerts)

    # By default no new navigation command
    navigation_result = {
        "message": "Mission continues"
    }

    # Execute maintenance action if required
    if "GO_TO_CHARGING_STATION" in actions:

        navigation_result = navigation.execute("ChargingStation")

    print("\n========== SYSTEM STATUS ==========")

    print("\nSTATUS:")
    print(status)

    if status["location"] == mission.get_current_mission():
        print("\nMission Completed!")
        mission.mission_completed()
        next_mission = mission.assign_next_mission()
        
        if next_mission:
            print("\nNEXT MISSION:")
            print(next_mission)

            navigation.execute(mission.get_current_mission())
        else:
            print("\nAll missions completed.")
            break

    print("\nCURRENT MISSION:")
    print(mission.get_current_mission())

    print("\nROVER STATE:")
    print(status["state"])

    print("\nALERTS:")
    print(alerts)

    print("\nACTIONS:")
    print(actions)

    print("\nNAVIGATION:")
    print(navigation_result)

    print("===================================")

    time.sleep(5)