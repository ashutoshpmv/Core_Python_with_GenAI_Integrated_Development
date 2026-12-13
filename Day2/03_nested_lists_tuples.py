"""
03_nested_lists_tuples.py
=========================
TOPIC : Multi-Dimensional (MD) collections
        List of List, List of Tuple, Tuple of List, Tuple of Tuple
THEME : Computer Networks (server inventory / routing table)

Quick notes
-----------
* Outer container decides if you can ADD/REMOVE rows
* Inner container decides if you can MODIFY a row
        [ [] , [] ]  -> add rows  YES | edit rows YES
        [ () , () ]  -> add rows  YES | edit rows NO
        ( [] , [] )  -> add rows  NO  | edit rows YES (inner list mutable)
        ( () , () )  -> add rows  NO  | edit rows NO
* Access pattern -> outer[row][column]
"""

# ---------------------------------------------------------------
# 1. LIST OF LIST  [[],[],[]]
# ---------------------------------------------------------------
srv1 = ["Ubuntu", "bash", "root", "16GB-RAM", "i5"]
srv2 = ["Debian", "ksh", "userA", "8GB-RAM", "i3"]
srv3 = ["CentOS", "tcsh", "userB", "8GB-RAM", "i7"]
infra = [srv1, srv2, srv3]
print(infra)

print(infra[0])         # whole first server
print(infra[0][0])      # 'Ubuntu'
print(infra[0][-1])     # 'i5'  (negative index inside inner list)

# TASK: upgrade RAM of server 2, add SSD to server 3, add a brand-new server
infra[1][3] = "16GB-RAM"                       # same as infra[1][-2]
infra[2].append("550GB-SSD")                   # grow an inner list
infra.append(["Fedora", "/bin/bash", "admin", "16GB-RAM", "i7", "systemd"])
print("\nAfter changes:")
for row in infra:
    print("  ", row)
print("No.of servers:", len(infra))             # 4

# ---------------------------------------------------------------
# 2. LIST OF TUPLE  [(),(),()]
#    rows can be added, but one row cannot be edited internally
# ---------------------------------------------------------------
r1 = ("10.0.0.0/24", "eth0", "192.168.1.1")
r2 = ("10.0.1.0/24", "eth1", "192.168.1.2")
routing_table = [r1, r2]
routing_table.append(("0.0.0.0/0", "eth2", "192.168.1.254"))   # default route
print("\nRouting table:")
for network, iface, gateway in routing_table:   # unpack tuple in the for loop
    print(f"  {network:<14} via {gateway:<14} dev {iface}")

try:
    routing_table[0][2] = "1.1.1.1"             # tuple inside -> error
except TypeError as err:
    print("Cannot edit inner tuple ->", err)

# ---------------------------------------------------------------
# 3. TUPLE OF LIST  ([],[])
#    outer fixed size, but inner lists can change
# ---------------------------------------------------------------
vlans = ([], [])                                # (active_vlans, blocked_vlans)
print("\nA:", len(vlans))                       # 2
for v in ("VLAN10", "VLAN20", "VLAN30"):
    vlans[0].append(v)                          # OK - inner list is mutable
vlans[0][1] = "VLAN99"                          # OK - modify inner item
print("B:", len(vlans))                         # still 2
print(vlans)

try:
    vlans[0] = ["new"]                          # replacing outer slot -> error
except TypeError as err:
    print("Cannot replace outer slot ->", err)

# ---------------------------------------------------------------
# 4. TUPLE OF TUPLE  ((),(),())  -> fully read-only
# ---------------------------------------------------------------
dns_servers = (
    ("Google", "8.8.8.8"),
    ("Cloudflare", "1.1.1.1"),
    ("Quad9", "9.9.9.9"),
)
print("\n2nd provider's IP:", dns_servers[1][1])   # 1.1.1.1

# ---------------------------------------------------------------
# 5. GenAI example - training samples as list of tuples (prompt, label)
# ---------------------------------------------------------------
dataset = [
    ("Block this IP address", "security"),
    ("Show interface status", "monitoring"),
]
dataset.append(("Configure VLAN 20", "configuration"))
for text, label in dataset:
    print(f"  [{label}] {text}")
