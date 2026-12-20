# MSI MysticLight RGB for LinuX

## Introduction

version 0.1.0

Controller for MSI-MysticLight RGB keyboards for Linux. It has been tested in Ubuntu.

It allows the user to program different effects with the LED lights that illuminate the keyboard, like with the proprietary software that is not available for Linux users.

At the moment, there is only a CLI available, but I am planning on building a GUI.


The effects persist across reboots of the computer.

No background processes running, direct communication with the keyboard controller through Linux HID.

## Features -> Flags [CLI] v.0.1.0

| Feature | Flag | Effect | Default & Value Range | Example of Usage|
|---------|-------|--------|-------|-----------|
| Colours |        | Colours to illuminate the keyboard | No default: check the list of colours available | mysticlight on pink blue green red cyan white |
|Brightness | "--brightness" "-b" | Level of brightness of the LED lights | 10 Accepted value range(0-10)| mysticlight on blue green -b 8 |
| Speed | "--speed" "-s" | Time in between colour changes | 1 (0-2) | mysticlight on cyan pink -s 1 |
| Light effects | "--lightmode" "-l" | Patterns that the light changes follow | 5 (0-6) | mysticlight on white yellow green -l 3 |


I am planning on adding more effects, including a random selection of colours.


## Installation


```bash
git clone https://github.com/SPuva/MSI-MysticLight-LinuX
```

```bash
cd MSI-MysticLight-LinuX
```
Synchronize the UV environment to download all the necessary dependencies.
If you do not have installed UV yet. The program can still run by installed the necessary dependencies.
```bash
uv sync
```

Activate the environment
```bash
source .venv/bin/activate
```

Check if your keyboard firmware if compatible with the program.
```bash
mysticlight compatibility
```

Install the necessary permissions. You might need sudo in this step.
```bash
mysticlight setup
```

## Basic Usage

The argument to use the program is "on", the followed by the chosen colours and later the optional flags.

```bash
mysticlight on blue pink yellow magenta blue red green -s 1 -l 5 -b 10
```

## Uninstall

You can uninstall the permissions by running the following command:

```bash
mysticlight uninstall
```

## Colours available

At the moment, the list of colours include:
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

You can add more colours in the file "colours.py". Name plus their hexadecimal RGB form.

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


### Compatibility

It is been tested in Ubuntu for the USD ID: 1462:1563.


