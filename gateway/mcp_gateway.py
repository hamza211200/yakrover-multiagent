from fastapi import FastAPI, HTTPException
from manager.rover_manager import RoverManager

app = FastAPI()

# One manager controls all rovers
manager = RoverManager()


@app.get("/rovers")
def get_all_rovers():

    rovers = {}

    for rover_name, rover in manager.get_all_rovers().items():

        rovers[rover_name] = rover.get_status()

    return rovers


@app.get("/status/{rover_id}")
def status(rover_id: str):

    rover = manager.get_rover(rover_id)

    if rover is None:
        raise HTTPException(status_code=404, detail="Rover not found")

    return rover.get_status()


@app.post("/move/{rover_id}/{destination}")
def move(rover_id: str, destination: str):

    rover = manager.get_rover(rover_id)

    if rover is None:
        raise HTTPException(status_code=404, detail="Rover not found")

    return rover.move(destination)


@app.post("/recharge/{rover_id}")
def recharge(rover_id: str):

    rover = manager.get_rover(rover_id)

    if rover is None:
        raise HTTPException(status_code=404, detail="Rover not found")

    return rover.recharge()

@app.post("/ready/{rover_id}")
def ready(rover_id: str):

    rover = manager.get_rover(rover_id)

    if rover is None:
        raise HTTPException(status_code=404, detail="Rover not found")

    return rover.ready_for_next_mission()