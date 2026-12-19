"""This is the CLI of the app for the Mystic Light MSI keyboard using Linux"""

import click

from rgb_keyboard_project.protocol_message import (MAX_COLOURS, MAX_BRIGHTNESS, MAX_SPEED, MAX_MODE)
from rgb_keyboard_project.rgb_keyboard import msi_keyboard


@click.command()
@click.option(
    "--brightness",
    "-b",
    help="Level of brightness",
    type=click.IntRange(0, MAX_BRIGHTNESS),
    default=10,
)
@click.option(
    "--lightmode",
    "-l",
    type=click.IntRange(0, MAX_MODE),
    help="The mode of the light",
    default=5,
)
@click.option(
    "--speed",
    "-s",
    type=click.IntRange(0, MAX_SPEED),
    default=1,
    help="Speed at which the colour changes",
)
@click.argument("colours", nargs=-1, required=True)
def app(colours: list[str], brightness: int, lightmode: int, speed: int) -> None:
    if len(colours) > MAX_COLOURS:
        raise click.BadParameter(f"The maximum number of colours is {MAX_COLOURS}.")
    msi_keyboard(colours, lightmode, speed, brightness)
