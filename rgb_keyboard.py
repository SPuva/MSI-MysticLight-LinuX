import fcntl 
from pathlib import Path 

# HIDRAW Human InterFace Device Raw
# Linux kernel interface for keyboards, mice, hardware controllers
# where the keyboard RGB is located

directory = Path("/sys/class/hidraw")

def list_devices():
    hidraw = []
    for hidraw_folder in directory.glob("hidraw*"):
        # hidraw.append(hidraw_folder)
        # print(hidraw_folder.name)
        new_directory = Path(hidraw_folder)
        for subfolder in new_directory.glob("device"):
            print(subfolder)
            hidraw.append(subfolder)

    return hidraw  




list_devices()