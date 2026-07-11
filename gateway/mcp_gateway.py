from fastapi import FastAPI
from manager.rover_manager import RoverManager

app = FastAPI()

manager = RoverManager()

selected_rover = manager.assign_available_rover()

rover = manager.get_rover(selected_rover)

@app.get("/status")
def status():

    return rover.get_status()


@app.post("/move/{destination}")
def move(destination: str):

    return rover.move(destination)

@app.post("/recharge")
def recharge():

    return rover.recharge()