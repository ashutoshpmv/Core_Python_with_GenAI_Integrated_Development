"""
09_iterators_generators_map_filter.py
=====================================
TOPIC : FUNCTIONAL PROGRAMMING (part 2)
        iterator (iter / next / StopIteration), file object as iterator,
        generator (yield), map(), filter().
THEME : Computer Networks (packet stream, log lines) + GenAI (token streaming)

Quick notes
-----------
* iterator  : an OBJECT that hands over one value at a time
                 s = 'hello'  ->  | h | e | l | l | o |   (pointer moves ->)
    iter(s)    creates it
    next(obj)  1) manual: next -> value ... raises StopIteration at the end
    for loop   2) automatic: handles next + StopIteration for us
    list(obj)  3) typecast: drains the whole iterator into a list
* generator : a FUNCTION that contains `yield`; calling it returns an iterator
    (values are produced lazily, one at a time - low memory)
* map(function, collection)    -> apply function to EVERY item
* filter(function, collection) -> KEEP items for which function returns True
"""

from pathlib import Path

# ---------------------------------------------------------------
# 1. Iterator - manual next()
# ---------------------------------------------------------------
s = "hello"
print(iter(s))                      # <str_ascii_iterator object ...>
obj = iter(s)
for _ in range(5):
    print(next(obj))                # h e l l o
try:
    print(next(obj))                # nothing left
except StopIteration:
    print("StopIteration -> iterator is exhausted")

# automatic: for loop  |  typecast: list()
obj = iter(s)
for var in obj:
    print(var, end=" ")
print()
print(list(iter(s)))                # ['h','e','l','l','o']

# ---------------------------------------------------------------
# 2. A FILE object is an iterator too (reads one line at a time)
# ---------------------------------------------------------------
LAB = Path(__file__).parent / "lab_files"
LAB.mkdir(exist_ok=True)
with open(str(LAB / "packets.log"), "w") as f:
    f.write("10.0.0.1 TCP 443\n10.0.0.2 UDP 53\n10.0.0.3 TCP 22\n")

fobj = open(str(LAB / "packets.log"))
for var in fobj:                    # no readlines() needed
    print(var.strip())
fobj.close()

fobj = open(str(LAB / "packets.log"))
print(list(fobj))                   # list(fileObject) == readlines()
fobj.close()

# Store file lines inside a dict
fobj = open(str(LAB / "packets.log"))
d = {}
d["PACKETS"] = list(fobj)
fobj.close()
print(d)

# ---------------------------------------------------------------
# 3. GENERATOR - function with `yield`
# ---------------------------------------------------------------
def f_return():
    return 10

def f_yield():
    yield 10

print(type(f_return), type(f_yield))        # both are plain functions
print(type(f_return()))                     # <class 'int'>
print(type(f_yield()))                      # <class 'generator'>

gen = f_yield()
print(gen)                                  # <generator object ...>
print(next(gen))                            # 10

# many yields - the function PAUSES at each yield and resumes on next()
def calc():
    n = 10
    yield n + 100
    yield n + 200
    yield "STDOUT", "STDERR"                # yield a tuple
    yield "D1", "D2", "D3"

for var in calc():
    print(var)                              # 110, 210, ('STDOUT','STDERR'), (...)
print(list(calc()))                         # all values in one list

# ---------------------------------------------------------------
# 4. map() and filter()  (both return lazy iterators -> wrap in list())
# ---------------------------------------------------------------
data = [10, 20, 30, 40, 50]
print(list(map(lambda a: a + 100, data)))       # [110, 120, 130, 140, 150]
print(list(map(lambda a: a > 30, data)))        # [False, False, False, True, True]
print(list(filter(lambda a: a > 30, data)))     # [40, 50]  <- keeps ORIGINAL values

#   map    -> same number of items out as in (transforms)
#   filter -> equal or fewer items out        (selects)

# ---------------------------------------------------------------
# 5. Networking + GenAI examples
# ---------------------------------------------------------------
# map: convert port strings to int ; filter: keep only well-known ports (<1024)
ports = ["22", "80", "8080", "443", "3306"]
well_known = list(filter(lambda p: p < 1024, map(int, ports)))
print("well-known ports:", well_known)

# generator: LLMs STREAM their answer token by token - exactly a generator!
def stream_llm_answer(text):
    for token in text.split():
        yield token + " "

for token in stream_llm_answer("A subnet divides one big network into smaller ones"):
    print(token, end="")                    # prints word by word
print()

# generator saves memory: never builds the full list in RAM
big_stream = (n * 2 for n in range(1_000_000))   # generator expression ( ) not [ ]
print(next(big_stream), next(big_stream))        # 0 2
