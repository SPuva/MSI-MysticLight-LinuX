"""Translates a colour into its hexadecimal form and creates a lis
that will be sent to the firmware."""

import random
from rgb_keyboard_project.constants import MAX_COLOURS


# -------------------Variables------------------------------------#
COLORS = {
    "red": "FF0000",
    "green": "00FF00",
    "blue": "0000FF",
    "yellow": "FFFF00",
    "magenta": "FF00FF",
    "cyan": "00FFFF",
    "white": "FFFFFF",
    "orange": "FF8000",
    "purple": "800080",
    "pink": "FF69B4",
    "off": "000000",
}

HEX_NUMS = [
    "0",
    "1",
    "2",
    "3",
    "4",
    "5",
    "6",
    "7",
    "8",
    "9",
    "A",
    "B",
    "C",
    "D",
    "E",
    "F",
]
# -------------------------------------------------------------------#


def colour_to_rgb(colour: str) -> bytes:
    """This function relates the name of a colour with its
    RGB in hexadecimal conversion.
    Parameters
    ----------
    color (str): name of the color.

    Returns
    -------
    rgb (str): color in hex in bytes.
    """
    colour = colour.lower()
    if colour in COLORS:
        rgb = COLORS[colour]
        rgb = bytes.fromhex(rgb)
    else:
        raise ValueError("Invalid Color")
    return rgb


def random_colour() -> bytes:
    """Creates random colors in RGB binary form
    Returns
    -------
    colour (bytes): Color in RGB binary
    """
    colour = ""
    for _ in range(6):
        colour += random.choice(HEX_NUMS)
    colour = bytes.fromhex(colour)
    return colour


def color_list_rgb(color_list: list[str]) -> list[bytes]:
    """Converts a list of colours in string format into a list of
    colours in byte format or RGB in binary.
    Parameters
    ----------
    color_list (list[str]): list with colours in English

    Returns
    -------
    color_byte_list (list[bytes]): list of colours in RGB byte form
    """
    color_byte_list = []
    for color in color_list:
        color_byte = colour_to_rgb(color)
        color_byte_list.append(color_byte)

    return color_byte_list


def random_colour_list(n_colours: int) -> list[bytes]:
    """This function creates a list of random colours expressed in their
    hexadecimal form in bytes.
    Paramters
    ---------
    n_colours (int): desired number of colours

    Returns
    -------
    colour_byte_list (list[bytes]): list containing the colours in hex form expressed
    in binary.
    """
    if n_colours > MAX_COLOURS or n_colours < 1:
        raise ValueError("The maximum amount of colors is 7")
    colour_byte_list = []
    for _ in range(n_colours):
        color = random_colour()
        colour_byte_list.append(color)
    return colour_byte_list
