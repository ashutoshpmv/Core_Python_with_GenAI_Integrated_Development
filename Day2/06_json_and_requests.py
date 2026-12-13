"""
06_json_and_requests.py
=======================
TOPIC : JSON (JavaScript Object Notation) -> json.dumps / json.loads / indent,
        python <-> json type mapping, REST API with `requests`, r.headers,
        r.json(), navigating the API response (list of dict).
THEME : Computer Networks (client-server) + GenAI (LLM API request/response)

Client-Server flow
------------------
    Client  --- request --->  Server ---> server script
    Client  <-- response ---  1. Web page  <html> + {{data}} </html>
                              2. DATA ONLY (JSON)   <- used by APIs / mobile apps

Python  <->  JSON type mapping
------------------------------
    int, float   <->  number
    str          <->  string
    True/False   <->  true/false
    None         <->  null
    list, tuple  <->  array          (tuple comes back as list - JSON has no tuple)
    dict         <->  object {"key": value}
"""

import json

# ---------------------------------------------------------------
# 1. python -> json  : json.dumps(python_obj)  -> str
#    json -> python  : json.loads(json_str)    -> python object
# ---------------------------------------------------------------
d = {"K1": ("D1", "D2", "D3"), "K2": [10, 20, 30], "K3": {"K1": "V1", "K2": "V2"}}
print(type(d))                                   # dict

js = json.dumps(d)                               # convert to JSON text
print(type(js), js)                              # str, tuple became an array

back = json.loads(js)                            # JSON text -> python
print(type(back), back)                          # tuple is now a list!

# indent=2 makes it human-readable (use print() to see real new lines)
print(json.dumps(d, indent=2))

# Booleans / None mapping
print(json.dumps({"up": True, "gateway": None})) # {"up": true, "gateway": null}

# ---------------------------------------------------------------
# 2. Realistic networking JSON : interface status report
# ---------------------------------------------------------------
report = {
    "device": "edge-r1",
    "interfaces": [
        {"name": "eth0", "ip": "10.0.0.1", "up": True},
        {"name": "eth1", "ip": "10.0.1.1", "up": False},
    ],
}
text = json.dumps(report, indent=2)
print(text)
parsed = json.loads(text)
print("eth1 up? ->", parsed["interfaces"][1]["up"])

# ---------------------------------------------------------------
# 3. requests module - call a REST API and get JSON back
#    (pip install requests    |  mac/linux: pip3 install requests)
#    The network call is wrapped in try/except so this file still
#    runs offline - a sample response is used as a fallback.
# ---------------------------------------------------------------
SAMPLE_RESPONSE = [{"login": "ggobi", "id": 1}, {"login": "rstudio", "id": 2}]

try:
    import requests
    r = requests.get("https://api.github.com/users/hadley/orgs", timeout=5)
    print("Status code :", r.status_code)                  # 200 = OK
    print("Content-Type:", r.headers["Content-Type"])      # application/json
    api_data = r.json()                                    # download + convert to python
except Exception as err:                                   # no internet / no module
    print("Live API call skipped ->", type(err).__name__)
    api_data = SAMPLE_RESPONSE

print(type(api_data))                 # list
print(len(api_data))                  # number of records
print(type(api_data[0]))              # dict
print(api_data[0]["login"])           # list of dict -> [index][key]

# ---------------------------------------------------------------
# 4. GenAI example - LLM API payload and response are JSON
# ---------------------------------------------------------------
request_payload = {
    "model": "demo-llm",
    "messages": [{"role": "user", "content": "Explain what a firewall does"}],
    "temperature": 0.3,
    "stream": False,
}
body = json.dumps(request_payload)               # what is actually sent over HTTP
print("\nSent to LLM API :", body)

fake_response_text = ('{"choices":[{"message":{"role":"assistant",'
                      '"content":"A firewall filters network traffic."}}],'
                      '"usage":{"total_tokens":42}}')
resp = json.loads(fake_response_text)            # JSON -> python dict
print("LLM answer      :", resp["choices"][0]["message"]["content"])
print("Tokens used     :", resp["usage"]["total_tokens"])
