"""
05_scope_and_return.py
======================
TOPIC : Variable SCOPE (local vs global, `global` keyword) and
        RETURN values (return, None, multiple values as a tuple,
        return inside if).
THEME : Computer Networks (app settings shared between functions)

Quick notes
-----------
* variable created INSIDE a function  -> LOCAL  (dies when function ends)
* variable created OUTSIDE            -> GLOBAL (visible everywhere for reading)
* to MODIFY / CREATE a global from inside a function use `global name`
* return sends a value back to the caller; no return -> function returns None
"""

# ---------------------------------------------------------------
# 1. `global` keyword - create globals from inside a function
# ---------------------------------------------------------------
def set_server():
    global app, port                 # declare them as global
    app = "fastApi"
    port = 8000

def show_server():                   # only READS the globals -> no keyword needed
    print("From show_server block:")
    print(f"App name {app} port:{port}")

def show_port():
    print(f"running port number:{port}")

set_server()                         # must run first, otherwise NameError
show_server()
show_port()

# ---------------------------------------------------------------
# 2. LOCAL variable is not visible outside
# ---------------------------------------------------------------
def get_app():
    my_app = "Flask-CRM"             # local variable
    return my_app                    # send the VALUE back to the caller

rv = get_app()
print("returned:", rv)
try:
    print(my_app)                    # NameError - it never existed outside
except NameError as err:
    print("NameError ->", err)

# ---------------------------------------------------------------
# 3. Function without return -> returns None
# ---------------------------------------------------------------
def no_return():
    v = 10

print(no_return() == None)           # True
print(no_return() is None)           # better style

# ---------------------------------------------------------------
# 4. Returning MULTIPLE values -> python packs them into a TUPLE
# ---------------------------------------------------------------
def primary_dns():
    return "8.8.8.8", "8.8.4.4"

result = primary_dns()
print(type(result), result)
dns1, dns2 = primary_dns()           # unpack the tuple
print("dns1 =", dns1, "| dns2 =", dns2)

# ---------------------------------------------------------------
# 5. return inside `if` - what if the condition is False?
#    The function ends without a return -> None is added to the list
# ---------------------------------------------------------------
def add_if_big(a):
    if a > 50:
        return a + 100               # no else -> otherwise returns None

L = []
for var in [51, 52, 53, 10, 20, 30]:
    r = add_if_big(var)
    L.append(r)
print(L[-3:])                        # [None, None, None]
print(L)                             # [151, 152, 153, None, None, None]

# FIX: return a value in BOTH paths
def add_if_big_fixed(a):
    if a > 50:
        return a + 100
    return a
print([add_if_big_fixed(v) for v in [51, 10]])

# ---------------------------------------------------------------
# 6. Shell commands inside python (notebook only):  ! cat /etc/networks
#    In a normal .py file use os.popen / subprocess instead
# ---------------------------------------------------------------
import os
print(os.popen("echo shell-command-inside-python").read().strip())

# ---------------------------------------------------------------
# 7. GenAI example - a function that returns (answer, tokens_used)
# ---------------------------------------------------------------
def fake_llm(prompt):
    answer = "A router forwards packets between networks."
    tokens = len(prompt.split()) + len(answer.split())
    return answer, tokens

reply, used = fake_llm("What does a router do")
print(f"answer={reply!r} tokens={used}")
