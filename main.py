import arcade
from pyglet.graphics import Batch
from arcade.gui import UIGridLayout, UIManager, UIFlatButton, UITextureButton, UILabel, UIInputText, UITextArea, UISlider, UIDropdown, \
    UIMessageBox
from arcade.gui.widgets.layout import UIAnchorLayout, UIBoxLayout
import json
from pathlib import Path


SETTINGS_PATH = "shared/settings.json"

with open(SETTINGS_PATH, "r", encoding="utf-8") as file:
    settings = json.load(file)

SCREEN_WIDTH = settings["SCREEN_WIDTH"]
SCREEN_HEIGHT = settings["SCREEN_HEIGHT"]


class LauncherView(arcade.View):
    def __init__(self):
        super().__init__()
        self.batch = Batch()
        self.background_color = arcade.types.Color.from_hex_string("#4d556e")

        self.manager = UIManager()
        self.manager.enable()

        self.anchor_layout = UIAnchorLayout()
        self.grid_layout = arcade.gui.UIGridLayout(
            column_count=2,
            row_count=2,
            horizontal_spacing=15,
            vertical_spacing=15
        )

        self.setup()

        self.anchor_layout.add(self.grid_layout)
        self.manager.add(self.anchor_layout)

    def setup(self):
        self.button_normal = arcade.load_texture(
            "shared/resources/gui/button_normal.png")
        self.button_hovered = arcade.load_texture(
            "shared/resources/gui/button_hovered.png")
        self.button_pressed = arcade.load_texture(
            "shared/resources/gui/button_pressed.png")
        self.stat_button_normal = arcade.load_texture(
            "shared/resources/gui/stat_button_normal.png")
        self.stat_button_hovered = arcade.load_texture(
            "shared/resources/gui/stat_button_hovered.png")
        self.stat_button_pressed = arcade.load_texture(
            "shared/resources/gui/stat_button_pressed.png")
        self.background = arcade.load_texture(
            "shared/resources/gui/background.png"
        )

        play_button_1 = UITextureButton(
            texture=self.button_normal, texture_hovered=self.button_hovered, texture_pressed=self.button_pressed, scale=1.0)
        play_button_2 = UITextureButton(
            texture=self.button_normal, texture_hovered=self.button_hovered, texture_pressed=self.button_pressed, scale=1.0)
        stat_button_1 = UITextureButton(
            texture=self.stat_button_normal, texture_hovered=self.stat_button_hovered, texture_pressed=self.stat_button_pressed, scale=1.0)
        stat_button_2 = UITextureButton(
            texture=self.stat_button_normal, texture_hovered=self.stat_button_hovered, texture_pressed=self.stat_button_pressed, scale=1.0)

        self.grid_layout.add(play_button_1, column=0, row=0)
        self.grid_layout.add(play_button_2, column=0, row=1)
        self.grid_layout.add(stat_button_1, column=1, row=0)
        self.grid_layout.add(stat_button_2, column=1, row=1)

    def on_draw(self):
        self.clear()
        self.batch.draw()
        self.manager.draw()
        arcade.draw_texture_rect(
            self.background,
            arcade.LBWH(
                0, 0,
                SCREEN_WIDTH,
                SCREEN_HEIGHT
            )
        )


window = arcade.Window(SCREEN_WIDTH, SCREEN_HEIGHT, "Launcher")
launcher_view = LauncherView()
window.show_view(launcher_view)
arcade.run()
