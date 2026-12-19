import fcntl 
from pathlib import Path 

# HIDRAW Human InterFace Device Raw
# Linux kernel interface for keyboards, mice, hardware controllers
# where the keyboard RGB is located

# -------------------- Variables -----------------------------#

directory = Path("/sys/class/hidraw")
# keyboard_name = 'HID_NAME=MSI MysticLight MS-1563 v0001'

#-------------------------------------------------------------#

def list_devices() -> dict[str, list[str]]:
    """This function finds all the hidraw subfolders and looks for the 
     information of different HID devices that are connected, whose info 
     is in the uevent file. 
      Returns
      --------
      devices_list (dict[str, list[str]]): list with the information of the HID devices
     """

    device_dict = {}

    for hidraw_folder in directory.glob("hidraw*"):
        new_directory = Path(hidraw_folder)
        device_list =[]
        for subfolder in new_directory.glob("device"):
            device_info = subfolder / "uevent" 
            device_list=device_info.read_text().splitlines()
        device_dict[hidraw_folder.name] = device_list   

    return device_dict 


def find_device(hidraw_dict:dict[str, list[str]]) -> list[str]:
    """Locates the HID_ID of the device by looking for the HID NAME in
    the devices list. 
    Raises an error if there is more than one device or none and
    exits.
    Parameters
    -----------
    hidraw_dict (dict[str, list[str]]): Dictionary with all the HID elements
    connected.
    
    Returns
    -------
    mysctic_devices (list[str]): HID_ID of the device to set up.
    """
    mystic_devices = []

    for location, properties in hidraw_dict.items():
        for property in properties:
            if property.startswith("HID_NAME="):
                if "MysticLight" in property:
                    mystic_devices.append(properties)

    if len(mystic_devices) == 0:
        raise SystemExit("No compatible device found. Sorry")
    elif len(mystic_devices) > 1:
        raise SystemExit("There is more than one compatible keyboard.")
           
    return mystic_devices[0]


def get_VIP_PID(device_info:list[str]) -> str:
    """This function extract the HID_ID, the VID and PID of the device
    information.
    Parameters
    ----------
    device_info (list[str]): list with the information related to one
    device.
      
    Returns
    -------
    item (str): the information related to HID_ID
    """
    
    for item in device_info:
        if item.startswith("HID_ID="):
            return item



def color_to_hex(color:str) -> str:
    """This function relates the name of a colour with its
    RGB in hexadecimal conversion.
    Parameters
    ----------
    color (str): name of the color.

    Returns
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
                


x = list_devices()
print(get_VIP_PID((find_device(x))))


for key, values in x.items():
    #print(len(x))
    #print(key, values)
    pass