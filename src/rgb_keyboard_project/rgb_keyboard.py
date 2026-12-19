from rgb_keyboard_project.colours import random_colour, color_list_rgb
from rgb_keyboard_project.locate_device import location_ID_device
from rgb_keyboard_project.protocol_message import create_message
from rgb_keyboard_project.controller import keyboard_set

from pathlib import Path

#-------------------Variables to check the program-------------#
color1 = "white"
color2 = "blue"
color3= "pink"
color4 = "green"

colors = (color1, color2, color3, color4)

speed = 1
lighting_mode = 5
brightness = 8


#--------------------------------------------------------------#

def main():
    color_bytes = color_list_rgb(colors)
    loc_path, id_device = location_ID_device()
    message = create_message(lighting_mode, speed, brightness, color_bytes)
    print(loc_path)
    print(id_device)
    print(color_bytes)
    print(len(message))
    print(message.hex(" "))
    keyboard_set(loc_path, message)



if __name__ == "__main__":
    main()   
    






