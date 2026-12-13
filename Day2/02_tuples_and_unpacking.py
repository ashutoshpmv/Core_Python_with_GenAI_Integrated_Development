"""
02_tuples_and_unpacking.py
==========================
TOPIC : TUPLE, single-element tuple trap, multiple initialization,
        unpacking, split(), join(), title()/upper(), for..else,
        typecasting list <-> tuple.
THEME : Computer Networks (network device records, config files)

Quick notes
-----------
* tuple -> ordered, index based, can hold mixed types, written with ( )
* IMMUTABLE -> can NOT add/modify/delete items once created
* list [ ] = mutable  |  tuple ( ) = immutable
"""

# ---------------------------------------------------------------
# 1. Creating tuples
# ---------------------------------------------------------------
print(type([]), type(()))                       # list vs tuple

switch_info = ("Catalyst-9300", "48-Port", 4590.32, True)
print(type(switch_info), len(switch_info))      # <class 'tuple'> 4

# indexing & slicing work exactly like lists
print(switch_info[0])       # first
print(switch_info[-1])      # last
print(switch_info[-2:])     # last two -> (4590.32, True)

for value in switch_info:   # iteration
    print("  ->", value)

# ---------------------------------------------------------------
# 2. Tuple creation TRAPS (very common exam / interview question)
# ---------------------------------------------------------------
t1 = ()                     # empty tuple
t2 = (10)                   # NOT a tuple! just int 10 in brackets
t3 = (10,)                  # single-element tuple -> comma is a MUST
t4 = 10, 20                 # brackets are optional; the COMMA makes the tuple
for name, var in [("t1", t1), ("t2", t2), ("t3", t3), ("t4", t4)]:
    print(name, "->", type(var))

# ---------------------------------------------------------------
# 3. Multiple initialization / UNPACKING
#    var1, var2, var3 = value1, value2, value3
# ---------------------------------------------------------------
port, protocol, bandwidth = 443, "https", "100Mbps"
print("port =", port, "| protocol =", protocol, "| bandwidth =", bandwidth)

# Unpack a LIST (works for tuple too). Count of variables must match items.
server = ["web01", "nginx", "mumbai", 1000]
sname, ssoftware, slocation, scost = server
print(sname, ssoftware, slocation, scost)

# ---------------------------------------------------------------
# 4. split()  : one string  -> list of many values
#    join()   : list        -> one string
# ---------------------------------------------------------------
log_line = "101,eth0,UP,10.0.0.1,1000"
print(type(log_line), len(log_line))
parts = log_line.split(",")                 # ['101','eth0','UP','10.0.0.1','1000']
print(parts)

# split + unpack in one step
iface_id, iface, state, ip, speed = log_line.split(",")
print(f"Interface {iface} has IP {ip} and is {state}")

# numbers from split() are STRINGS -> convert with int()/float()
tax = int(speed) * 0.18
print("Tax:", tax, "| Gross:", tax + int(speed))

fields = ["Demo1", "root", "8th Dec 2026"]
print(",".join(fields))                     # 'Demo1,root,8th Dec 2026'

# ---------------------------------------------------------------
# 5. Tuple of strings + for..else + title()/upper()
#    (else block of a for loop runs when loop finishes WITHOUT break)
# ---------------------------------------------------------------
records = (
    "101,raj,core-router,pune,1000",
    "102,tom,firewall,bglore,2000",
    "103,leo,load-balancer,mumbai,3000",
    "104,shan,core-router,hyd,4000",
    "105,bibu,proxy,chennai,5000",
)
total = 0
for rec in records:
    eid, ename, edevice, ecity, ecost = rec.split(",")
    print(f"Engineer: {ename.title():<6} Device: {edevice:<15} City: {ecity.upper()}")
    total = total + int(ecost)
else:                                       # runs once after the loop ends
    print("-" * 45)
    print(f"\tSum of device cost is: {total}")
    print("-" * 45)

# ---------------------------------------------------------------
# 6. Tuple is immutable -> typecast to list, edit, typecast back
# ---------------------------------------------------------------
config_files = ("/etc/hosts", "/etc/resolv.conf", "/etc/network", "/etc/ssh")

temp = list(config_files)                   # tuple -> list
removed = temp.pop(1)                       # delete 1st index
temp.append("C:\\Windows\\System32\\drivers\\etc\\hosts")   # add new config
temp[0] = "/etc/hosts.bak"                  # modify 0th index
config_files = tuple(temp)                  # list -> tuple
print("removed :", removed)
print("updated :", config_files)

# ---------------------------------------------------------------
# 7. GenAI example - model settings that must NOT change at runtime
# ---------------------------------------------------------------
MODEL_CONFIG = ("gpt-style-llm", 0.7, 1024)   # (model, temperature, max_tokens)
model, temperature, max_tokens = MODEL_CONFIG  # unpacking
print(f"Model={model}, temp={temperature}, max_tokens={max_tokens}")
try:
    MODEL_CONFIG[1] = 0.9                       # immutable -> TypeError
except TypeError as err:
    print("Cannot change tuple ->", err)
