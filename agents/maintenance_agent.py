class MaintenanceAgent:

    def execute(self, alerts):

        actions = []

        if "LOW_BATTERY" in alerts:
            actions.append("GO_TO_CHARGING_STATION")

        if "HIGH_TEMPERATURE" in alerts:
            actions.append("COOL_DOWN_SYSTEM")

        return actions