"""Translates a colour into its hexadecimal form""" 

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
#-------------------------------------------------------------------#

def color_to_hex(color:str) -> str:
    """This function relates the name of a colour with its
    RGB in hexadecimal conversion.
    Parameters
    ----------
    color (str): name of the color.

    Returnsfrom pathlib import Path 
    --------
    rgb (str): color in hex.
    """
    
    if color in COLORS:
        rgb = COLORS[color]
    else:
        raise ValueError("Invalid Color")
    return rgb

                

