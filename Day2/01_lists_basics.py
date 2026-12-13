"""
01_lists_basics.py
==================
TOPIC : Python LIST  -> indexing, slicing, looping, membership, mutability,
        add / modify / delete, string immutability, input-loop task.
THEME : Computer Networks  (managing a list of network devices)

Quick notes
-----------
* list  -> ordered collection, can hold DIFFERENT types, written with [ ]
* index based (0,1,2... and negative -1,-2...), slicing works too
* MUTABLE -> we can add / modify / delete items after creation
"""

# ---------------------------------------------------------------
# 1. Initialization + creating a list
# ---------------------------------------------------------------
device_name = "Router-R1"      # str
device_cost = 25999.50         # float
device_id = 101                # int
device_up = True               # bool

# A list can hold mixed types: [name, cost, id, status]
device_info = [device_name, device_cost, device_id, device_up]
print("type  :", type(device_info))   # <class 'list'>
print("length:", len(device_info))    # 4

# ---------------------------------------------------------------
# 2. Indexing & slicing   listName[index] -> value
#    IndexError -> index out of range | NameError -> variable not defined
# ---------------------------------------------------------------
print("first item  :", device_info[0])     # 'Router-R1'
print("last item   :", device_info[-1])    # True  (negative index = from the end)
print("last two    :", device_info[-2:])   # [101, True]  (slicing)

# ---------------------------------------------------------------
# 3. Looping (iteration)
# ---------------------------------------------------------------
for item in device_info:
    print("  item ->", item)

# A string is also iterable (character by character)
for ch in "ping":
    print("  char ->", ch)

# ---------------------------------------------------------------
# 4. Membership operator  `in`  -> returns bool
# ---------------------------------------------------------------
print("'i' in 'ping'            :", "i" in "ping")
protocols = ["http", "https", "ftp", "ssh", "dns"]
print("'ssh' in protocols       :", "ssh" in protocols)
print("'telnet' in protocols    :", "telnet" in protocols)

# ---------------------------------------------------------------
# 5. RECAP: str is IMMUTABLE, list is MUTABLE
# ---------------------------------------------------------------
ip = "192.168.1.1"
try:
    ip[0] = "1"                       # TypeError: str doesn't support item assignment
except TypeError as err:
    print("str is immutable ->", err)

# str methods never change the original, they RETURN a new string
msg = "model uses tcp"
print(msg.replace("tcp", "udp"))      # new string
print(msg)                            # original unchanged!
msg = msg.replace("tcp", "udp")       # re-assign to keep the change
print(msg)

# ---------------------------------------------------------------
# 6. Modify / delete items in a list (mutable)
# ---------------------------------------------------------------
ports = ["P1", "P2", 8080, 44.5, True, "P3"]
ports[1] = "Port-Updated"             # modify : listName[oldIndex] = newValue
print("after modify :", ports)

del ports[1]                          # delete : del listName[index]  -> returns None
print("after del    :", ports)

removed = ports.pop(1)                # pop(index) -> returns the removed value
print("popped value :", removed, "| list now:", ports)
last = ports.pop()                    # pop() with no index -> removes LAST item
print("popped last  :", last, "| list now:", ports)

# del on whole variable works; del on a string index fails
word = "hello"
del word                              # OK - deletes the variable itself

# ---------------------------------------------------------------
# 7. Add items: append() adds at END, insert(index, value) adds at POSITION
#    Both return None (they modify the list in place)
# ---------------------------------------------------------------
os_list = ["Cisco-IOS", "JunOS"]
os_list.append("Arista-EOS")
os_list.append("MikroTik")
os_list.insert(1, "Huawei-VRP")       # insert at index 1
print("os_list:", os_list)

# ---------------------------------------------------------------
# 8. TASK: read 5 device names, reject duplicates, show them
#    (uses while loop + input + append + `in` + continue + for loop)
#    SIMULATED_INPUT lets the file run without typing; set to None
#    to type real values from the keyboard.
# ---------------------------------------------------------------
SIMULATED_INPUT = iter(["router", "router", "switch", "hub", "switch",
                        "firewall", "hub", "access-point"])

def read_name(prompt):
    """Reads from keyboard OR from the simulated list above."""
    if SIMULATED_INPUT is None:
        return input(prompt)
    value = next(SIMULATED_INPUT)
    print(f"{prompt}{value}   (simulated)")
    return value

devices = []                                           # empty list
print(f"\nNo.of devices: {len(devices)}")              # 0

count = 0
while count < 5:                                       # limit is 5
    dname = read_name("Enter a device name: ")
    if dname in devices:                               # duplicate check
        print(f"Sorry, the device {dname} already exists")
        continue                                       # skip count += 1
    devices.append(dname)
    count = count + 1

print(f"\nNo.of devices: {len(devices)}")              # 5
print("List of devices:-")
for d in devices:
    print("  ", d)

# ---------------------------------------------------------------
# 9. GenAI example - list of chat messages to be sent to an LLM
# ---------------------------------------------------------------
prompt_tokens = ["Explain", "TCP", "handshake", "simply"]
prompt_tokens.append("please")
print("\nPrompt sent to LLM:", " ".join(prompt_tokens))
print("Token count       :", len(prompt_tokens))
