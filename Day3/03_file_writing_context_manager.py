"""
03_file_writing_context_manager.py
==================================
TOPIC : FILE HANDLING (part 2 - writing)
        open(..., 'w'), write(), append mode 'a', copying file1 -> file2,
        context manager  `with ... as`, grep-style filtering and saving.
THEME : Computer Networks (service logs, log search) + GenAI (prompt logs)

Quick notes
-----------
* 'w'  creates the file, or ERASES it if it already exists
* 'a'  creates the file, or ADDS at the end (old data is kept)
* write() does NOT add a new line automatically -> add \\n yourself
* `with open(...) as f:` closes the file AUTOMATICALLY, even if an error occurs
"""

from pathlib import Path

LAB = Path(__file__).parent / "lab_files"
LAB.mkdir(exist_ok=True)

# ---------------------------------------------------------------
# 1. Write data to a NEW file  (open with 'w', write, close)
# ---------------------------------------------------------------
app = "flask-CRM"
version = 1.0
port = 5001
debug_mode = True

wobj = open(str(LAB / "r1.log"), "w")
wobj.write("Data-1\n")
wobj.write(f"App {app} version is:{version}\n")
wobj.write(f"{app} running port number:{port}\n")
wobj.write(f"{app} mode is {debug_mode}\n")
wobj.write("-" * 25)
wobj.close()

# ---------------------------------------------------------------
# 2. Context manager: with / as   (python keywords)
# ---------------------------------------------------------------
with open(str(LAB / "r2.log"), "w") as wobj:        # no close() needed
    wobj.write("data-1\n")
    wobj.write("data-2\n")
    wobj.write("data-3\n")
    wobj.write("data-4\n")

with open(str(LAB / "r2.log"), "r") as fobj:
    for line in fobj.readlines():
        print(line.strip())

# ---------------------------------------------------------------
# 3. 'w' erases, 'a' appends
# ---------------------------------------------------------------
with open(str(LAB / "audit.log"), "a") as f:
    f.write("login ok\n")
with open(str(LAB / "audit.log"), "a") as f:        # data from above is kept
    f.write("login failed\n")
print("audit.log ->", open(str(LAB / "audit.log")).read().split("\n")[-3:])

# ---------------------------------------------------------------
# 4. Copy: read <file1> -> python -> write <file2>
# ---------------------------------------------------------------
with open(str(LAB / "r1.log"), "r") as src, open(str(LAB / "r1_copy.log"), "w") as dst:
    s = src.read()          # reading from source
    dst.write(s)            # writing to destination
print("copy matches original:", s == open(str(LAB / "r1_copy.log")).read())

# ---------------------------------------------------------------
# 5. findstr / grep demo
#    1. open and read input file line by line
#    2. membership operator `in` -> search a pattern
#    3. display (and save) only the matched lines
# ---------------------------------------------------------------
with open(str(LAB / "access.log"), "w") as f:
    f.write("10.0.0.1 GET /index.html 200\n"
            "10.0.0.2 GET /admin 403\n"
            "10.0.0.3 POST /login 200\n"
            "10.0.0.2 GET /admin 403\n"
            "10.0.0.9 GET /home 200\n")

print("\n--- grep '403' ---")
with open(str(LAB / "access.log"), "r") as fobj:
    for line in fobj.readlines():
        if "403" in line:                       # only-if style
            print(line.strip())

# print to monitor AND write matches to a new file (nested with)
with open(str(LAB / "blocked.log"), "w") as wobj:
    with open(str(LAB / "access.log"), "r") as fobj:
        for line in fobj.readlines():
            if "403" in line:
                print("saving ->", line.strip())
                wobj.write(line)

# ---------------------------------------------------------------
# 6. GenAI example - log every prompt sent to an LLM (append mode)
# ---------------------------------------------------------------
for prompt in ["What is DNS?", "Explain NAT", "What is BGP?"]:
    with open(str(LAB / "prompt_history.log"), "a") as f:
        f.write(f"PROMPT: {prompt}\n")
with open(str(LAB / "prompt_history.log")) as f:
    print("\nprompts logged so far:", len(f.readlines()))
