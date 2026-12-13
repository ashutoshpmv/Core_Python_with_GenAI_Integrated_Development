# ==============================================================
# FILE 5: 05_inheritance.py
# TOPICS : inheritance (IS-A), single, multilevel and multiple
#          inheritance, method overriding, super(), MRO (__mro__),
#          object as the base class, notes on module import
# THEME  : Device -> Router -> CoreRouter, WirelessRouter
# ==============================================================


# ---------- 0. PARENT (base) class ----------
class Device:
    vendor = "Generic"

    def __init__(self, hostname, ip):
        self.hostname = hostname
        self.ip = ip

    def display(self):
        print(f"Device: {self.hostname} | IP: {self.ip}")

    def power_on(self):
        print(f"{self.hostname} is powering ON")


# ---------- 1. SINGLE inheritance: child -> ONE parent ----------
class Router(Device):                 # Router IS-A Device
    def route_packet(self, dst_ip):
        print(f"{self.hostname} routing packet to {dst_ip}")

class Switch(Device):                 # Switch IS-A Device
    def forward_frame(self, mac):
        print(f"{self.hostname} forwarding frame to MAC {mac}")

r1 = Router("R1", "10.0.0.1")
r1.power_on()                 # inherited from Device
r1.route_packet("8.8.8.8")    # Router's own method
r1.display()                  # inherited method

sw1 = Switch("SW1", "10.0.0.2")
sw1.forward_frame("AA:BB:CC:DD:EE:FF")

# Inheritance works only in ONE direction (child -> parent)
d = Device("D1", "10.0.0.9")
try:
    d.route_packet("1.1.1.1")     # parent does NOT have the child's method
except AttributeError as e:
    print("Error:", e)


# ---------- 2. MULTILEVEL inheritance: chain of parents ----------
# CoreRouter -> Router -> Device
class CoreRouter(Router):
    vendor = "Juniper"                # overrides parent's class attribute

    # METHOD OVERRIDING: replace the parent's display()
    def display(self):
        print("[CORE ROUTER]")
        super().display()             # super() calls the parent's display()

core = CoreRouter("CORE-1", "10.0.1.1")
core.display()           # [CORE ROUTER] then Device: CORE-1 | IP: 10.0.1.1
core.power_on()          # inherited from Device (two levels up)
core.route_packet("1.1.1.1")   # inherited from Router
print(core.vendor)       # Juniper


# ---------- 3. MULTIPLE inheritance: child -> TWO parents ----------
class AccessPoint(Device):
    def broadcast_wifi(self, ssid):
        print(f"{self.hostname} broadcasting Wi-Fi SSID '{ssid}'")

class WirelessRouter(Router, AccessPoint):   # two parents
    pass

wr = WirelessRouter("WR-1", "192.168.0.1")
wr.route_packet("1.1.1.1")        # from Router
wr.broadcast_wifi("Home-WiFi")    # from AccessPoint


# ---------- 4. MRO = Method Resolution Order (search order) ----------
# Python searches classes in this order to find a method/attribute.
print(WirelessRouter.__mro__)
# (WirelessRouter, Router, AccessPoint, Device, object)
print(CoreRouter.__mro__)
# (CoreRouter, Router, Device, object)


# ---------- 5. 'object' is the base of every class ----------
class Plain:              # no parent written -> Python adds 'object' automatically
    pass

print(Plain.__mro__)      # (Plain, object)


# ---------- 6. Inheritance across FILES (modules) - notes ----------
# file: network_devices.py  -> contains class Device
# file: main.py             -> import network_devices
#                              class Router(network_devices.Device): ...
# Keep them as two separate .py files in the same folder to try it.
