"""This is the CLI of the app for the Mystic Light MSI keyboard using Linux"""

import click

from rgb_keyboard_project.protocol_message import (
    MAX_BRIGHTNESS,
    MAX_COLOURS,
    MAX_MODE,
    MAX_SPEED,
)
from rgb_keyboard_project.rgb_keyboard import install_permissions, msi_keyboard


@click.group()
def cmd_group():
    """Group of functions designed to activate the MysticLight
    LED RGB keyboard lights plus installation."""
    pass


@cmd_group.command(name="on")
@click.option(
    "--brightness",
    "-b",
    help="Level of brightness",
    type=click.IntRange(0, MAX_BRIGHTNESS),
    default=10,
    show_default=True,
)
@click.option(
    "--lightmode",
    "-l",
    type=click.IntRange(0, MAX_MODE),
    help="The mode of the light",
    default=5,
    show_default=True,
)
@click.option(
    "--speed",
    "-s",
    type=click.IntRange(0, MAX_SPEED),
    default=1,
    help="Speed at which the colour changes",
    show_default=True,
)
@click.argument("colours", nargs=-1, required=True)
def app(colours: list[str], brightness: int, lightmode: int, speed: int) -> None:
    """Choose your parameters! Cool colours! Nice Speed! and Enjoy the view!!
    Usage: msirgb blue pink yellow green... Up to 7 colours!"""
    if len(colours) > MAX_COLOURS:
        raise click.BadParameter(f"The maximum number of colours is {MAX_COLOURS}.")
    msi_keyboard(colours, lightmode, speed, brightness)


@cmd_group.command(name="setup")
def turn_on_permissions():
    """Installs the necessary permissions to 
    run the program as a normal user."""
    install_permissions()
