"""
07_login_attempt_logger.py
==========================
TOPIC : Putting everything together (TASK-2)
        append mode 'a' + while loop + break + input + time.ctime() + functions
THEME : Computer Networks (device console login - security audit log)

Task
----
* Create a  pin_history.log  file in APPEND mode
* Allow max 3 attempts. Track EVERY entry as: valid pin / invalid pin / pin blocked
* Each log line carries the date/time (time.ctime())
"""

import time
from pathlib import Path

LAB = Path(__file__).parent / "lab_files"
LAB.mkdir(exist_ok=True)
LOG = str(LAB / "pin_history.log")

print(time.ctime())            # e.g. 'Sun Dec 13 10:20:11 2026'

CORRECT_PIN = 1234
MAX_ATTEMPTS = 3               # (the notebook used the name `max` - avoid it, it
                               #  hides python's built-in max() function)


def login(entries):
    """Simulate a console login. `entries` = pins typed by the user.
    (For real keyboard input replace next(entries) with input('Enter a pin: '))"""
    entries = iter(entries)
    count = 0
    success = False

    fobj = open(LOG, "a")                              # append: old logs are kept
    while count < MAX_ATTEMPTS:
        p = next(entries)
        print("Enter a pin Number:", p)
        count = count + 1

        if p.isdigit() and int(p) == CORRECT_PIN:      # isdigit avoids int() crash
            fobj.write(f"Success pin is matched - {count} pin entry date/time: {time.ctime()}\n")
            print(f"Success pin is matched - {count}")
            success = True
            break                                      # exit from loop
        else:
            fobj.write(f"Failed user input pin:{p} - pin entry date/time:{time.ctime()}\n")

    if not success:
        print("pin is blocked")
        fobj.write(f"pin is blocked at {time.ctime()}\n")
    fobj.close()
    return success


# Scenario 1: 2 wrong pins, 3rd attempt correct
print("--- user A ---")
login(["332423", "23324", "1234"])

# Scenario 2: 3 wrong pins (one is not even a number) -> blocked
print("--- user B ---")
login(["332423", "abcd", "234232"])

print("\nContent of pin_history.log:")
with open(LOG) as f:
    for line in f:                  # a file object can be looped directly
        print("  ", line.strip())
