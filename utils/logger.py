import json
import csv
import os
from datetime import datetime


class Logger:

    def __init__(self):

        self.logs = []

        os.makedirs("logs", exist_ok=True)

    def log(self, message):

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        entry = {
            "timestamp": timestamp,
            "event": message
        }

        self.logs.append(entry)

        print(f"[{timestamp}] {message}")

    def get_logs(self):

        return self.logs

    def export_json(self):

        with open("logs/mission_log.json", "w") as file:

            json.dump(self.logs, file, indent=4)

    def export_csv(self):

        with open(
            "logs/mission_log.csv",
            "w",
            newline=""
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=["timestamp", "event"]
            )

            writer.writeheader()

            writer.writerows(self.logs)