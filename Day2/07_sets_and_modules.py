"""
07_sets_and_modules.py
======================
TOPIC : SET (unique, unordered, set operations)  +  MODULES
        (import, sys.path, __pycache__, pip install, os, sys, os.system, os.popen)
THEME : Computer Networks (open ports, firewall rules, services) + GenAI (vocabulary)

SET quick notes
---------------
* unordered, NOT index based, NOT key:value, NO duplicates
* empty {} is a DICT -> use set() for an empty set
* mutable (add/remove) but items themselves must be immutable

MODULE quick notes
------------------
* module = an existing python file whose code you can reuse (json, requests, pprint...)
* import order: 1) is the module in sys.path?  2) if found, python (PVM) compiles
  it to bytecode  ab.py -> __pycache__/ab.pyc  and runs it
* ModuleNotFoundError -> module not in sys.path / not installed (pip install)
"""

import os
import sys
import tempfile

# ======================= PART A : SETS =========================
print(type({}))                        # <class 'dict'>   (NOT a set!)
print(type(set()))                     # <class 'set'>

# ---- 1. duplicates vanish ----
tags = {"K1", "K2", 10, 20, 10, 10, 20, "K1", "V1", "K2"}
print(type(tags), len(tags), tags)     # only 5 unique items, random order

# ---- 2. remove duplicates from a list using set() typecast ----
ip_log = ["10.0.0.1", "10.0.0.2", "10.0.0.2", "10.0.0.3", "10.0.0.1"]
print("total hits   :", len(ip_log))               # 5
print("unique IPs   :", set(ip_log))
print("as list again:", list(set(ip_log)))         # order not guaranteed

# ---- 3. add / update / remove / discard / pop ----
open_ports = {22, 80}
open_ports.add(443)                     # add ONE item
open_ports.update([8080, 3306, 443])    # add MANY items (443 ignored - duplicate)
print(open_ports)

s = {"D1", 10, 20, 30, 40, 50}
s.remove(10)       # remove -> KeyError if item is missing
s.discard(30)      # discard -> NO error if item is missing
s.discard(999)     # safe, nothing happens
popped = s.pop()   # pop -> removes & returns a RANDOM item (sets are unordered)
print("popped:", popped, "| left:", s)

# ---- 4. SET OPERATIONS ----
# operator   method                   meaning
#   |        union()                  everything from both
#   &        intersection()           common only
#   -        difference()             in first, not in second
#   ^        symmetric_difference()   in either, but NOT in both
fw_a = ["ssh", "http", "https", "dns"]            # services allowed on firewall A
fw_b = ["http", "https", "smtp", "ftp"]           # services allowed on firewall B
A, B = set(fw_a), set(fw_b)                       # typecast list -> set

print("union        A|B :", A | B)
print("union (method)   :", A.union(B))
print("intersection A&B :", A & B)                # common services
print("difference   A-B :", A - B)                # only on A
print("difference   B-A :", B - A)                # only on B  (order matters!)
print("symmetric    A^B :", A ^ B)                # on exactly one firewall

# GenAI example - unique vocabulary of a sentence
sentence = "the router sends the packet and the switch forwards the packet"
vocab = set(sentence.split())
print("\nvocabulary size:", len(vocab), "| words:", sorted(vocab))

# ======================= PART B : MODULES ======================
# Built-in / installed modules are already in sys.path
print("\nplatform :", sys.platform)               # 'linux', 'win32', 'darwin'
print("sys.path (first 2 folders searched):", sys.path[:2])

# ---- Create OUR OWN module file dynamically (like `notepad ab.py`) ----
# file: netconfig.py  ->  app = 'flask' , port = 5000
module_dir = tempfile.mkdtemp()
with open(os.path.join(module_dir, "netconfig.py"), "w") as f:
    f.write("app = 'flask'\nport = 5000\n")

# Not in sys.path yet -> import fails (like running p2.py from another folder)
try:
    import netconfig
except ModuleNotFoundError as err:
    print("Import failed ->", err)

# Add its folder to sys.path (the list python searches), then import works
sys.path.append(module_dir)
import netconfig                                   # sourcing / loading the file
print("netconfig.app  =", netconfig.app)           # <moduleName>.<member>
print("netconfig.port =", netconfig.port)
print("compiled cache :", os.path.exists(os.path.join(module_dir, "__pycache__")))

# Install third-party modules from the terminal (NOT inside python):
#   Windows       : pip install <moduleName>
#   Mac / Linux   : pip3 install <moduleName>

# ---- os module : talk to the operating system ----
print("\nos.system returns exit code:", os.system("echo hello-from-shell"))  # 0 = success
# os.system() just RUNS the command and prints it; os.popen() lets us CAPTURE output
obj = os.popen("uname -a" if sys.platform != "win32" else "ver")
print("captured output:", obj.read().strip())

# Networking use: capture a ping command's result (2>&1 also captures errors)
ping_flag = "-n" if sys.platform == "win32" else "-c"
result = os.popen(f"ping {ping_flag} 1 127.0.0.1 2>&1").read()
if "not found" in result or not result:
    print("ping command is not available on this machine")
else:
    print("loopback reachable:", "1 received" in result or "Received = 1" in result)

print("\n######### End of day 2 #########")
