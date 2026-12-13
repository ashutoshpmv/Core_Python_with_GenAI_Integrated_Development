# ==============================================================
# FILE 1: 01_lambda_generators_map.py
# TOPICS : lambda, list comprehension, map(), generators (yield),
#          next(), StopIteration, for-loop and list() on generators
# THEME  : Ping RTTs, TCP handshake packets, IP ranges
# ==============================================================


# ---------- 1. LAMBDA (unnamed / anonymous function) ----------
# Syntax: lambda arguments : expression
# Use it for tiny one-line functions you don't need to name.

ms_to_sec = lambda ms: ms / 1000               # stored in a variable
print("150 ms =", ms_to_sec(150), "sec")       # 150 ms = 0.15 sec

print("Double of 21 =", (lambda x: x * 2)(21)) # used directly -> 42


# ---------- 2. LIST COMPREHENSION (loop + append in one line) ----------
rtt_ms = [12, 85, 230, 45, 310]                # ping round-trip times (ms)

# (a) Normal way: empty list + loop + append
slow_normal = []
for rtt in rtt_ms:
    if rtt > 100:
        slow_normal.append(rtt)

# (b) List comprehension: [expression for item in collection if condition]
slow_comp = [rtt for rtt in rtt_ms if rtt > 100]

print("Slow pings (normal)       :", slow_normal)   # [230, 310]
print("Slow pings (comprehension):", slow_comp)     # [230, 310]


# ---------- 3. MAP(function, collection) ----------
# map() returns an iterator (generator-like). Wrap it in list() to see values.
jittered = list(map(lambda x: x + 100, [10, 20, 30, 40, 50]))
print("RTT + 100 ms:", jittered)                    # [110, 120, 130, 140, 150]

ports = list(map(int, ["80", "443", "8080"]))       # convert strings to ints
print("Port numbers:", ports)                       # [80, 443, 8080]


# ---------- 4. GENERATOR FUNCTION (uses yield) ----------
# A function that contains 'yield' returns a GENERATOR.
# It produces one value at a time and remembers where it stopped.

def tcp_handshake():
    yield "SYN"                          # client -> server
    yield "SYN-ACK"                      # server -> client
    yield "ACK"                          # client -> server
    yield ("DATA", "GET /index.html")    # tuple packet
    yield ["FIN", "FIN-ACK"]             # list packet

print(type(tcp_handshake))     # <class 'function'>  -> the function itself
print(type(tcp_handshake()))   # <class 'generator'> -> calling it gives a generator


# ---- Way 1: next() one value at a time ----
gen = tcp_handshake()
print(next(gen))   # SYN
print(next(gen))   # SYN-ACK
print(next(gen))   # ACK
print(next(gen))   # ('DATA', 'GET /index.html')
print(next(gen))   # ['FIN', 'FIN-ACK']

# After the last yield, next() raises StopIteration
try:
    print(next(gen))
except StopIteration:
    print("No more packets - generator exhausted")


# ---- Way 2: for loop (StopIteration is handled automatically) ----
gen = tcp_handshake()            # new generator (the old one is used up)
for packet in gen:
    print(packet)


# ---- Way 3: type-cast to list ----
gen = tcp_handshake()
print(list(gen))                 # all packets in one list


# ---------- 5. Generator for large data (lazy evaluation) ----------
# Yields IPs one by one instead of storing them all in memory.
# Useful when scanning a huge subnet.
def ip_range(prefix, how_many):
    for host in range(1, how_many + 1):
        yield f"{prefix}.{host}"

for ip in ip_range("192.168.1", 3):
    print("Scanning", ip)
