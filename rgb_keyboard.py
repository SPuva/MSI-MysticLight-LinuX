import fcntl 
from pathlib import Path 

# HIDRAW Human InterFace Device Raw
# Linux kernel interface for keyboards, mice, hardware controllers
# where the keyboard RGB is located

directory = Path("/sys/class/hidraw")

def list_devices() -> dict[str, list[str]]:
    """This function finds all the hidraw subfolders and looks for the 
     information of different HID devices that are connected, whose info 
     is in the uevent file. 
      Returns
      --------
      devices_list (list[str]): list with the information of the HID devices
     """

    device_dict = {}
    for hidraw_folder in directory.glob("hidraw*"):
        new_directory = Path(hidraw_folder)
        device_list =[]
        for subfolder in new_directory.glob("device"):
            # print(subfolder)
            device_info = subfolder / "uevent" 
            device_list.append(device_info.read_text().splitlines())
        device_dict[hidraw_folder.name] = [device_list]    
    return device_dict 




x = list_devices()

for key, values in x.items():
    print(len(x))
    print(key, values)