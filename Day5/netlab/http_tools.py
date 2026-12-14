"""
http_tools.py - HTTP calls with the requests module (Notes: requests section)

Concepts from notes:
  - GET operation       -> requests.get(url)
  - r.status_code       -> 200 means OK
  - r.headers           -> response headers (dict-like)
  - r.text              -> body as a string (HTML)
  - r.json()            -> body parsed as JSON -> Python dict/list
  - writing the page to a file

GenAI addition:
  - ask_genai()         -> POST a prompt to an LLM API with a Bearer token

Install: pip install requests
"""
import requests

# ALWAYS set a timeout on network calls, otherwise the program can hang forever
TIMEOUT = 10  # seconds


def check_url(url):
    """
    GET a URL and summarise the response.
    Returns a dict instead of printing, so the caller can use the result.
    """
    try:
        r = requests.get(url, timeout=TIMEOUT)     # GET operation
    except requests.RequestException as err:       # DNS error, no internet, timeout...
        return {"url": url, "ok": False, "error": str(err)}

    ok = r.status_code == 200                      # 200 = OK (2xx = success family)
    if not ok:
        print("URL download is failed")            # same message as the notes

    return {
        "url": url,
        "ok": ok,
        "status": r.status_code,
        "content_type": r.headers.get("Content-Type"),  # e.g. 'text/html; charset=utf-8'
        "size": len(r.text),                           # number of characters in the body
    }


def save_page(url, path="test.html"):
    """Download a page and write it to a file (notes: open(..., 'w') + write)."""
    r = requests.get(url, timeout=TIMEOUT)
    web_page = r.text                              # str (r.content would be bytes)
    with open(path, "w", encoding="utf-8") as wobj:
        written = wobj.write(web_page)             # returns number of characters written
    return written


def get_json(url):
    """Call a JSON API and return Python objects (notes: py_data = r.json())."""
    r = requests.get(url, timeout=TIMEOUT)
    r.raise_for_status()                           # raise an error for 4xx / 5xx
    return r.json()                                # JSON -> dict / list


def ask_genai(api_url, api_key, prompt, model="gpt-4o-mini"):
    """
    GenAI example: POST a prompt to an LLM HTTP API.
    The payload follows the common OpenAI-compatible chat format.
    Check your provider's docs for the exact URL and fields.
    Not called by default, because it needs a real API key.
    """
    headers = {
        "Authorization": f"Bearer {api_key}",      # the API key goes in the header
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
    }
    r = requests.post(api_url, headers=headers, json=payload, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


# ---- demo --------------------------------------------------------------------
if __name__ == "__main__":
    print(check_url("https://httpbin.org/get"))
    print(get_json("https://httpbin.org/json")["slideshow"]["title"])
