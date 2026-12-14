"""
main.py - End-to-end pipeline (the "Task" from the Day 5 notes, networking theme)

TASK (from notes):
  1. Create a table
  2. Open devices.csv, read line by line, split each line, insert into DB, commit
  3. Interactive input: read a site from STDIN, search the DB, show matches
  4. Create/append r1.log, write name:site:status, fields separated by ':'
  5. Close the DB and the file

EXTRA (from notes):
  - JSON export (json.dumps / json.loads)
  - requests GET check
  - matplotlib chart
  - os.getcwd() and regex file listing

RUN (from the project root)
  pip install requests matplotlib
  python main.py
"""
import os
import sqlite3

import requests

from netlab.db_tools import (
    get_connection,
    create_table,
    insert_device,
    search_by_site,
    fetch_all,
    records_to_json,
    json_to_records,
)
from netlab.http_tools import check_url, get_json, save_page
from netlab.regex_tools import find_files

CSV_FILE = "devices.csv"
LOG_FILE = "r1.log"

# Sample data so the demo always runs. Format: did,name,type,site,status,latency
SAMPLE_CSV = """101,router1,router,pune,UP,12
102,switch1,switch,pune,UP,3
103,firewall1,firewall,bangalore,DOWN,0
104,llm-gateway,ai-server,bangalore,UP,45
105,ap-floor2,access-point,mumbai,UP,8
106,gpu-node1,ai-server,hyderabad,UP,30
107,router2,router,mumbai,DOWN,0
108,switch2,switch,bangalore,UP,4
"""


def create_sample_csv():
    """Create devices.csv only if it does not exist yet (os module)."""
    if os.path.exists(CSV_FILE):
        return
    with open(CSV_FILE, "w") as fobj:
        fobj.write(SAMPLE_CSV)


def load_csv_to_db(conn):
    """Step 2: read the CSV line by line and insert every row into the DB."""
    count = 0
    with open(CSV_FILE) as fobj:                  # 'with' closes the file automatically
        for line in fobj:                         # one line = one device
            line = line.strip()                   # remove '\n' and spaces at the ends
            if not line:
                continue                          # skip blank lines
            # split(',') gives 6 separate strings
            did, dname, dtype, dsite, dstatus, dlat = line.split(",")
            # convert numbers from text to int before inserting
            insert_device(conn, (int(did), dname, dtype, dsite, dstatus, int(dlat)))
            count += 1
    conn.commit()                                 # save all inserts to the DB
    return count


def interactive_search_and_log(conn):
    """Step 3 + 4: read a site from the user, search the DB, append results to r1.log."""
    site = input("Enter a search site: ").strip()  # STDIN input
    rows = search_by_site(conn, site)              # fetch matched records
    print(f"Found {len(rows)} device(s) in '{site}'")
    for row in rows:
        print(row)

    # 'a' = append mode: new lines are added at the end, old lines are kept
    with open(LOG_FILE, "a") as wobj:
        for did, dname, dtype, dsite, dstatus, dlat in rows:
            wobj.write(f"{dname}:{dsite}:{dstatus}:{dlat}\n")   # fields separated by ':'
    return rows


def export_json(conn):
    """JSON round trip: DB rows -> JSON text -> file -> Python again."""
    rows = fetch_all(conn)
    text = records_to_json(rows)                  # python -> json string
    with open("devices.json", "w") as fobj:
        fobj.write(text)
    back = json_to_records(text)                  # json string -> python
    print("JSON preview:", text[:120].replace("\n", " "), "...")
    print("Round trip OK:", back == [list(r) for r in rows])
    return rows


def plot_latency(rows):
    """matplotlib chart (Notes: import matplotlib.pyplot as plt)."""
    # imported inside the function so the rest of the file works without matplotlib
    import matplotlib.pyplot as plt

    names = [r[1] for r in rows]                  # device names
    latency = [r[5] for r in rows]                # latency values
    plt.figure(figsize=(8, 4))
    plt.bar(names, latency)
    plt.title("Device latency (ms)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("latency.png")                    # save a file; works without a display
    plt.close()


def http_demo():
    """requests: GET a URL, check status, save page, read JSON."""
    print("HTTP check:", check_url("https://httpbin.org/get"))
    try:
        save_chars = save_page("https://httpbin.org/html", "test.html")
        print("Saved test.html, characters written:", save_chars)
        data = get_json("https://httpbin.org/json")
        print("JSON title:", data["slideshow"]["title"])
    except requests.RequestException as err:
        print("HTTP request failed:", err)


def main():
    print("Working directory:", os.getcwd())                 # os.getcwd()
    print("Python files here:", find_files(".", r"\.py$"))   # regex filter

    create_sample_csv()

    # Step 2: connect. sqlite3 raises an error if the connection fails.
    try:
        conn = get_connection()
    except sqlite3.Error as err:
        print("DB connection is failed:", err)
        return

    try:
        create_table(conn)                                    # step 1
        print("Rows loaded:", load_csv_to_db(conn))           # step 2
        interactive_search_and_log(conn)                      # step 3 + 4
        all_rows = export_json(conn)                          # JSON
        plot_latency(all_rows)                                # chart
        print("Chart saved as latency.png")
        http_demo()                                           # requests
    finally:
        conn.close()                                          # step 5: always close the DB
        print("DB closed. Log written to", LOG_FILE)


# runs main() only when this file is executed directly: python main.py
if __name__ == "__main__":
    main()
