# MSI MysticLight RGB for LinuX

## Introduction

version 0.2.0

Controller for MSI-MysticLight RGB keyboards for Linux. It has been tested on Ubuntu.

It allows the user to program different effects with the LED lights that illuminate the keyboard, like with the proprietary software that is not available for Linux users.

At the moment, there is only a CLI available, but I am planning on building a GUI.

On my laptop the effect persists across shutdowns and operating system changes.

No background processes required. The program communicates directly with the keyboard controller through Linux HID.

## Features -> Flags [CLI] v.0.1.0

### Standard vs Random

| Standard version | Random version|
|------------------|----------------|
|Choose your own colours! | Generates Random colours |
| subargument: on   | subargument: random |
| Up to 7 colours from the preprogrammed colour list | 7 randomly generated colours, incluiding many that are not on the list |
| mysticlight on pink blue red magenta | mysticlight random 5 |

### Flag list

| Feature | Flag | Effect | Default & Value Range | Example of Usage|
|---------|-------|--------|-------|-----------|
| Colours |        | Colours to illuminate the keyboard | No default. Between 1 and 7 colours | mysticlight on pink blue green red cyan white |
|Brightness | "--brightness" "-b" | Level of brightness of the LED lights | 10 Accepted value range(0-10)| mysticlight on blue green -b 8 |
| Speed | "--speed" "-s" | Time in between colour changes | 1 (0-2) | mysticlight on cyan pink -s 1 |
| Light effects | "--lightmode" "-l" | Patterns that the light changes follow | 5 (0-6) | mysticlight on white yellow green -l 3 |


All flags are available for both versions. The main difference is that on requires a list with colour names, and random just a number.


## Installation


```bash
git clone https://github.com/SPuva/MSI-MysticLight-LinuX.git
```

```bash
cd MSI-MysticLight-LinuX
```
If you haven't installed uv yet, do it now:
Official uv installation guide: [uv official](https://docs.astral.sh/uv/getting-started/installation/)

Synchronize the uv environment to download all the necessary dependencies.

```bash
uv sync
```

Activate the environment
```bash
source .venv/bin/activate
```

Check whether your keyboard firmware is potentially compatible with the program.
```bash
mysticlight compatibility
```

Install the necessary permissions. You might need sudo in this step.
```bash
mysticlight setup
```

## Basic Usage

The subcommand to use the program is "on", followed by the chosen colours and the optional flags.

Standard version:
```bash
mysticlight on blue pink yellow magenta blue red green -s 1 -l 5 -b 10
```

Random version:
```bash
mysticlight random 7 -s 0 -l 4 -b 9
```

#### Help!

Basic info about the app:

```bash
mysticlight --help
```
Information about general usage of the app:
```bash 
mysticlight on --help
```

Information about the random version of the app:
```bash
mysticlight random --help
```

## Uninstall

You can uninstall the permissions by running the following command:

```bash
mysticlight uninstall
```

This command removes the udev rule. Existing permissions might remain until the next reboot.

## Colours available

At the moment, the list of colours includes:
- Red
- Green
- Blue
- Yellow
- Magenta
- Cyan
- White
- Orange
- Purple
- Pink
- off

You can add more colours in the file "constants.py". Simply add a name followed by its hexadecimal RGB values to the COLORS dictionary.

You can use "off" to turn off the RGB lights.

You can also just use random and a number.

## Lighting modes

With the flag --lightmode or -l you can choose between different lighting effects:

| Mode | Effect |
|-------|--------|
|0       | Off |
| 1      | Static |
| 2     | Breathing|
| 3 | Flash|
| 4 | Double Flash |
| 5| Cycle|
 6 | Smooth Cycle |


## Compatibility

This program was developed for MSI MysticLight RGB keyboards. Others using similar protocols might be compatible, but that has not been tested yet.

Tested on Ubuntu, MysticLight controller (USB ID VID:PID 1462:1563).

Before configuring permissions, you can run the following command to check for potential compatibility.
```bash
mysticlight compatibility
``` 



## Permissions
Administrator privileges are required to create and activate a udev rule that allows the active local user to communicate with the RGB controller without needing sudo.
> /etc/udev/rules.d/70-msi-mysticlight.rules



```bash
mysticlight setup
```

## License

This project is distributed under the [MIT Licence](LICENSE)


[![Hits](https://hits.sh/github.com/SPuva/MSI-MysticLight-LinuX.svg)](https://hits.sh/github.com/SPuva/MSI-MysticLight-LinuX/)



