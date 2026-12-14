import arcade

from chicken_f import Chicken
import settings as cfg


class MenuWindow(arcade.View):
    def __init__(self):
        super().__init__()

    def on_show_view(self):
        arcade.set_background_color(cfg.BG_COLOUR)

    def on_draw(self):
        self.clear()
        arcade.draw_text(
            'The Escape',
            cfg.SCREEN_WIDTH // 2,
            cfg.SCREEN_HEIGHT // 2 + 50,
            arcade.color.WHITE,
            font_size=40,
            anchor_x='center',
        )

        arcade.draw_text(
            "Click on to continue",
            cfg.SCREEN_WIDTH // 2,
            cfg.SCREEN_HEIGHT // 2 - 20,
            arcade.color.WHITE,
            font_size = 18,
            anchor_x="center",

        )

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            self.start_game()

    def on_mouse_press(self, x, y, button, modifiers):
        self.start_game()

    def start_game(self):
        pass

