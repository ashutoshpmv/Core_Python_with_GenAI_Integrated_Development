"""
05_nested_dicts_pprint.py
=========================
TOPIC : Combinations with dict  ->  list of dict, dict of list, dict of dict,
        deeply nested data, and pprint for readable output.
THEME : Computer Networks (hosts / VMs / routers) + GenAI chat history

Quick notes
-----------
* list of dict  : many records, each record is a dict   [ {..}, {..} ]
* dict of list  : each key holds a column of data       { 'k': [..], 'k2': [..] }
* dict of dict  : look up a record directly by its key  { 'VM1': {..}, 'VM2': {..} }
* pprint.pprint() prints big nested data in a neat, indented layout
"""

import pprint   # built-in module (see 07_sets_and_modules.py for modules)

# ---------------------------------------------------------------
# 1. LIST OF DICT  [ {}, {}, {} ]
# ---------------------------------------------------------------
routers = [
    {"id": "R1", "name": "routerA", "config": "/etc/f1"},
    {"id": "R2", "name": "routerB", "config": "/etc/f2"},
    {"id": "R3", "name": "routerC", "config": "/etc/f3"},
]
print(type(routers))                        # Q1. type of devices -> list
print(routers[1]["config"])                 # Q2. display /etc/f2
routers[2]["config"] = "/etc/lib/f3.cfg"    # Q3. modify one value
for r in routers:                           # Q4. add a new key to EVERY record
    r["device_status"] = True
pprint.pprint(routers)

# [index][key]  -> list of dict        |   [key][index] -> dict of list
dict_of_list = {"config": ["/etc/f1", "/etc/f2", "/etc/f3"]}
list_of_dict = [{"config": "/etc/f1"}, {"config": "/etc/f2"}, {"config": "/etc/f3"}]
print(dict_of_list["config"][1])            # /etc/f2
print(list_of_dict[1]["config"])            # /etc/f2   (same answer, different shape)

# ---------------------------------------------------------------
# 2. Instance-Host inventory : LIST OF DICT, then append a new host
# ---------------------------------------------------------------
hosts = [
    {"os": "RHL8", "config": "vm.cfg", "IP": "10.20.30.40", "port": 9091},
    {"os": "RHL9", "config": "vm.cfg", "IP": "10.20.30.50", "port": 9092},
]
hosts.append({"os": "OL8", "config": "vm.cfg", "IP": "10.20.33.33", "port": 5051})
print("\nTotal hosts:", len(hosts))

# ---------------------------------------------------------------
# 3. DICT OF LIST (column-wise storage)
# ---------------------------------------------------------------
hosts_cols = {
    "os":   ["RHL8", "RHL9", "OL8"],
    "IP":   ["10.20.30.40", "10.20.30.50", "10.20.33.33"],
    "port": [9091, 9092, 5051],
}
print("2nd host IP:", hosts_cols["IP"][1])

# ---------------------------------------------------------------
# 4. DICT OF DICT (lookup by name) - built step by step
# ---------------------------------------------------------------
vm_hosts = {}
vm_hosts["VM1"] = {"os": "RHL8", "config": "vm.cfg", "IP": "10.20.30.40", "port": 9091}
vm_hosts["VM2"] = {"os": "RHL9", "config": "vm.cfg", "IP": "10.20.30.50", "port": 9092}
vm_hosts["VM3"] = {"os": "OL8",  "config": "vm.cfg", "IP": "10.20.30.60", "port": 9093}
print("\nVM2 port:", vm_hosts["VM2"]["port"])    # dict[key][key]
pprint.pprint(vm_hosts)        # pprint also sorts keys alphabetically

# ---------------------------------------------------------------
# 5. Deeply nested structure - read it layer by layer
# ---------------------------------------------------------------
d = {}
d["K1"] = [{"K1": ["url1", "url2", "url3", "url4"], "K2": {"K1": ["D1", "D2"]}}]
d["K2"] = 100
d["K3"] = {"K1": {"K1": {"K1": ["bash", "ksh"]}}}
print("\nplain print (hard to read):")
print(d)
print("pprint (easy to read):")
pprint.pprint(d)
pprint.pprint(d["K1"])                       # pretty print just one key
print(d["K3"]["K1"]["K1"]["K1"][1])          # walk down -> 'ksh'
print(d["K1"][0]["K2"]["K1"][0])             # list -> dict -> dict -> list -> 'D1'

# ---------------------------------------------------------------
# 6. GenAI example - chat history = LIST OF DICT (exactly what LLM APIs use)
# ---------------------------------------------------------------
chat_history = [
    {"role": "system",    "content": "You are a network assistant."},
    {"role": "user",      "content": "What is a subnet mask?"},
    {"role": "assistant", "content": "It splits an IP into network and host parts."},
]
chat_history.append({"role": "user", "content": "Give an example."})
print("\nTurns so far:", len(chat_history))
for turn in chat_history:
    print(f"  {turn['role']:<9}: {turn['content']}")
