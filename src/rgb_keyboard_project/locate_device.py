"""Locates the keyboard extracts its hydraw folder and HID_ID"""

from pathlib import Path

# HIDRAW Human InterFace Device Raw
# Linux kernel interface for keyboards, mice, hardware controllers
# where the keyboard RGB is located

# -------------------- Variables -----------------------------#

directory = Path("/sys/class/hidraw")

TESTED_DEVICES = {
    (0x1462, 0x1563),
}

POTENTIALLY_COMPATIBLE = {
    (0x1462, 0x1601),
    (0x1462, 0x1603),
    (0x1462, 0x1605),
    (0x1462, 0x1562),
    (0x1462, 0x1564),
    (0x1462, 0x1570),
    (0x1462, 0x1572),
}

# -------------------------------------------------------------#


def list_devices() -> dict[str, list[str]]:
    """This function finds all the hidraw subfolders and looks for the
    information of different HID devices that are connected, whose info
    is in the uevent file.
     Returns
     --------
     devices_list (dict[str, list[str]]): list with the information of the HID devices
     and the hidraw folder where they are located.
    """

    device_dict = {}

    for hidraw_folder in directory.glob("hidraw*"):
        new_directory = Path(hidraw_folder)
        device_list = []
        for subfolder in new_directory.glob("device"):
            device_info = subfolder / "uevent"
            device_list = device_info.read_text().splitlines()
        device_dict[hidraw_folder.name] = device_list

    return device_dict


def find_device(hidraw_dict: dict[str, list[str]]) -> dict[str, list[str]]:
    """Locates the HID_ID of the device by looking for the HID NAME in
    the devices list.
    Raises an error if there is more than one device or none and
    exits.
    Parameters
    -----------
    hidraw_dict (dict[str, list[str]]): Dictionary with all the HID elements
    connected by hidraw folder.

    Returns
    -------
    mysctic_devices (list[str]): HID_ID of the device to set up.
    """
    mystic_devices = []
    dic_myst = {}

    for location, properties in hidraw_dict.items():
        for prop in properties:
            if (prop.startswith("HID_NAME=")) and ("MysticLight" in prop):
                dic_myst[location] = properties
                mystic_devices.append(dic_myst)

    if len(mystic_devices) == 0:
        raise SystemExit("No compatible device found. Sorry")
    elif len(mystic_devices) > 1:
        raise SystemExit("There is more than one compatible keyboard.")

    return mystic_devices[0]


def extract_vid_pid(pid_vid: str) -> tuple[int, int]:
    """This function extracts the ProductID and the VendorID
    of the device from its HID_ID
    Parameters
    ----------
    pid_vid (str): HID_ID string of the device

    Returns
    -------
    pid (int): ProductID of the device
    vid (int): VendorID of the device
    """
    split_1 = pid_vid.split("=")[1]
    split_2 = split_1.split(":")
    vid = int(split_2[1], 16)
    pid = int(split_2[2], 16)
    return vid, pid


def get_vid_pid(device_dict: dict[str, list[str]]) -> tuple[int, int]:
    """This function extract the HID_ID, the VID and PID of the device
    information.
    Parameters
    ----------
    device_info (list[str]): list with the information related to one
    device.

    Returns
    -------
    vid (int): VendorID of the device
    pid (int): ProductID of the device
    """
    device_info = list(device_dict.values())
    device_info = device_info[0]

    for item in device_info:
        if item.startswith("HID_ID="):
            vid, pid = extract_vid_pid(item)
            return vid, pid
    raise ValueError("HID_ID missing from the retrieved infomation")


def get_location(device_dict: dict[str, list[str]]) -> str:
    """This function extract the hidraw folder where the device is
    located from the dictionary
    Parameters
    ----------
    device_dict (dict[str, list[str]]): dictionary with the location
    and device info in a list of strings.

    Returns
    -------
    loc (str): name of the hidraw folder
    """
    loc = list(device_dict.keys())[0]
    return loc


def path_to_device(location: str) -> Path:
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

    return loc_device


def location_ID_device() -> tuple[Path, int, int]:
    """This function locates the device extracts its location PID and VID
    Returns
    -------
    location (str): hydraw folder
    vid(int): VendorID of the device
    pid (int): ProductID of the device
    """
    devices = list_devices()
    device_info = find_device(devices)
    vid, pid = get_vid_pid(device_info)
    location = get_location(device_info)
    location_path = path_to_device(location)
    return location_path, vid, pid


def check_compatibility() -> str:
    devices = list_devices()
    # if there is no mysticlight keyboard, here is
    # the first exit, inside find_device
    device_info = find_device(devices)
    vid, pid = get_vid_pid(device_info)
    if (vid, pid) in TESTED_DEVICES:
        x = "Go ahead! Tested and Compatible! Have FUN!"
    elif (vid, pid) in POTENTIALLY_COMPATIBLE:
        x = "Probably compatible, please let me know if it works!!"
    else:
        x = (
            "It might not work, try it under your own responsibility, "
            "if it works... LET ME KNOW ASAP! OMFG!!"
        )
    return x


# ---------------check compatibility function------ for shape vid pic----#
# print(check_compatibility())
