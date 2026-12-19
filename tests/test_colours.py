import pytest

from rgb_keyboard_project.colours import colour_to_rgb, random_colour


def test_colours():
    assert colour_to_rgb("red") == b"\xff\x00\x00"
    assert colour_to_rgb("green") == b"\x00\xff\x00"
    assert colour_to_rgb("blue") == b"\x00\x00\xff"
    assert colour_to_rgb("magenta") == b"\xff\x00\xff"
    assert colour_to_rgb("yellow") == b"\xff\xff\x00"
    assert colour_to_rgb("off") == b"\x00\x00\x00"


def test_random_colour():
    rgb = random_colour()
    assert isinstance(rgb, bytes)
    assert len(rgb) == 3


def test_invalid_colour():
    with pytest.raises(ValueError):
        colour_to_rgb("banana")


def test_case_insensitive():
    assert colour_to_rgb("MAGENTA") == colour_to_rgb("magenta")
    assert colour_to_rgb("Green") == colour_to_rgb("green")


def test_colours2():
    assert colour_to_rgb("red") == bytes([255, 0, 0])
    assert colour_to_rgb("green") == bytes([0, 255, 0])
    assert colour_to_rgb("blue") == bytes([0, 0, 255])
