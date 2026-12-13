"""
04_dictionaries.py
==================
TOPIC : DICT -> key:value pairs, access, KeyError, iteration, modify vs add,
        pop(), `in` on keys, building a dict with a while loop,
        real-world uses of dicts.
THEME : Computer Networks (device inventory, HTTP form data, env variables)

Quick notes
-----------
* dict  -> collection of  key : value  pairs, written with { }
* NOT index based (you access a value using its KEY)
* MUTABLE
* keys must be UNIQUE (a repeated key overwrites the old value),
  values may be duplicated
* Where do dicts appear in real life?
    - OS environment variables (os.environ)
    - System property / metadata
    - Web scraping, online form data  ( <input name="n1"> typed "leo" -> {'n1': 'leo'} )
    - JSON objects
"""

# ---------------------------------------------------------------
# 1. Create + access
# ---------------------------------------------------------------
router = {"id": 1, "hostname": "edge-r1", "vendor": "Cisco"}
print(type(router), len(router))        # <class 'dict'> 3

print(router["hostname"])               # dictName['key'] -> value
try:
    print(router["Hostname"])           # keys are CASE-SENSITIVE
except KeyError as err:
    print("KeyError ->", err)

# safer alternative: .get() returns None (or a default) instead of an error
print(router.get("Hostname"))                    # None
print(router.get("model", "unknown-model"))      # default value

# ---------------------------------------------------------------
# 2. Looping
# ---------------------------------------------------------------
for key in router:                      # loop gives KEYS
    print("key   :", key)

for key in router:                      # use key to fetch VALUE
    print("value :", router[key])

for key in router:
    print(f"{key} - {router[key]}")

# ---------------------------------------------------------------
# 3. Modify vs Add  (same syntax!)
#      dictName[oldKey] = newValue   -> MODIFY (key exists)
#      dictName[newKey] = value      -> ADD    (key is new)
# ---------------------------------------------------------------
cfg = {"K1": 100, "K2": 1.44, "K3": "demoA", "K4": True}
cfg["K2"] = "/etc/networks"             # modification
cfg["K5"] = "10.20.30.40"               # adding new data
print(cfg)

# ---------------------------------------------------------------
# 4. Delete: dictName.pop(key) -> returns the removed value
# ---------------------------------------------------------------
removed = cfg.pop("K3")
print("removed:", removed)
print(cfg)

# ---------------------------------------------------------------
# 5. Membership: 'key' in dictName  -> checks KEYS only
# ---------------------------------------------------------------
print("K1" in cfg)    # True
print("K3" in cfg)    # False (already popped)

# ---------------------------------------------------------------
# 6. TASK: build a dict from user input; reject duplicate IDs
#    (simulated input so the file runs without typing)
# ---------------------------------------------------------------
SIMULATED_INPUT = iter(["D1", "SSD1", "D1", "D2", "HDD", "D2",
                        "R1", "router", "C1", "camera", "A1", "AP1"])

def read(prompt):
    value = next(SIMULATED_INPUT)       # replace with input(prompt) to type
    print(f"{prompt}{value}")
    return value

devices = {}
print(f"\nNo.of devices: {len(devices)}")
count = 0
while count < 5:
    dev_id = read("Enter a device ID: ")
    if dev_id in devices:               # keys must be unique
        print(f"Sorry, the device {dev_id} already exists")
        continue
    devices[dev_id] = read("Enter a device name: ")   # add new key:value
    count += 1

print(f"\nNo.of devices: {len(devices)}")
for k in devices:
    print(f"{k} - {devices[k]}")

# ---------------------------------------------------------------
# 7. Dict whose values are different collection types
#    access pattern -> dict[key][nestedIndexOrKey]
# ---------------------------------------------------------------
site = {
    "eid":    [101, 102, 103],                              # list
    "ename":  ["Mr.A", "Mr.B", "Mr.C"],                     # list
    "edept":  ("sales", "prod", "devops"),                  # tuple
    "eplace": {"p1": "pune", "p2": "bglore", "p3": "hyd"},  # dict
}
print()
print(site["eid"][0])          # 101
print(site["ename"][0])        # Mr.A
print(site["edept"][0])        # sales
print(site["eplace"]["p3"])    # hyd

# ---------------------------------------------------------------
# 8. GenAI example - a single chat message sent to an LLM API is a dict
# ---------------------------------------------------------------
message = {"role": "user", "content": "Explain DNS in one line"}
message["temperature"] = 0.2               # add new key
message["role"] = "system"                 # modify existing key
print("\nLLM message:", message)
