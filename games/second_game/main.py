import arcade
import json
from pathlib import Path
from pyglet.graphics import Batch

with open(Path(__file__).resolve().parent.parent.parent / "shared" / "settings.json", "r", encoding="utf-8") as file:
    settings = json.load(file)

SCREEN_WIDTH = settings["SCREEN_WIDTH"]
SCREEN_HEIGHT = settings["SCREEN_HEIGHT"]
SCREEN_TITLE = "Пятнашки"

CELL_SIZE = 100
GRID_WIDTH = 4
GRID_HEIGHT = 4

BOARD_WIDTH = CELL_SIZE * GRID_WIDTH
BOARD_HEIGHT = CELL_SIZE * GRID_HEIGHT
BOARD_LEFT = (SCREEN_WIDTH - BOARD_WIDTH) // 2
BOARD_BOTTOM = (SCREEN_HEIGHT - BOARD_HEIGHT) // 2 - 20

BG_COLOR = arcade.types.Color.from_hex_string("#4d556e")
BOARD_COLOR = arcade.types.Color.from_hex_string("#3a4157")
TILE_COLOR = arcade.types.Color.from_hex_string("#6b7694")
EMPTY_COLOR = arcade.types.Color.from_hex_string("#2f3547")
TEXT_COLOR = arcade.color.WHITE


class PuzzleGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.background_color = BG_COLOR
        self.grid = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.batch = Batch()
        self.title_text = arcade.Text("Пятнашки", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 40, TEXT_COLOR, 26, anchor_x="center", bold=True, batch=self.batch)
        self.setup()

    def setup(self):
        value = 1
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                if row == GRID_HEIGHT - 1 and col == GRID_WIDTH - 1:
                    self.grid[row][col] = 0
                else:
                    self.grid[row][col] = value
                    value += 1

    def on_draw(self):
        self.clear()
        arcade.draw_rect_filled(arcade.rect.XYWH(BOARD_LEFT + BOARD_WIDTH // 2, BOARD_BOTTOM + BOARD_HEIGHT // 2, BOARD_WIDTH, BOARD_HEIGHT), BOARD_COLOR)
        
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                value = self.grid[row][col]
                x = BOARD_LEFT + col * CELL_SIZE + CELL_SIZE // 2
                y = BOARD_BOTTOM + BOARD_HEIGHT - row * CELL_SIZE - CELL_SIZE // 2
                color = EMPTY_COLOR if value == 0 else TILE_COLOR
                arcade.draw_rect_filled(arcade.rect.XYWH(x, y, CELL_SIZE - 4, CELL_SIZE - 4), color)

                if value != 0:
                    arcade.draw_text(str(value), x, y, TEXT_COLOR, font_size=CELL_SIZE // 3, anchor_x="center", anchor_y="center", bold=True)

        self.batch.draw()


def main():
    window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    game_view = PuzzleGame()
    window.show_view(game_view)
    arcade.run()


if __name__ == "__main__":
    main()