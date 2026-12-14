"""
app.py - module under test (Notes: app.py + test_app.py)

Networking flavour:
  get_operation(url) -> decides which protocol a URL needs
  connect(dsn)       -> returns an object (class defined inside a function)
                        that talks to a network device
"""


def get_operation(url):
    """
    Look at the URL prefix and return the operation name.
    Uses if / elif / else from the notes.
      https://  -> SECURE_GET (encrypted, TLS)
      http://   -> PLAIN_GET  (unencrypted)
      other     -> INVALID
    """
    if url.startswith("https://"):
        return "SECURE_GET"
    elif url.startswith("http://"):
        return "PLAIN_GET"
    else:
        return "INVALID"


def connect(dsn):
    """
    Factory function (Notes: def connect(args): class Connection: ... return obj)
      - the class is defined INSIDE the function
      - the function returns an object that remembers `dsn`
        (dsn = data source name, here the network device name)
    """

    class NetworkConnection:
        def __init__(self, dsn):              # constructor: runs when the object is created
            self.dsn = dsn                    # store the device name on the object

        def method1(self):
            # command we would send to the device (like "Query-1" in the notes)
            return "show ip interface brief"

        def method2(self):
            # return the device name and the output channel (like STDOUT in the notes)
            return self.dsn, "STDOUT"

    obj = NetworkConnection(dsn)   # create the object
    return obj                     # hand it back to the caller


# __name__ is "__main__" only when this file is run directly: python app.py
# It is NOT True when another file imports this module.
if __name__ == "__main__":
    print(get_operation("https://www.google.com"))   # SECURE_GET
    conn = connect("router1")
    print(conn.method1())                            # show ip interface brief
    print(conn.method2())                            # ('router1', 'STDOUT')
