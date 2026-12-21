"""This file has the functionality of giving permissions to the local user
to run the program without sude and also to delete those permission."""

import os
import subprocess
from pathlib import Path

# -----------------Variables----------------------------------#
RULE_PATH = Path("/etc/udev/rules.d/70-msi-mysticlight.rules")
# --------------------------------------------------------------#


def permission_rule(vid: int, pid: int) -> str:
    rule = f'SUBSYSTEM=="hidraw", ATTRS{{idVendor}}=="{vid:04x}", ATTRS{{idProduct}}=="{pid:04x}", TAG+="uaccess"\n'
    return rule


def install_rule(rule: str) -> bool:
    if RULE_PATH.is_file():
        if RULE_PATH.read_text().strip() == rule.strip():
            print("The rule already exists!")
            return False
        else:
            raise FileExistsError(
                "The rule exists but it has a different value. Uninstall first."
            )

    subprocess.run(
        [
            "sudo",
            "/usr/bin/dd",
            f"of={RULE_PATH}",
            "conv=excl",
            "status=none",
        ],
        input=rule,
        text=True,
        check=True,
    )
    return True


def activate_rule(location: str) -> None:
    loc = Path("/sys/class/hidraw") / location
    subprocess.run(["sudo", "udevadm", "control", "--reload-rules"], check=True)
    subprocess.run(
        ["sudo", "udevadm", "trigger", "--action=add", "--settle", f"{loc}"], check=True
    )


def check_permissions(device_path: str) -> bool:
    dev_path = Path("/dev") / device_path

    return os.access(dev_path, os.R_OK | os.W_OK)


def turn_on_permissions(loc: str, vid: int, pid: int) -> None:
    # if check_permissions(loc):
    # return
    rule = permission_rule(vid, pid)
    install_rule(rule)
    activate_rule(loc)

    if not check_permissions(loc):
        raise PermissionError("Unable to obtain device permissions.")


def turn_off_permissions() -> None:
    if not RULE_PATH.is_file():
        return
    subprocess.run(["sudo", "rm", str(RULE_PATH)], check=True)
    subprocess.run(["sudo", "udevadm", "control", "--reload-rules"], check=True)
