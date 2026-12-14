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
        level = GameView()
        level.setup()
        self.window.show_view(level)


class GameView(arcade.View):

    def __init__(self):
        super().__init__()
        self.health = 10
        self.max_health = 10
        self.time_now = 0.0
        self.player_list = None

    def setup(self):
        arcade.set_background_color(arcade.color.AMAZON)

        self.health = self.max_health
        self.time_now = 00.0

        # Здесь инициализируются списки спрайтов, враги

    def on_update(self, delta_time):
        self.time_now += delta_time


        if self.health <= 0:
            self.health = 0
            # Игрок погиб — переключаем на экран поражения

    def on_draw(self):
        self.clear()

        # Отрисовка игровых объектов

        minutes = int(self.time_now) // 60
        seconds = int(self.time_now) % 60
        timer_text = f"Время: {minutes:02d}:{seconds:02d}"
        arcade.draw_text(
            timer_text,
            cfg.SCREEN_WIDTH - 20,
            cfg.SCREEN_HEIGHT - 40,
            arcade.color.WHITE,
            font_size=20,
            anchor_x="right",
        )
        arcade.draw_text(
            f"HP: {self.health}/{self.max_health}",
            20,
            cfg.SCREEN_HEIGHT - 40,
            arcade.color.WHITE,
            font_size=20,
        )

        bar_width = 200
        health_ratio = self.health / self.max_health

        arcade.draw_lrbt_rectangle_filled(
            20, 20 + bar_width, cfg.SCREEN_HEIGHT - 70, cfg.SCREEN_HEIGHT - 50, arcade.color.RED
        )
        if health_ratio > 0:
            arcade.draw_lrbt_rectangle_filled(
                20,
                20 + (bar_width * health_ratio),
                cfg.SCREEN_HEIGHT - 70,
                cfg.SCREEN_HEIGHT - 50,
                arcade.color.GREEN,
            )

# Данный метод предназначен для проверки работы системы здоровья и перезапуска. Кнопка "R" перезапускает партию, кнопка "H" уменьшает здоровье на 1.
# В дальнейшем данный метод будет изменен с учетом противника
    def on_key_press(self, key, modifiers):
        if key == arcade.key.H:
            self.health -= 1
        elif key == arcade.key.R:
            self.setup()
