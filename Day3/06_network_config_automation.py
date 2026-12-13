"""
06_network_config_automation.py
===============================
network_automate.py - network automation script
to convert a network interface from DYNAMIC (dhcp) to STATIC configuration.

TOPIC : Putting everything together (TASK-1)
        dict + file read/write + functions + docstrings + pprint
THEME : Computer Networks (interface config file -> dict -> new config file)

Steps of the task
-----------------
 1. create an empty dict
 2. read network.cfg line by line, split each line on '=' -> dict(key: value)
 3. display the dict
 4. update  : onboot=true , bootproto=static
    add     : IPADDR, PREFIX, DOMAIN, DNS1, DNS2
 5. display the updated dict
 6. create a new config file (new_networks.cfg)
 7. write the updated dict into it in INI style  (key=value)

Note: the text in triple quotes at the top of a file/function is a DOCSTRING
(documentation). Python stores it and `help(function)` can show it.
"""

import pprint
from pathlib import Path

LAB = Path(__file__).parent / "lab_files"
LAB.mkdir(exist_ok=True)
CFG_IN = str(LAB / "network.cfg")
CFG_OUT = str(LAB / "new_networks.cfg")


def create_sample_config():
    """Create a sample dynamic network.cfg (so the script runs anywhere)."""
    with open(CFG_IN, "w") as wobj:
        wobj.write("Type=Ethernet\nInterface=eth0\nonboot=false\nbootproto=none\n")


# ---------------------------------------------------------------
# One small function = one job   (code reuse + easy to test)
# ---------------------------------------------------------------
def create_empty_dict():
    """this block will create an empty dict"""
    networks = {}
    return networks


def read_config(networks):
    """reading config file line by line and return dict"""
    with open(CFG_IN, "r") as fobj:
        for line in fobj.readlines():
            line = line.strip()                  # remove \n
            if not line:                         # skip empty lines
                continue
            key, value = line.split("=", 1)      # 1 -> split ONLY on the first '='
            networks[key] = value                # add split data to dict
    return networks


def display_config(networks):
    """Display network details"""
    for key in networks:
        print(f"{key} - {networks[key]}")        # display key-value


def update_config(networks):
    """network operation: update 2 values and add 5 new ones"""
    # update (keys already exist)
    networks["onboot"] = "true"
    networks["bootproto"] = "static"
    # add (new keys)
    networks["IPADDR"] = "10.20.30.40"
    networks["PREFIX"] = 24
    networks["DOMAIN"] = "example.com"
    networks["DNS1"] = "8.8.8.8"                 # (valid IPs - original sheet used 122.344.55.55)
    networks["DNS2"] = "8.8.4.4"
    return networks


def write_config(networks):
    """create a new config file and write the updated dict into it"""
    with open(CFG_OUT, "w") as wobj:
        for key in networks:
            wobj.write(f"{key}={networks[key]}\n")


def main():
    create_sample_config()

    empty_networks = create_empty_dict()
    file_networks = read_config(empty_networks)
    print("Original configuration:")
    pprint.pprint(file_networks)                 # neat dict display
    print()
    display_config(file_networks)

    updated = update_config(file_networks)
    print("\nUpdated dict details:-")
    display_config(updated)                      # calling again with different data
    write_config(updated)

    print("\nContent of new_networks.cfg:")
    with open(CFG_OUT) as fobj:
        print(fobj.read())

    help(read_config)                            # shows our docstring!


# Run main() only when this file is executed directly (not when imported).
# Remember Day 2: `import ab` runs the whole file - this guard prevents that.
if __name__ == "__main__":
    main()
