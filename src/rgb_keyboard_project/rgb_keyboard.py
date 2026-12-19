from pathlib import Path

from rgb_keyboard_project.locate_device import location_ID_device
from rgb_keyboard_project.colours import color_to_hex, random_color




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



print(color_to_hex("magenta"))

location, hid_id = location_ID_device()

print(location, hid_id)

device =path_to_device(location)

print(device.is_char_device())

print(random_color())

with device.open("r+b", buffering=0) as dev:
    print(dev)
    print(dev.fileno())