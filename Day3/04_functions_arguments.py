"""
04_functions_arguments.py
=========================
TOPIC : FUNCTIONS -> definition vs call, code reuse, required arguments,
        default arguments, keyword arguments, argument-order rule, help().
THEME : Computer Networks (reusable file/log readers, ping/port helpers)

Quick notes
-----------
* function = a named code block (set of statements) that is REUSABLE
* 1) definition :  def functionName():      <- `def` is a keyword
* 2) call       :  functionName()           <- runs the definition
* a definition does NOTHING until it is called
"""

from pathlib import Path

# sample log files so the demos below have something real to read
LAB = Path(__file__).parent / "lab_files"
LAB.mkdir(exist_ok=True)
R1 = str(LAB / "router1.log")
R2 = str(LAB / "router2.log")
with open(R1, "w") as f:
    f.write("router1: interface eth0 is UP\nrouter1: BGP session established\n")
with open(R2, "w") as f:
    f.write("router2: interface eth1 is DOWN\nrouter2: OSPF neighbour lost\n")

# ---------------------------------------------------------------
# 1. Without a function: the same code repeated again and again
# ---------------------------------------------------------------
with open(R1) as fobj:
    first = fobj.readline()
print("repeat-1:", first.strip())
print("other operation-1")
with open(R1) as fobj:
    first = fobj.readline()
print("repeat-2:", first.strip())

# ---------------------------------------------------------------
# 2. With a function: write once, call many times
# ---------------------------------------------------------------
def show_first_line():
    with open(R1) as fobj:
        print("first line:", fobj.readline().strip())

show_first_line()
print("other operation-1")
show_first_line()
print("End of the line")

# ---------------------------------------------------------------
# 3. Function WITH a parameter - one function, many files
# ---------------------------------------------------------------
def show_first_line_of(fname):              # fname = parameter
    with open(fname) as fobj:
        print(f"[{fname.split('/')[-1]}]", fobj.readline().strip())

show_first_line_of(R1)                      # argument = the value we pass
show_first_line_of(R2)                      # same function, different file

# ---------------------------------------------------------------
# 4. REQUIRED (positional) arguments
# ---------------------------------------------------------------
def connect(host, port):
    print("host =", host, "| port =", port)

connect("10.0.0.1", 22)
connect("router", True)                     # any type is allowed
connect([], [])

# Wrong number of arguments -> TypeError
for bad_call in (lambda: connect(),
                 lambda: connect("10.0.0.1"),
                 lambda: connect(1, 2, 3)):
    try:
        bad_call()
    except TypeError as err:
        print("TypeError ->", err)

# ---------------------------------------------------------------
# 5. DEFAULT arguments  (used when the caller does not pass a value)
# ---------------------------------------------------------------
def ping(host="127.0.0.1", count=4):
    print(f"ping {host} -c {count}")

ping()                  # both defaults
ping("8.8.8.8")         # count default
ping("1.1.1.1", 10)     # both supplied

# ---------------------------------------------------------------
# 6. RULE: non-default parameters must come BEFORE default ones
#    def f1(a1, a2, a3, a4=True, a5):   -> SyntaxError
# ---------------------------------------------------------------
def ok(a1, a2, a3, a4=True, a5="data"):     # valid
    print("OK")
ok(10, 20, 30)

try:
    compile("def bad(a1, a4=True, a5): pass", "<demo>", "exec")
except SyntaxError as err:
    print("SyntaxError ->", err.msg)

# ---------------------------------------------------------------
# 7. Built-in functions are the same idea - learn them with help()
#    L.pop(index=-1) -> index has a DEFAULT, so pop() removes the last
# ---------------------------------------------------------------
L = []
L.append("data1")                # exactly 1 required argument
L.append(["D1", "D2"])           # the argument can be a whole list
try:
    L.append()                   # 0 args -> TypeError
except TypeError as err:
    print("append() ->", err)
try:
    L.append("D1", "D2")         # 2 args -> TypeError
except TypeError as err:
    print("append() ->", err)

L.pop(1)
L.pop()
try:
    L.pop(1, 2)                  # pop takes at most 1 argument
except TypeError as err:
    print("pop() ->", err)

import re
help(re.search)                  # prints signature + description

# ---------------------------------------------------------------
# 8. KEYWORD arguments - pass by NAME (order no longer matters)
# ---------------------------------------------------------------
protocols = ["csh", "tcsh", "ash", "psh", "bash"]
protocols.sort()
print(protocols)                         # alphabetical
protocols.sort(reverse=True)             # keyword argument
print(protocols)

ping(count=2, host="9.9.9.9")            # keyword order is free
for var in ["D1", "D2", "D3"]:
    print(var, end=" ")                  # end= is also a keyword argument
print()

# ---------------------------------------------------------------
# 9. GenAI example - a reusable "ask the model" helper with defaults
# ---------------------------------------------------------------
def build_request(prompt, model="demo-llm", temperature=0.7, max_tokens=256):
    return {"model": model, "prompt": prompt,
            "temperature": temperature, "max_tokens": max_tokens}

print(build_request("Explain DHCP"))
print(build_request("Explain DHCP", temperature=0.1, max_tokens=64))
