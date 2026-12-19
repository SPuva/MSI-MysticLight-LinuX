"""Connects all the subfiles to run the program"""

from rgb_keyboard_project.colours import color_list_rgb
from rgb_keyboard_project.controller import keyboard_set
from rgb_keyboard_project.locate_device import location_ID_device
from rgb_keyboard_project.protocol_message import create_message

# -------------------Variables to check the program-------------#
color1 = "white"
color2 = "blue"
color3 = "pink"
color4 = "green"

colors = (color1, color2, color3, color4)

speed = 1
lighting_mode = 5
brightness = 8


# --------------------------------------------------------------#


def msi_keyboard(
    colors: list[str], lighting_mode: int, speed: int, brightness: int
) -> None:

    color_bytes = color_list_rgb(colors)
    loc_path, vid, pid = location_ID_device()
    message = create_message(lighting_mode, speed, brightness, color_bytes)

    keyboard_set(loc_path, message)


# ------------------------------ CODE TESTING -------------------------#
def main() -> None:
    msi_keyboard(colors, lighting_mode, speed, brightness)


if __name__ == "__main__":
    main()
