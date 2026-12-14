"""
netlab - package initialization file
(Notes: PACKAGE STRUCTURE)

step 1: create a project folder/directory         -> netlab/
step 2: collect all the .py files under it         -> app, regex_tools, db_tools, http_tools
step 3: create the package init file __init__.py   -> this file (makes netlab a package)
step 4: copy the external symbols into __init__.py -> the "from .x import y" lines below
step 5: test the package                           -> import netlab

Import styles (from notes):
  import netlab                       -> netlab.get_operation(...)
  from netlab import get_operation    -> get_operation(...)
  from netlab.app import *            -> everything public in app.py (avoid in big projects)

Note: a module attribute is reached with a dot (netlab.app).
      Names that are not imported here are not visible from the package level.
"""

# step 4: relative imports - the leading dot means "this same package"
from .app import get_operation, connect
from .regex_tools import find_ips, mask_ips, find_states
from .db_tools import get_connection, create_table, insert_device, fetch_all
from .http_tools import check_url, get_json

# __all__ controls what "from netlab import *" exports
__all__ = [
    "get_operation", "connect",
    "find_ips", "mask_ips", "find_states",
    "get_connection", "create_table", "insert_device", "fetch_all",
    "check_url", "get_json",
]

__version__ = "1.0.0"
