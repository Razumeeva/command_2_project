import arcade
import settings as cfg

from game import MenuWindow

def main():
    window = arcade.Window(cfg.SCREEN_WIDTH, cfg.SCREEN_HEIGHT, cfg.SCREEN_TITLE)
    menu_window = MenuWindow()
    window.show_view(menu_window)
    arcade.run()


if __name__ == '__main__':
    main()

