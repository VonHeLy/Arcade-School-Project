import subprocess
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent.parent


class GameManager:
    def __init__(self):
        self.processes = {}

    def launch_game(self, game_name, type):
        game_path = (
            PROJECT_DIR
            / "games"
            / game_name
            / ("main.py" if type == "game" else "stat.py")
        )

        if (game_name, type) in self.processes:
            process = self.processes[(game_name, type)]

            if process.poll() is None:
                raise RuntimeError(
                    f"{type} {game_name} is already running."
                )

            del self.processes[(game_name, type)]

        process = subprocess.Popen(
            [sys.executable, str(game_path)],
            cwd=str(game_path.parent)
        )
        self.processes[(game_name, type)] = process
        print(f"{type} {game_name} is rinning.")

        return process
