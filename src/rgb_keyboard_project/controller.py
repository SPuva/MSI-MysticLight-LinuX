"""Communicates with the RGB hardware to send a message"""

import fcntl

#-------------Variables---------------------------------------#
HIDIOCSFEATURE_64 = 0xC0404806
#-------------------------------------------------------------#

# r+b -> reading and writing binary mode
## 0xC0404806 send 64 byte HID feature report in Linux
def keyboard_set(device_address:Path, config:bytearray):
    with open(device_address, "r+b", buffering=0) as dev:
        fcntl.ioctl(dev, HIDIOCSFEATURE_64, config)