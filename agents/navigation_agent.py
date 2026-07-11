import requests


class NavigationAgent:

    def move(self, destination):

        response = requests.post(
            f"http://127.0.0.1:8000/move/{destination}"
        )

        return response.json()

    def recharge(self):

        response = requests.post(
            "http://127.0.0.1:8000/recharge"
        )

        return response.json()