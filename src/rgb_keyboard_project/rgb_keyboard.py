from pathlib import Path

from rgb_keyboard_project.locate_device import location_ID_device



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
    
    if color == "magenta":
        rgb = bytes.fromhex("FF0000")
    elif color == "yellow":
        rgb = bytes.fromhex("000000")
    elif color == "green":
        rgb = bytes.fromhex("00FF00")
    elif color == "blue":
        rgb = bytes.fromhex("0000FF")
    else:
        raise ValueError("Invalid Color")
    return rgb
                




def path_to_device(location:str) -> Path:
    """This function constructs a path to the HID device node.
    Parameters
    ----------
    location (str): name of the hidraw device
    
    Returns
    --------
    loc_device (Path): Path to the device

    Raises an error if the path does not point to a device node
    """
    loc_device = Path("/dev") / location
    if not loc_device.is_char_device():
        raise ValueError(f"{loc_device} is not a character device")
    print(loc_device.name)
    
    return loc_device



location, hid_id = location_ID_device()

print(location, hid_id)

device =path_to_device(location)

print(device.is_char_device())

with device.open("r+b", buffering=0) as dev:
    print(dev)
    print(dev.fileno())