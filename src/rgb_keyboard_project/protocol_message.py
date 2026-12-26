"""Build the message that will be sent to the firmware"""

# ------------------------- Variables-------------------------#
from rgb_keyboard_project.constants import (
    MAX_BRIGHTNESS,
    MAX_COLOURS,
    MAX_MODE,
    MAX_SPEED,
    REPORT_SIZE,
)

# -------------------------------------------------------------#


def create_message(
    lighting_mode: int, speed: int, brightness: int, colours: list[bytes]
) -> bytearray:
    """Receives the intructions and creates a message in bytearray to
    communicate with the firmware
    Parameters
    ----------
    lighting_mode (int) : style of lighting (0-6)
    speed (int): how fast the colours change (0-2)
    brightness (int): keyboard brightness (0-10)
    colours (list[bytes]): list with the colours that will be used (0-7)

    Returns
    -------
    report (bytearray): Array with 64 bytes containing the message
    """
    if lighting_mode < 0 or lighting_mode > MAX_MODE:
        raise ValueError(f"Lighting mode needs a value between 0 and {MAX_MODE}")

    if speed < 0 or speed > MAX_SPEED:
        raise ValueError(f"Speed nees a value between 0 and {MAX_SPEED}")

    if brightness < 0 or brightness > MAX_BRIGHTNESS:
        raise ValueError(f"Brightness must be in between 0 and {MAX_BRIGHTNESS}")

    if len(colours) < 1 or len(colours) > MAX_COLOURS:
        raise ValueError(f"At least one coulour and no more than {MAX_COLOURS}")

    report = bytearray(REPORT_SIZE)
    report[0] = 2
    report[2] = lighting_mode
    report[3] = speed
    report[4] = brightness
    report[5] = len(colours)

    count = 6
    for colour in colours:
        if not isinstance(colour, bytes):
            raise TypeError(
                f"Something is fishy here... What's up with the colour bytes? Type: {type(colour).__name__}"
            )
        if len(colour) != 3:
            raise ValueError(
                f"WTF did you do on the COLOURS dictionary! RGB hex no padding. The length is {len(colour)}"
            )

        report[count : count + 3] = colour
        count += 3

    if len(report) != 64:
        raise ValueError("The report must be 64 bytes long.")
    return report
