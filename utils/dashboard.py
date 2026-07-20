import os


class Dashboard:

    @staticmethod
    def clear():
        os.system("cls" if os.name == "nt" else "clear")

    @staticmethod
    def display(
        status,
        mission,
        alerts,
        actions,
        navigation,
        logger,
        stats
    ):

        Dashboard.clear()

        print("=" * 65)
        print("        YAKROVER MULTI-AGENT CONTROL SYSTEM")
        print("=" * 65)

        print("\nROVER INFORMATION")
        print("-" * 65)
        print(f"Rover ID         : Rover_1")
        print(f"Location         : {status['location']}")
        print(f"State            : {status['state']}")
        print(f"Battery          : {status['battery']} %")
        print(f"Temperature      : {status['temperature']} °C")

        print("\nMISSION")
        print("-" * 65)
        print(f"Current Mission  : {mission.get_current_mission()}")
        print(f"Mission Status   : {mission.get_status()}")

        print("\nMONITORING")
        print("-" * 65)
        print(f"Alerts           : {alerts}")

        print("\nMAINTENANCE")
        print("-" * 65)
        print(f"Actions          : {actions}")

        print("\nNAVIGATION")
        print("-" * 65)
        print(f"Last Command     : {navigation}")

        print("\nMISSION STATISTICS")
        print("-" * 65)
        print(f"Total Missions   : {stats.total_missions}")
        print(f"Completed        : {stats.completed}")
        print(f"Failed           : {stats.failed}")
        print(f"Success Rate     : {stats.success_rate()} %")
        print(f"Battery Used     : {stats.battery_used()} %")

        print("\nLATEST EVENTS")
        print("-" * 65)

        logs = logger.get_logs()

        for event in logs[-5:]:
            print(f"[{event['timestamp']}] {event['event']}")

        print("=" * 65)