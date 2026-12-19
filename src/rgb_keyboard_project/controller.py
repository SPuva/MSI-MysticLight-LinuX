"""Communicates with the RGB hardware to send a message"""

import fcntl
from pathlib import Path

#-------------Variables---------------------------------------#
HIDIOCSFEATURE_64 = 0xC0404806
#-------------------------------------------------------------#

# r+b -> reading and writing binary mode
## 0xC0404806 send 64 byte HID feature report in Linux
def keyboard_set(device_path:Path, report:bytearray) -> None:
    if len(report) != 64:
        raise ValueError("The report must be 64 bytes long.")   
    with open(device_path, "r+b", buffering=0) as dev:
        fcntl.ioctl(dev, HIDIOCSFEATURE_64, report)