from rgb_keyboard_project.permissions import permission_rule
from rgb_keyboard_project.locate_device import extract_vid_pid


def test_permission_rule():
    rule = permission_rule(0x1462, 0x1563)

    expected = (
        'SUBSYSTEM=="hidraw", ATTRS{idVendor}=="1462", '
        'ATTRS{idProduct}=="1563", TAG+="uaccess"\n'
    )

    assert rule == expected


def test_hex_padding():
    rule = permission_rule(0x001A, 0x005B)

    assert 'ATTRS{idVendor}=="001a"' in rule
    assert 'ATTRS{idProduct}=="005b"' in rule

    


def test_hid_id_to_rule():
    hid_id = "HID_ID=0003:00001462:00001563"

    vid, pid = extract_vid_pid(hid_id)
    rule = permission_rule(vid, pid)

    assert 'ATTRS{idVendor}=="1462"' in rule
    assert 'ATTRS{idProduct}=="1563"' in rule