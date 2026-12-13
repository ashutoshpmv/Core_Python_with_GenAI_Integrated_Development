"""
08_lambda_and_list_comprehension.py
===================================
TOPIC : FUNCTIONAL PROGRAMMING (part 1)
        procedure style vs functional style, lambda (unnamed function),
        list comprehension (with if-else).
THEME : Computer Networks (adding latency, tax, parsing /etc/passwd) + GenAI

Functional programming topics
-----------------------------
 1. lambda   2. list comprehension   3. iterator, generator   4. map, filter
 (3 and 4 are in file 09)
"""

import math

# ---------------------------------------------------------------
# 1. Procedure style vs functional style
# ---------------------------------------------------------------
L = []
def add_100(a):
    return a + 100

for var in [10, 20, 30, 40, 50]:           # procedure style (many lines)
    r = add_100(var)
    L.append(r)
print(L)
print(list(map(lambda a: a + 100, [10, 20, 30, 40, 50])))   # functional style (1 line)

# ---------------------------------------------------------------
# 2. LAMBDA
#      * `lambda` is a python keyword
#      * unnamed (anonymous) function, normally ONE expression
#      * syntax:  lambda <list of args> : <basic operation>
#      * the expression's result is returned automatically (no `return`)
# ---------------------------------------------------------------
def add(a1, a2):                           # named function
    return a1 + a2
print(add(10, 20))                         # 30

f2 = lambda a1, a2: a1 + a2                # same thing, unnamed
print(f2(10, 20))                          # 30

# GST / tax example
def tax(a1):
    return a1 * 0.18
f4 = lambda a1: a1 * 0.18
print(tax(1500), f4(1500))                 # 270.0 270.0

# string method
to_upper = lambda a: a.upper()
print(to_upper("welcome"))                 # WELCOME

# comparison -> returns True / False
is_bigger = lambda a1, a2: a1 > a2
print(is_bigger(150, 45), is_bigger(45, 500))

# lambda calling a normal function (like a nested call) - use def for if/elif/else
def bandwidth_bonus(a):
    if a > 100 and a < 200:
        return a + 100
    elif a > 500 and a < 600:
        return a + 500
    else:
        return a + 1000

f7 = lambda a1: bandwidth_bonus(a1)
print(f7(150))                             # 250

# library function
FY = lambda a: math.sin(a)
print(FY(30))                              # -0.988...

# split an /etc/passwd line
FZ = lambda a: a.split(":")
print(FZ("root:x:0:0:bin:bash"))

# Where lambda shines: tiny "key" functions
servers = [("web", 80), ("ssh", 22), ("dns", 53)]
servers.sort(key=lambda item: item[1])     # sort by port number
print(servers)

# ---------------------------------------------------------------
# 3. LIST COMPREHENSION - build a list in ONE line
#      [value for iterable]
#      [value for iterable if condition]                    <- filter
#      [true_value if condition else false_value for iterable]
# ---------------------------------------------------------------
# normal way: for + append
L = []
for var in [10, 20, 30, 40, 50]:
    r = var + 100
    L.append(r)
print(L)

# comprehension: [ (2) value   for var in (1) iterable ]
print([var + 100 for var in [10, 20, 30, 40, 50]])

# with if / else:  normal way
L = []
for var in [10, 20, 30, 40, 50]:
    if var > 30:
        L.append(var + 100)
    else:
        L.append(var + 500)
print(L)                                   # [510, 520, 530, 140, 150]

# same with comprehension:
#   [ TRUE-block  if condition  else  FALSE-block   for var in iterable ]
print([var + 100 if var > 30 else var + 500 for var in [10, 20, 30, 40, 50]])

# only-if (filter) goes at the END
print([var for var in [10, 20, 30, 40, 50] if var > 30])    # [40, 50]

# ---------------------------------------------------------------
# 4. Networking + GenAI examples
# ---------------------------------------------------------------
latencies_ms = [12, 250, 33, 480, 20]
labels = ["SLOW" if ms > 100 else "OK" for ms in latencies_ms]
print(list(zip(latencies_ms, labels)))

ips = ["10.0.0.1", "192.168.1.5", "10.0.0.7"]
print([ip for ip in ips if ip.startswith("10.")])           # only the 10.x network

prompt = "  Explain   the OSI   model  "
clean = " ".join(prompt.split())            # remove extra spaces
make_tokens = lambda text: text.lower().split()
print(make_tokens(clean))                  # simple tokenizer for an LLM prompt
