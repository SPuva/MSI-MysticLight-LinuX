import pytest

from rgb_keyboard_project.locate_device import (
    extract_vid_pid,
    find_device,
    get_location,
    get_vid_pid,
)

DEVICES = {
    "hidraw0": [
        "DRIVER=hid-generic",
        "HID_ID=0003:00001234:00005678",
        "HID_NAME=Generic Mouse",
    ],
    "hidraw1": [
        "DRIVER=hid-generic",
        "HID_ID=0003:00001462:00001563",
        "HID_NAME=MSI MysticLight MS-1563 v0001",
    ],
}


def test_find_device():
    device = find_device(DEVICES)

    assert device == {"hidraw1": DEVICES["hidraw1"]}


def test_vid_pid():
    device = find_device(DEVICES)

    assert get_vid_pid(device) == (0x1462, 0x1563)


def test_location():
    device = find_device(DEVICES)

    assert get_location(device) == "hidraw1"


def test_no_devices():
    with pytest.raises(SystemExit):
        find_device({})


def test_incompatible_device():
    devices = {"hidraw0": DEVICES["hidraw0"]}

    with pytest.raises(SystemExit):
        find_device(devices)


def test_multiple_devices():
    devices = {
        "hidraw1": DEVICES["hidraw1"],
        "hidraw2": DEVICES["hidraw1"],
    }

    with pytest.raises(SystemExit):
        find_device(devices)


def test_extract_vid_pid():
    hid_id = "HID_ID=0003:00001462:00001563"

    assert extract_vid_pid(hid_id) == (0x1462, 0x1563)


def test_hexadecimal_letters():
    hid_id = "HID_ID=0003:00001D6B:0000ABCD"

    assert extract_vid_pid(hid_id) == (0x1D6B, 0xABCD)


def test_missing_hid_id():
    device = {"hidraw1": ["HID_NAME=MSI MysticLight"]}

    with pytest.raises(ValueError):
        get_vid_pid(device)
