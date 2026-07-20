import requests

class NavigationAgent:

    def move(self, rover_id, destination):

        response = requests.post(
            f"http://127.0.0.1:8000/move/{rover_id}/{destination}"
        )

        return response.json()

    def recharge(self, rover_id):

        response = requests.post(
            f"http://127.0.0.1:8000/recharge/{rover_id}"
        )

        return response.json()
    
    def ready(self, rover_id):

        response = requests.post(
            f"http://127.0.0.1:8000/ready/{rover_id}"
        )

        return response.json()