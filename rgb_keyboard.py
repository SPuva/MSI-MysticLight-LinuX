import fcntl 
from pathlib import Path 

# HIDRAW Human InterFace Device Raw
# Linux kernel interface for keyboards, mice, hardware controllers
# where the keyboard RGB is located

directory = Path("/sys/class/hidraw")

def list_devices():
    hidraw = []
    devices_list = []
    for hidraw_folder in directory.glob("hidraw*"):
        # hidraw.append(hidraw_folder)
        # print(hidraw_folder.name)
        new_directory = Path(hidraw_folder)
        for subfolder in new_directory.glob("device"):
            print(subfolder)
            hidraw.append(subfolder)
            device_info = subfolder / "uevent" 
            devices_list.append(device_info.read_text().splitlines())
    return devices_list  




x = list_devices()
for dev in x:
    print(dev)