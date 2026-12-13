# ==============================================================
# FILE 7: 07_exceptions_logging_billing.py
# TOPICS : syntax vs runtime errors, try / except / else / finally,
#          raise, specific exceptions, file handling errors,
#          logging (levels + basicConfig), file append,
#          mini project (vendor billing with GST)
# THEME  : Link speed checks, admin login, VPN PIN, vendor billing
# ==============================================================

import logging
import time


# ---------- 1. Error types ----------
# Syntax error          -> Python refuses to run the file (e.g. missing ':')
# Logical/runtime error -> code runs, then an EXCEPTION is raised


print("Test-1")
print("Test-2")
print("Test-3")

link_speed = 120                              # Mbps
try:
    print(LINK_SPEED)                         # typo -> NameError
except Exception as e:                        # catches any exception
    print("Caught:", e)                       # name 'LINK_SPEED' is not defined
else:
    print(link_speed + 100)                   # runs ONLY if no exception
finally:
    print(f"Link speed is: {link_speed} Mbps")  # ALWAYS runs


# ---------- 2. Specific exception: file that does not exist ----------
print("Test-4")
try:
    f = open("no_such_file.txt", "r")
except FileNotFoundError as e:
    print("File error:", e)
else:
    for line in f:                            # read file line by line
        print(line.strip())
    f.close()
finally:
    print("File step finished")


# ---------- 3. raise : throw your own exception ----------
def admin_login(username):
    if username != "root":
        raise ValueError("Sorry, you are not a root user")
    return "Login is Success"

for user in ["root", "userA"]:
    try:
        print(admin_login(user))
    except Exception as e:
        print("Login failed:", e)

# In a real program you would use:  user = input("Enter a login name: ")


# ---------- 4. logging: better than print() for real applications ----------
# Levels (low -> high): DEBUG < INFO < WARNING < ERROR < CRITICAL
logging.basicConfig(
    filename="pin_history.log",          # write logs to this file
    filemode="a",                        # 'a' = append, keep old logs
    level=logging.INFO,                  # ignore DEBUG messages
    format="%(asctime)s %(levelname)s %(message)s",
)
logging.info("Operation is done")

SECRET_PIN = 1234

def check_pin(entered_pins):
    """Allow only 3 attempts, like an ATM or VPN login."""
    for count, p in enumerate(entered_pins[:3], start=1):
        if int(p) == SECRET_PIN:
            logging.info(f"Success: PIN matched on attempt {count}")
            print("Access granted")
            return True
        logging.warning(f"Failed: user entered PIN {p} (attempt {count})")
    print("Access blocked - 3 wrong attempts")
    return False

check_pin(["1111", "1234"])            # 2nd attempt succeeds
check_pin(["0000", "1111", "2222"])    # all attempts fail
# Interactive version:  p = input("Enter a PIN: ")


# ---------- 5. Mini project: vendor billing (uses classes + files + exceptions) ----------
class VendorBilling:
    GST_RATE = 0.18                      # class attribute (shared)

    def __init__(self, vendor_name, gst_no):
        self.vendor_name = vendor_name
        self.gst_no = gst_no
        print(f"Vendor - {self.vendor_name} enrollment is done")

    def billing(self, product, unit_cost=0.0, qty=0):
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0")   # custom error

        total = unit_cost * qty
        tax = total * VendorBilling.GST_RATE
        grand_total = total + tax

        # 'a' mode: every bill is appended to the same file
        with open("billing.log", "a") as wobj:
            wobj.write(f"Vendor:{self.vendor_name}\tGST:{self.gst_no}\t")
            wobj.write(f"Product:{product}\tTotal(incl GST):{grand_total:.2f}\t")
            wobj.write(f"Billing date:{time.ctime()}\n")

        print(f"Billed {product}: {grand_total:.2f}")

v1 = VendorBilling("KLabs", "GST123")
v1.billing("switch", 1000, 3)
v1.billing("router", 1250.32, 6)

try:
    v1.billing("SAN device", 5000, 0)     # qty 0 -> ValueError
except ValueError as e:
    logging.error(f"Billing failed: {e}")
    print("Billing error:", e)
