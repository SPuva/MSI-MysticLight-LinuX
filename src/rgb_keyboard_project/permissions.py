from pathlib import Path
import subprocess

#-----------------Variables----------------------------------#
RULE_PATH = Path("/etc/udev/rules.d/70-msi-mysticlight.rules")
#--------------------------------------------------------------#

def permission_rule(vid:int, pid:int) -> str:
    rule = f'SUBSYSTEM=="hidraw", ATTRS{{idVendor}}=="{vid:04x}", ATTRS{{idProduct}}=="{pid:04x}", TAG+="uaccess"\n'
    return rule


def install_rule(rule:str)->None:
    if  RULE_PATH.is_file():
        if RULE_PATH.read_text().strip() == rule.strip():
            print("The rule already exists!")
            return
        else:
            raise FileExistsError("The rule exists but it has a different value. Uninstall first.")

    subprocess.run(["sudo", "/usr/bin/dd", f"of={RULE_PATH}",
    "conv=excl", "status=none",],
    input=rule,
    text=True,
    check=True )





print(permission_rule(0x1400,0x540))




