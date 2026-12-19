"""Translates a colour into its hexadecimal form""" 
import random

# -------------------Variables------------------------------------#
COLORS = {
    "red":     "FF0000",
    "green":   "00FF00",
    "blue":    "0000FF",
    "yellow":  "FFFF00",
    "magenta": "FF00FF",
    "cyan":    "00FFFF",
    "white":   "FFFFFF",
    "orange":  "FF8000",
    "purple":  "800080",
    "pink":    "FF69B4",
    "off":     "000000",
}

HEX_NUMS = ['1','2','3','4','5','6','7','8','9','A','B','C','D','E','F']
#-------------------------------------------------------------------#

def color_to_hex(color:str) -> bytes:
    """This function relates the name of a colour with its
    RGB in hexadecimal conversion.
    Parameters
    ----------
    color (str): name of the color.

    Returnsfrom pathlib import Path 
    --------
    rgb (str): color in hex.
    """

    if color.lower() in COLORS:
        rgb = COLORS[color]
        rgb = bytes.fromhex(rgb)    
    else:
        raise ValueError("Invalid Color")
    return rgb


def random_color() -> bytes:
    color = str()
    for i in range(6):
        color = color + random.choice(HEX_NUMS)
    color = bytes.fromhex(color)    
    return color




                

