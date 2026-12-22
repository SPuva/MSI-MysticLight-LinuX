"""This is the CLI of the app for the Mystic Light MSI keyboard using Linux"""

import subprocess

import click

from rgb_keyboard_project.colours import COLORS
from rgb_keyboard_project.protocol_message import (
    MAX_BRIGHTNESS,
    MAX_COLOURS,
    MAX_MODE,
    MAX_SPEED,
)
from rgb_keyboard_project.rgb_keyboard import (
    check_compatible,
    install_permissions,
    msi_keyboard,
    uninstall_permissions,
    random_colours
)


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
    help="Lighting mode: 0=off, 1=static, 2=breathing, "
    "3=flash, 4=double flash, 5=cycle, 6=smooth cycle.",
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
@click.argument(
    "colours",
    nargs=-1,
    required=True,
    type=click.Choice(list(COLORS), case_sensitive=False),
)
def app(colours: tuple[str, ...], brightness: int, lightmode: int, speed: int) -> None:
    """Choose your parameters! Cool colours! Nice Speed! and Enjoy the view!!
    Usage: mysticlight blue pink yellow green... Up to 7 colours!"""
    if len(colours) > MAX_COLOURS:
        raise click.BadParameter(f"The maximum number of colours is {MAX_COLOURS}.")
    try:
        msi_keyboard(colours, lightmode, speed, brightness)
    except PermissionError as error:
        raise click.ClickException(
            "Permission denied run 'mysticlight setup' first."
        ) from error
    except ValueError as error:
        raise click.ClickException(str(error)) from error


@cmd_group.command(name="setup")
def turn_on_permissions() -> None:
    """Installs the necessary permissions to
    run the program as a normal user."""
    try:
        install_permissions()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise click.ClickException(str(error)) from error


@cmd_group.command(name="compatibility")
def check_level_compatibility() -> None:
    """Check if your keyboard if compatible, maybe compatible
    or if you should proceed with caution during the installation
    or even avoid trying!"""
    try:
        check_compatible()
    except ValueError as error:
        raise click.ClickException(str(error)) from error


@cmd_group.command(name="uninstall")
@click.confirmation_option(prompt="Delete rule so the program does not require sudo?")
def uninstall_rule() -> None:
    """Remove the MysticLight device rule"""
    try:
        uninstall_permissions()
        click.echo("Permission Rule removed")

    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        raise click.ClickException(str(error)) from error



@cmd_group.command(name="random")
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
    help="Lighting mode: 0=off, 1=static, 2=breathing, "
    "3=flash, 4=double flash, 5=cycle, 6=smooth cycle.",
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
@click.argument(
    "n_colours",
    help= "Number of random colours",
    required=True,
    type=click.IntRange(1,MAX_COLOURS),
)
def rand_colours(n_colours: int, brightness: int, lightmode: int, speed: int) -> None:
    """Choose your parameters! Cool colours! Nice Speed! and Enjoy the view!!
    Usage: mysticlight blue pink yellow green... Up to 7 colours!"""
    if n_colours> MAX_COLOURS:
        raise click.BadParameter(f"The maximum number of colours is {MAX_COLOURS}.")
    try:
        random_colours(n_colours, lightmode, speed, brightness)
    except PermissionError as error:
        raise click.ClickException(
            "Permission denied run 'mysticlight setup' first."
        ) from error
    except ValueError as error:
        raise click.ClickException(str(error)) from error