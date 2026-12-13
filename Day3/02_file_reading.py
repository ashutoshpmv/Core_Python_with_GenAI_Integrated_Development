"""
02_file_reading.py
==================
TOPIC : FILE HANDLING (part 1 - reading)
        open(), modes, file paths, read(), readlines(), close(),
        FileNotFoundError, strip(), looping a file.
THEME : Computer Networks (reading a device inventory CSV and log files)

Data flow
---------
  Keyboard <STDIN> --input()--> python --print()--> Monitor <STDOUT>
                                   |
                                   | read / write
                                   |
                              storage (FILE)

Three things we do with files:
  1. Read data from <FILE>  -> python -> display on monitor
  2. Read data from <STDIN> -> python -> create a new file & write data
  3. Read from <file1>      -> python -> write to <file2>      (see file 03)
"""

from pathlib import Path

# ---- helper: create a sample CSV so this file runs on any computer ----
LAB = Path(__file__).parent / "lab_files"       # all practice files go here
LAB.mkdir(exist_ok=True)
CSV = str(LAB / "devices.csv")

with open(CSV, "w") as f:
    f.write("id,hostname,dept,city,cost\n"
            "101,edge-r1,sales,pune,1000\n"
            "102,core-sw1,prod,bglore,2301\n"
            "230,fw-01,prod,pune,2300\n"
            "450,proxy-1,sales,bglore,3401\n"
            "542,vpn-gw,HR,mumbai,4590\n"
            "321,lb-01,sales,hyd,5419\n"
            "455,ap-77,sales,pune,5910")

# ---------------------------------------------------------------
# 1. open(file, mode)  ->  file object
#      file_object = open(inputFile, mode)
#      file_object.read()      -> ONE big str
#      file_object.readlines() -> list of lines (each ends with \n)
#      file_object.close()     -> always release the file
#
#    Modes:  'r' read (default) | 'w' write (erases!) | 'a' append
#            'r+' read+write    | 'rb'/'wb' binary
# ---------------------------------------------------------------
fobj = open(CSV, "r")
print(fobj)                                     # <_io.TextIOWrapper name=... mode='r'>
fobj.close()

# Default mode is 'r', so open(CSV) is the same as open(CSV, 'r')

# ---------------------------------------------------------------
# 2. FileNotFoundError  (file names are CASE-SENSITIVE on Linux/Mac)
# ---------------------------------------------------------------
try:
    open(CSV.replace("devices.csv", "DEVICES.csv"))
except FileNotFoundError as err:
    print("FileNotFoundError ->", err)

# ---------------------------------------------------------------
# 3. File paths
#      Windows : open('E:\\project\\CRM\\customer.txt', 'r')   (double \\ or raw r'..')
#      Linux   : open('/var/log/r1.log', 'r')
#      Relative: open('devices.csv') -> looked up in the CURRENT folder
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# 4. read() -> single string
# ---------------------------------------------------------------
fobj = open(CSV, "r")
s = fobj.read()
fobj.close()
print(type(s), len(s))
print(s)                                        # \n become real new lines

# ---------------------------------------------------------------
# 5. readlines() -> list of strings
# ---------------------------------------------------------------
fobj = open(CSV, "r")
L = fobj.readlines()
fobj.close()
print(L[:2])                                    # ['id,hostname,...\n', '101,...\n']

for line in L:
    print(line.strip())                         # strip() removes the trailing \n

print("last 3 lines:", L[-3:])                  # list slicing works on lines

# ---------------------------------------------------------------
# 6. Practical: parse each CSV line into a dict (file + split + dict)
# ---------------------------------------------------------------
header = L[0].strip().split(",")
records = []
for line in L[1:]:
    values = line.strip().split(",")
    records.append(dict(zip(header, values)))   # zip pairs header with values
print(records[0])
print("Total devices:", len(records))

# ---------------------------------------------------------------
# 7. GenAI example - read a prompt template from a file
# ---------------------------------------------------------------
with open(str(LAB / "prompt.txt"), "w") as f:
    f.write("You are a network expert.\nExplain: {topic}\n")
fobj = open(str(LAB / "prompt.txt"), "r")
template = fobj.read()
fobj.close()
print(template.format(topic="what is a VLAN"))
