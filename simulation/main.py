import requests
import time

from agents.monitoring_agent import MonitoringAgent
from agents.maintenance_agent import MaintenanceAgent
from agents.navigation_agent import NavigationAgent
from agents.mission_agent import MissionAgent
from utils.logger import Logger
from utils.statistics import MissionStatistics
from utils.dashboard import Dashboard

stats = MissionStatistics()

logger = Logger()

# Create Agent Objects
monitor = MonitoringAgent()
maintenance = MaintenanceAgent()
navigation = NavigationAgent()
mission = MissionAgent()

# Assign Initial Mission
mission_info = mission.assign_mission("Warehouse_A")
destination = mission.get_current_mission()
status = requests.get(
    "http://127.0.0.1:8000/status/Rover_1"
).json()

stats.mission_started(status["battery"])
print("\n========== MISSION ==========")
print(mission_info)
logger.log(f"Mission assigned: {destination}")

print("\nMISSION EXECUTION:")
mission_result = navigation.move("Rover_1", destination)
print(mission_result)
logger.log(f"Rover started moving to {destination}")

print("=============================\n")

inspection_completed = False

# Continuous Monitoring Loop
while True:

    # Get latest rover telemetry
    status = requests.get(
        "http://127.0.0.1:8000/status/Rover_1"
    ).json()

    # Analyze rover status
    alerts = monitor.analyze(status)

    # Generate maintenance actions
    actions = maintenance.execute(alerts)

    navigation_result = {
        "message": "Mission continues"
    }

    # ==========================
    # AUTONOMOUS MAINTENANCE
    # ==========================
    if "GO_TO_CHARGING_STATION" in actions:

        print("\n========== AUTONOMOUS MAINTENANCE ==========")
        print("LOW BATTERY DETECTED")

        logger.log("Low battery detected")

        if mission.get_saved_mission() is None:
            mission.pause_mission()
            logger.log(
                f"Mission paused: {mission.get_saved_mission()}"
            )

        print(f"Saved Mission: {mission.get_saved_mission()}")

        print("\nMoving to Charging Station...")
        logger.log("Moving to Charging Station")

        navigation_result = navigation.move(
            "Rover_1",
            "ChargingStation"
        )

        print(navigation_result)

        # Wait until rover reaches charging station
        while True:

            charging_status = requests.get(
                "http://127.0.0.1:8000/status/Rover_1"
            ).json()

            print("Current Location:",
                  charging_status["location"])

            if charging_status["location"] == "ChargingStation":

                print("\nCharging Station reached.")
                logger.log("Charging Station reached")

                recharge_result = navigation.recharge(
                    "Rover_1"
                )

                print(recharge_result)
                logger.log("Battery recharged")

                break

            time.sleep(2)

        destination = mission.get_saved_mission()

        print(f"\nReturning to mission: {destination}")
        logger.log(f"Returning to mission: {destination}")

        navigation_result = navigation.move(
            "Rover_1",
            destination
        )

        print(navigation_result)

        mission.resume_mission()

        print("Mission resumed successfully.")
        logger.log("Mission resumed")

    print("===========================================")

    # ==========================
    # SYSTEM STATUS
    # ==========================

    Dashboard.display(
    status,
    mission,
    alerts,
    actions,
    navigation_result,
    logger,
    stats
)

    time.sleep(2)