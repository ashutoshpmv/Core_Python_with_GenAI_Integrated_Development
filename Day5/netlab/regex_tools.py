"""
regex_tools.py - Regular expressions with the `re` module (Notes: Regex section)

Operations:
  Search     -> re.search()   returns <Match object> or None
  Find all   -> re.findall()  returns a LIST (empty [] if nothing matches)
  Substitute -> re.sub()      replace matches
  Split      -> re.split()    split a string on a pattern

Cheat sheet (from notes):
  ^pattern     line starts with pattern
  pattern$     line ends with pattern
  ^$           empty line
  .            any single char
  .*           any number of any chars
  []           one character from the set      [Aa]run -> Arun, arun
  [a-z] [A-Z]  lowercase / uppercase range
  [0-9] \\d     digit
  \\w           alphanumeric (plus underscore)
  \\s           whitespace (space, tab, newline)
  [^...]       NOT in the set                  [^a-z] -> no lowercase
  pattern+     one or more
  pattern{3}   exactly 3       {3,5} = 3 to 5
  a|b          a OR b (alternation)
  (ab)         group
  re.I         ignore case flag

Install: nothing to install, `re` is built in.
"""
import os
import re

# Pattern for an IPv4 address: 4 numbers of 1-3 digits separated by dots.
#   \b          word boundary (so 'x192' is not matched)
#   (?:\d{1,3}\.){3}  three times: 1-3 digits then a dot   (?: ) = non-capturing group
#   \d{1,3}\b   last number
IP_PATTERN = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"


# ---- 1. re.search -> Match object or None ----------------------------------
def search_interface(text, name):
    """
    Search for an interface name in the text, ignoring case (re.I).
    re.escape() makes '.' and '/' literal characters instead of regex symbols.
    """
    return re.search(re.escape(name), text, re.I)


# ---- 2. re.findall -> list of all matches ----------------------------------
def find_ips(text):
    """Return every IPv4 address found in the text as a list."""
    return re.findall(IP_PATTERN, text)


def find_states(text):
    """
    Return every interface state found.
    | (alternation) = OR  -> UP or DOWN or ADMIN_DOWN
    \\b word boundary    -> 'DOWNLOAD' would NOT be matched
    """
    return re.findall(r"\b(?:UP|DOWN|ADMIN_DOWN)\b", text)


def find_status_codes(text):
    """
    HTTP status codes 1xx-5xx: first digit [1-5], then exactly two digits \\d{2}.
    """
    return re.findall(r"\b[1-5]\d{2}\b", text)


def find_model_names(text):
    """
    GenAI example: find model names such as gpt-3.5, gpt-4o, llama3, mistral.
    gpt-\\d+(?:\\.\\d+)?o?  -> 'gpt-', digits, optional '.digits', optional 'o'
    re.I                    -> ignore case, so GPT-4o also matches
    """
    return re.findall(r"\b(?:gpt-\d+(?:\.\d+)?o?|llama\d*|mistral)\b", text, re.I)


# ---- 3. re.sub -> replace -----------------------------------------------------
def mask_ips(text, replacement="x.x.x.x"):
    """Hide IP addresses in logs (privacy). re.sub(old_pattern, new, text)."""
    return re.sub(IP_PATTERN, replacement, text)


# ---- 4. re.split -> split on a pattern ---------------------------------------
def split_log_line(line):
    """
    Split on ANY of: comma, pipe, or whitespace.
    [,|\\s]+ -> one or more of those separators in a row.
    """
    return re.split(r"[,|\s]+", line.strip())


# ---- 5. anchors, classes and groups ------------------------------------------
def is_valid_device_name(name):
    """
    ^[A-Za-z].*[0-9]$
      ^            must start at the beginning
      [A-Za-z]     first char is a letter
      .*           any characters in between
      [0-9]$       must end with a digit
    'router1' -> True,  '1router' -> False,  'llm-gateway' -> False
    """
    return re.search(r"^[A-Za-z].*[0-9]$", name) is not None


def parse_interface(text):
    """
    Groups: (ge|fa)(\\d+/\\d+) -> returns the two captured parts.
    'ge0/0' -> ('ge', '0/0')
    """
    m = re.search(r"(ge|fa)(\d+/\d+)", text, re.I)
    return m.groups() if m else None


# ---- 6. os.listdir + regex -> filter file names -------------------------------
def find_files(folder=".", pattern=r"\.py$"):
    """
    List file names in a folder that match the regex.
    \\.py$ -> must END with '.py' (the dot is escaped so it means a real dot).
    """
    matches = []
    for name in os.listdir(folder):
        if re.search(pattern, name):
            matches.append(name)
    return matches


# ---- demo -------------------------------------------------------------------
if __name__ == "__main__":
    LOG = """router1 ge0/0 UP 192.168.1.10
router1 ge0/1 DOWN 10.0.0.5
switch2 vlan10 ADMIN_DOWN 172.16.0.7"""

    print("search 'down' (ignore case):", re.search("down", LOG, re.I))
    print("find_ips:", find_ips(LOG))
    print("find_states:", find_states(LOG))
    print("mask_ips:\n", mask_ips(LOG))
    print("split_log_line:", split_log_line("router1, ge0/0 | UP"))
    print("parse_interface:", parse_interface(LOG))
    print("find_model_names:", find_model_names("We moved from gpt-3.5 to gpt-4o and llama3"))
    print("find_status_codes:", find_status_codes("HTTP 200 OK, 404 Not Found, 503 error"))
    print("is_valid_device_name('router1'):", is_valid_device_name("router1"))
