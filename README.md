# MSI MysticLight RGB for LinuX

## Introduction

version 0.1.0

Controller for MSI-MysticLight RGB keyboards for Linux. It is been tested in Ubuntu.

It allows the user to program different effects with the LED lights that illuminate the keyboard, like with the proprietary software that is not available for LINUX users.

At the moment, there is only a CLI available, but I am planning on building a GUI.


The effects persist after booting the computer.

## Features -> Flags [CLI] v.0.1.0

| Feature | Flag | Effect | Default & Value Range | Example of Usage|
|---------|-------|--------|-------|-----------|
| Colours |        | Colours to illuminate the keyboard | No default: check the list of colours available | mysticlight on pink blue green red cyan white |
|Brightness | "--brightness" "-b" | Level of brightness of the LED lights | 10 Accepted value range(0-10)| mysticlight on blue green -b 8 |
| Speed | "--speed" "-s" | Time in between colour changes | 1 (1-2) | mysticlight on cyan pink -s 1 |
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

Check if your keyboard firmware if compatible with the program.
```bash
mysticlight compatibility
```

Install the necessary permissions. You might need sudo in this step.
```bash
mysticlight setup
```

## Uninstall

You can uninstall the permissions by running the following command:

```bash
mysticlight uninstall
```




