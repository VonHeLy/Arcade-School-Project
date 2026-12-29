import arcade
from pathlib import Path
import json

with open(Path(__file__).resolve().parent.parent.parent / "shared" / "settings.json", "r", encoding="utf-8") as file:
    settings = json.load(file)


SCREEN_WIDTH = settings["SCREEN_WIDTH"]
SCREEN_HEIGHT = settings["SCREEN_HEIGHT"]


class GameWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title)


window = GameWindow(SCREEN_WIDTH, SCREEN_HEIGHT, "Second Game")
arcade.run()
