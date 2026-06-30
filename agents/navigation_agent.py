import requests


class NavigationAgent:

    def execute(self, destination):

        response = requests.post(
            f"http://127.0.0.1:8000/move/{destination}"
        )

        return response.json()