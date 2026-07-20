class MissionStatistics:

    def __init__(self):

        self.total_missions = 0
        self.completed = 0
        self.failed = 0

        self.initial_battery = None
        self.final_battery = None

    def mission_started(self, battery):

        self.total_missions += 1
        self.initial_battery = battery

    def mission_completed(self, battery):

        self.completed += 1
        self.final_battery = battery

    def mission_failed(self):

        self.failed += 1

    def battery_used(self):

        if self.initial_battery is None:
            return 0

        if self.final_battery is None:
            return 0

        return self.initial_battery - self.final_battery

    def success_rate(self):

        if self.total_missions == 0:
            return 0

        return round(
            self.completed / self.total_missions * 100,
            2
        )

    def display(self):

        print("\n========== MISSION STATISTICS ==========")

        print("Total Missions :", self.total_missions)

        print("Completed      :", self.completed)

        print("Failed         :", self.failed)

        print("Success Rate   :", self.success_rate(), "%")

        print("Battery Used   :", self.battery_used(), "%")

        print("========================================")