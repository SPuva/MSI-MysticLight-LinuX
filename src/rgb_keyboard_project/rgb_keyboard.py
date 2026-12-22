"""Connects all the subfiles to run the program"""

from rgb_keyboard_project.colours import color_list_rgb, random_colour_list
from rgb_keyboard_project.controller import keyboard_set
from rgb_keyboard_project.locate_device import check_compatibility, location_ID_device
from rgb_keyboard_project.permissions import turn_off_permissions, turn_on_permissions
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
    """Connects to the MSI keyboard and adapts the set up for the current
    session based on the parameters added by the user.
    Parameters
    ----------
    colors (list[str]): list of colours
    lighting_mode (int): Style of colours changing
    speed (int): Time it takes to change colour
    brightness (int): intensity of the LED lights
    """

    color_bytes = color_list_rgb(colors)
    loc_path, vid, pid = location_ID_device()
    message = create_message(lighting_mode, speed, brightness, color_bytes)

    keyboard_set(loc_path, message)


def install_permissions() -> None:
    """Creates permissions to avoid needing to use sudo to run the
    program"""
    loc, vid, pid = location_ID_device()
    turn_on_permissions(loc, vid, pid)


def uninstall_permissions() -> None:
    """Deletes the permissions file for the MysticLight keyboard"""
    turn_off_permissions()


def check_compatible() -> None:
    """Checks the compatibility of the keyboard by looking for a compatible device
    if there is  HID_NAME like 'MysticLights' it rejects it immediately. If there is
    a MysticLight keyboard it inspects the PID for compatibility.
    Prints the level of compatibility to the screen to let the user know.
    """
    print(check_compatibility())


def random_colours(n_colors:int, lighting_mode:int, speed:int, brightness:int) -> None:
    """Connects to the MSI keyboard and adapts the set up for the current
        session based on the parameters added by the user.
        Parameters
        ----------
        n_colors (int): number of colours that will used.
        lighting_mode (int): Style of colours changing
        speed (int): Time it takes to change colour
        brightness (int): intensity of the LED lights
        """
    print("here")
    color_bytes = random_colour_list(n_colors)
    loc_path, vid, pid = location_ID_device()
    message = create_message(lighting_mode, speed, brightness, color_bytes)

    keyboard_set(loc_path, message)



# ------------------------------ CODE TESTING -------------------------#
def main() -> None:
    msi_keyboard(colors, lighting_mode, speed, brightness)


if __name__ == "__main__":
    main()
