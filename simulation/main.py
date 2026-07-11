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


mission_info = mission.assign_mission("Warehouse_A")

print("\n========== MISSION ==========")
print(mission_info)

destination = mission.get_current_mission()

print("\nMISSION EXECUTION:")
mission_result = navigation.move(destination)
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

        print("\n========== AUTONOMOUS MAINTENANCE ==========")
        print("LOW BATTERY DETECTED")

        # Save mission only once
        if mission.get_saved_mission() is None:
            mission.pause_mission()

        print(f"Saved Mission: {mission.get_saved_mission()}")

        # Move to Charging Station
        print("\nMoving to Charging Station...")

        navigation_result = navigation.move("ChargingStation")
        print(navigation_result)

        # Wait until rover reaches Charging Station
        while True:

            charging_status = requests.get(
                "http://127.0.0.1:8000/status"
            ).json()

            print("Current Location:",
                charging_status["location"])

            if charging_status["location"] == "ChargingStation":

                print("\nCharging Station reached.")

                print("STEP 1 - Calling recharge API")

                recharge_result = navigation.recharge()

                print("STEP 2 - Recharge completed")
                print(recharge_result)

                break

            time.sleep(2)

        print("STEP 3 - Restoring saved mission")

        destination = mission.get_saved_mission()

        print("Saved Mission:", destination)

        print("STEP 4 - Returning to mission")

        navigation_result = navigation.move(destination)

        print(navigation_result)

        print("STEP 5 - Clearing saved mission")

        mission.resume_mission()

        print("Mission resumed successfully.")

    print("===========================================")

    print("\n========== SYSTEM STATUS ==========")

    print("\n========== MULTI-AGENT SYSTEM ==========")

    print("\nMISSION AGENT")
    print("---------------------------------------")
    print("Current Mission :", mission.get_current_mission())
    print("Mission Status  :", mission.get_status())

    print("\nMONITORING AGENT")
    print("---------------------------------------")
    print("Battery         :", status["battery"], "%")
    print("Temperature     :", status["temperature"], "°C")
    print("Location        :", status["location"])
    print("Rover State     :", status["state"])


    if status["state"] == "MOVING":
        print("Travel Status   : Rover is travelling to destination...")

    elif status["state"] == "INSPECTION":
        print("Travel Status   : Destination reached. Performing inspection...")

    elif status["state"] == "CHARGING":
        print("Travel Status   : Charging battery...")

    elif status["state"] == "IDLE":
        print("Travel Status   : Waiting for next mission.")

    print("\nMAINTENANCE AGENT")
    print("---------------------------------------")
    print("Alerts          :", alerts)
    print("Actions         :", actions)

    print("\nNAVIGATION AGENT")
    print("---------------------------------------")
    print(navigation_result)

    print("\n========================================")

    time.sleep(5)