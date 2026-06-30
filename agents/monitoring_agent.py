class MonitoringAgent:

    def analyze(self, status):

        alerts = []

        battery = status["battery"]
        temperature = status["temperature"]

        if battery < 20:
            alerts.append("LOW_BATTERY")

        if temperature > 40:
            alerts.append("HIGH_TEMPERATURE")

        if not alerts:
            alerts.append("NORMAL")

        return alerts