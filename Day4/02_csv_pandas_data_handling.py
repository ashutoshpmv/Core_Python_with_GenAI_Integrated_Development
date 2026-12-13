# ==============================================================
# FILE 2: 02_csv_pandas_data_handling.py
# TOPICS : open() + map + lambda, split(','), pandas read_csv,
#          column selection, loc (label-based) vs iloc (position-based)
# THEME  : Network device inventory stored in a CSV file
# INSTALL: pip install pandas
# ==============================================================

import pandas as pd

# ---------- 0. Create a sample CSV file (network device inventory) ----------
rows = [
    "device_id,hostname,device_type,city,cost",
    "101,r1,router,pune,1000",
    "102,sw1,switch,bangalore,2301",
    "230,r2,router,pune,2300",
    "450,sw2,switch,bangalore,3401",
    "542,fw1,firewall,mumbai,4590",
    "321,ap1,access_point,hyderabad,5419",
    "651,r3,router,bangalore,3130",
]
with open("devices.csv", "w") as f:
    f.write("\n".join(rows) + "\n")


# ---------- 1. Reading a file line by line (map + lambda) ----------
# map(function, iterable) applies the lambda to every line.
with open("devices.csv") as f:
    lines = list(map(lambda line: line.strip(), f))   # remove '\n'

print("First 2 lines:", lines[:2])


# ---------- 2. Splitting each line into columns ----------
records = list(map(lambda line: line.split(','), lines))  # split by comma
print("Header :", records[0])   # ['device_id', 'hostname', 'device_type', 'city', 'cost']
print("Row 1  :", records[1])   # ['101', 'r1', 'router', 'pune', '1000']


# ---------- 3. pandas: read the CSV into a DataFrame (table) ----------
df = pd.read_csv("devices.csv")
print(df)


# ---------- 4. Selecting COLUMNS ----------
print(df[['hostname', 'city']])          # list of column names inside []


# ---------- 5. Selecting ROWS with loc (LABEL based, END INCLUSIVE) ----------
print(df.loc[1:5])                       # rows labelled 1,2,3,4,5 (5 rows)
print(df.loc[1:5, ['hostname', 'city']]) # rows 1-5 and only 2 columns


# ---------- 6. iloc (POSITION based, END EXCLUSIVE) ----------
print(df.iloc[1:5])                      # positions 1,2,3,4 only (4 rows)


# ---------- 7. Bonus: filter rows with a condition ----------
print(df[df['cost'] > 3000])             # devices costing more than 3000
