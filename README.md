# MSI MysticLight RGB for LinuX

## Introduction

version 0.1.0

Controller for MSI-MysticLight RGB keyboards for Linux. It is been tested in Ubuntu.

It allows the user to program different effects with the LED lights that illuminate the keyboard, like with the proprietary software that is not available for LINUX users.

At the moment, there is only a CLI available, but I am planning on building a GUI.

## Features -> Flags

| Feature | Flag | Effect | Default | Example |
|---------|-------|--------|-------|-----------|
| Colours |        | Colours to illuminate the keyboard | No default: check the list of colours available | mysticlight pink blue green red cyan white |
|Brightness | "--brightness" "-b" | Level of brightness of the LED lights | 10 (0-10)| mysticlight blue green -b 8 |
|

