# MSI MysticLight RGB for LinuX

## Introduction

version 0.1.0

Controller for MSI-MysticLight RGB keyboards for Linux. It is been tested in Ubuntu.

It allows the user to program different effects with the LED lights that illuminate the keyboard, like with the proprietary software that is not available for LINUX users.

At the moment, there is only a CLI available, but I am planning on building a GUI.

## Features -> Flags

| Feature | Flag | Effect | Default & Value Range | Example of Usage|
|---------|-------|--------|-------|-----------|
| Colours |        | Colours to illuminate the keyboard | No default: check the list of colours available | mysticlight pink blue green red cyan white |
|Brightness | "--brightness" "-b" | Level of brightness of the LED lights | 10 Accepted value range(0-10)| mysticlight blue green -b 8 |
| Speed | "--speed" "-s" | Time in between colour changes | 1 (1-2) | mysticlight cyan pink -s 1 |
| Light effects | "--lightmode" "-l" | Patterns that the light changes follow | 5 (0-6) | mysticlight white yellow green -l 3 |


I am planning on adding more effects, incluiding a random selection of colours.


## Installation

```bash
git clone https://github.com/SPuva/MSI-Mistic-Linux-RGB
```

```bash
cd MSI-Mistic_Linux_RGB
```

```bash
uv sync
```

### Permissions
To avoid running the program as sudo.



