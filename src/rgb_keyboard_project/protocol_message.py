"""Build the message that will be sent to the firmware"""

#------------------------- Variables-------------------------#
MAX_SPEED = 2
MAX_BRIGHTNESS = 10
MAX_COLOURS = 7
MAX_MODE = 6
#-------------------------------------------------------------#

def create_message(lighting_mode:int, speed:int, brightness:int, colours: list[bytes]) ->bytearray:
    report = bytearray(64)
    report[0] = 2
    report[2] = lighting_mode
    report[3] = speed
    report[4] = brightness
    report[5] = len(colours)

    count = 6
    for color in colours:
        report[count: count+3] = color
        count += 3
    return report    



