"""
01_dict_methods_recap.py
========================
TOPIC : Dict recap + dict methods  ->  get(), setdefault(), keys(), values(),
        items(), pop(), looping with key/value unpacking.
THEME : Computer Networks (interface settings) + GenAI (LLM model settings)

Quick notes
-----------
* d['key']        -> value, but raises KeyError if the key is missing
* d.get('key')    -> value, or None (or your default) if the key is missing
* d.setdefault()  -> adds the key ONLY if it is missing (never overwrites)
* keys()/values()/items() return "view" objects - wrap in list() to get a list
"""

# ---------------------------------------------------------------
# 1. Recap: dict[key] and the KeyError (keys are CASE-SENSITIVE)
# ---------------------------------------------------------------
iface = {"name": "eth0", "speed": "1Gbps"}
print(iface["name"])                       # eth0
try:
    print(iface["Name"])                   # wrong case -> KeyError
except KeyError as err:
    print("KeyError ->", err)

# ---------------------------------------------------------------
# 2. dictName.get(inputKey) -> Value / None   (no crash!)
# ---------------------------------------------------------------
print(iface.get("name"))                   # eth0
print(iface.get("Name"))                   # None
print(iface.get("mtu", 1500))              # 2nd argument = default value

# ---------------------------------------------------------------
# 3. Adding new data - two ways
#      dictName['newKey'] = value           -> add OR overwrite
#      dictName.setdefault('newKey', value) -> add ONLY if key is missing
# ---------------------------------------------------------------
iface["status"] = "up"                     # way 1
iface.setdefault("duplex", "full")         # way 2 -> key was missing, so added
iface.setdefault("speed", "10Gbps")        # key exists -> NOT changed!
print(iface)                               # speed is still '1Gbps'

# ---------------------------------------------------------------
# 4. keys(), values(), items()
# ---------------------------------------------------------------
for key in iface:                          # looping a dict gives KEYS
    print(key, end=" ")                    # end=' ' keeps output on one line
print()

print(iface.keys())                        # dict_keys([...])
print(iface.values())                      # dict_values([...])
print(iface.items())                       # dict_items([(k, v), (k, v)...])
print(list(iface.keys()))                  # typecast view -> list

# items() gives (key, value) tuples -> unpack them straight in the loop
for key, value in iface.items():
    print(f"{key:<8} = {value}")

# ---------------------------------------------------------------
# 5. pop(inputKey) -> returns the removed value
# ---------------------------------------------------------------
removed = iface.pop("duplex")
print("removed:", removed, "| now:", iface)

# ---------------------------------------------------------------
# 6. GenAI example - fill in missing LLM settings without overwriting
# ---------------------------------------------------------------
user_settings = {"model": "demo-llm", "temperature": 0.2}
user_settings.setdefault("temperature", 0.9)    # user value is kept
user_settings.setdefault("max_tokens", 512)     # missing -> default added
print("LLM settings:", user_settings)
print("top_p        :", user_settings.get("top_p", "not set"))
