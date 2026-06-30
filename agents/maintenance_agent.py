class MaintenanceAgent:

    def execute(self, alerts):

        actions = []

        for alert in alerts:

            if alert == "LOW_BATTERY":

                actions.append(
                    "GO_TO_CHARGING_STATION"
                )

            elif alert == "HIGH_TEMPERATURE":

                actions.append(
                    "COOL_DOWN_SYSTEM"
                )

        return actions