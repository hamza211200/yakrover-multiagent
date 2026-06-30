from fastapi import FastAPI
from robot.yakrover import YakRover

app = FastAPI()

rover = YakRover()


@app.get("/status")
def status():

    return rover.get_status()


@app.post("/move/{destination}")
def move(destination: str):

    return rover.move(destination)

@app.post("/recharge")
def recharge():

    return rover.recharge()