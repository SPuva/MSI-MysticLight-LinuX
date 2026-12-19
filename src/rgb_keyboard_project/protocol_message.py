"""Build the message that will be sent to the firmware"""

#------------------------- Variables-------------------------#
MAX_SPEED = 2
MAX_BRIGHTNESS = 10
MAX_COLOURS = 7
MAX_MODE = 6
#-------------------------------------------------------------#

def create_message(lighting_mode:int, speed:int, brightness:int,
                    colours: list[bytes]) ->bytearray:
    """Receives the intructions and creates a message in bytearray to
    communicate with the firmware
    Parameters
    ----------
    lighting_mode (int) : style of lighting (0-6)
    speed (int): how fast the colours change (0-2)
    brightness (int): keyboard brightness (0-10)
    colours (list[bytes]) list with the colours that will be used (0-7)

    Returns
    -------
    report (bytearray): Array with 64 bits containing the message 
    """
    report = bytearray(64)
    report[0] = 2
    report[2] = lighting_mode
    report[3] = speed
    report[4] = brightness
    report[5] = len(colours)

    count = 6
    for colour in colours:
        report[count: count+3] = coloir
        count += 3
    return report    



