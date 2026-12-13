# ==============================================================
# FILE 4: 04_constructor_dunder_builtin_types.py
# TOPICS : normal method vs constructor, __init__ (constructor),
#          __del__ (destructor), __str__, __name__,
#          built-in types are classes (int, str, list, tuple, dict, set)
# THEME  : Firewall, sessions, IP addresses
# ==============================================================


# ---------- 1. Normal method is NOT called automatically ----------
class Firewall:
    def setup(self):
        print("setup() called manually")

fw_test = Firewall()     # object created, setup() NOT called
fw_test.setup()          # we must call it ourselves


# ---------- 2. __init__ = CONSTRUCTOR (called automatically) ----------
class Firewall2:
    # Runs automatically when the object is created
    def __init__(self, name, default_policy="DENY"):   # default value
        self.name = name
        self.default_policy = default_policy
        print(f"Firewall {self.name} created")

fw1 = Firewall2("FW-Pune", "ALLOW")   # __init__ runs automatically
fw2 = Firewall2("FW-Mumbai")          # uses default policy 'DENY'
print(fw1.name, fw1.default_policy)   # FW-Pune ALLOW
print(fw2.name, fw2.default_policy)   # FW-Mumbai DENY

# Missing required argument -> TypeError
try:
    Firewall2()
except TypeError as e:
    print("Error:", e)

print(Firewall2.__name__)             # Firewall2 -> class name (pre-defined attribute)


# ---------- 3. __str__ : what print() shows for an object ----------
class IPAddress:
    def __init__(self, addr):
        self.addr = addr

    def __str__(self):
        # MUST return a string
        return self.addr

ip = IPAddress("192.168.1.10")
print(ip)          # calls __str__ -> 192.168.1.10
print(str(ip))     # same result

class BadIP:
    def __init__(self, last_octet):
        self.last_octet = last_octet

    def __str__(self):
        return self.last_octet        # returns an int -> error

try:
    print(BadIP(45))
except TypeError as e:
    print("Error:", e)                # __str__ returned non-string (type int)


# ---------- 4. __del__ : destructor (called when object is deleted) ----------
class Session:
    def __init__(self, sid):
        self.sid = sid
        print(f"Session {sid} opened")

    def __del__(self):
        print(f"Session {self.sid} closed")

s = Session("VPN-01")
del s                                  # triggers __del__


# ---------- 5. Built-in types are CLASSES too ----------
i = 15              # literal style
j = int(15)         # class (OOP) style
print(i, type(i))   # 15 <class 'int'>
print(j, type(j))   # 15 <class 'int'>

s1 = 'Hello'
s2 = str('Hello')
print(s1, type(s1))
print(s2, type(s2))

print(int())        # 0   -> default value
print(list())       # []
print(tuple())      # ()
print(dict())       # {}
empty_set = set()
print(type(empty_set), len(empty_set))   # <class 'set'> 0


# ---------- 6. Practical use: set keeps only UNIQUE values ----------
seen_ips = set()
for ip_addr in ["10.0.0.1", "10.0.0.2", "10.0.0.1"]:
    seen_ips.add(ip_addr)
print("Unique IPs:", seen_ips, "count =", len(seen_ips))   # count = 2


# ---------- 7. Practical use: dict() constructor with keyword arguments ----------
device_info = dict(hostname="r1", ip="10.0.0.1", vendor="Cisco")
print(device_info)
print(device_info["ip"])     # 10.0.0.1
