"""Test MysticLight compatibility without accessing real devices."""

import pytest

from rgb_keyboard_project import locate_device


TESTED = "Go ahead! Tested and Compatible! Have FUN!"
POTENTIAL = "Probably compatible, please let me know if it works!!"
UNKNOWN = (
    "It might not work, try it under your own responsibility, "
    "if it works... LET ME KNOW ASAP! OMFG!!"
)


def controller(vid, pid):
    return [
        "DRIVER=hid-generic",
        f"HID_ID=0003:{vid:08X}:{pid:08X}",
        "HID_NAME=MSI MysticLight",
    ]


@pytest.mark.parametrize(
    "vid, pid, expected",
    [
        # Tested controller
        (0x1462, 0x1563, TESTED),

        # Potentially compatible controllers
        (0x1462, 0x1601, POTENTIAL),
        (0x1462, 0x1603, POTENTIAL),
        (0x1462, 0x1605, POTENTIAL),
        (0x1462, 0x1562, POTENTIAL),
        (0x1462, 0x1564, POTENTIAL),
        (0x1462, 0x1570, POTENTIAL),
        (0x1462, 0x1572, POTENTIAL),

        # Unknown MSI controller
        (0x1462, 0x9999, UNKNOWN),

        # Different manufacturer
        (0x1234, 0x1563, UNKNOWN),
        (0x1234, 0x1601, UNKNOWN),

        # Swapped VID and PID
        (0x1563, 0x1462, UNKNOWN),

        # Boundary values
        (0x0000, 0x0000, UNKNOWN),
        (0xFFFF, 0xFFFF, UNKNOWN),
    ],
)
def test_compatibility(monkeypatch, vid, pid, expected):
    devices = {
        "hidraw0": [
            "HID_NAME=Generic Mouse",
            "HID_ID=0003:00001234:00005678",
        ],
        "hidraw7": controller(vid, pid),
    }

    monkeypatch.setattr(locate_device, "list_devices", lambda: devices)

    result = locate_device.check_compatibility()

    assert isinstance(result, str)
    assert result == expected


@pytest.mark.parametrize(
    "devices",
    [
        {},
        {"hidraw0": ["HID_NAME=Generic Mouse"]},
        {
            "hidraw1": controller(0x1462, 0x1563),
            "hidraw2": controller(0x1462, 0x1562),
        },
    ],
    ids=["empty", "no-mysticlight", "multiple-mysticlight"],
)
def test_no_unique_controller(monkeypatch, devices):
    monkeypatch.setattr(locate_device, "list_devices", lambda: devices)

    with pytest.raises(SystemExit):
        locate_device.check_compatibility()


def test_missing_hid_id(monkeypatch):
    devices = {
        "hidraw1": ["HID_NAME=MSI MysticLight"],
    }

    monkeypatch.setattr(locate_device, "list_devices", lambda: devices)

    with pytest.raises(ValueError, match="HID_ID"):
        locate_device.check_compatibility()