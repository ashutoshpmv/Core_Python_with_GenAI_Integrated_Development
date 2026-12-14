"""
test_app.py - Testing with pytest + unittest (Notes: Unit testing section)

RULES FROM NOTES
  - file name must start with test_              -> test_app.py
  - pytest: function name starts with test_      -> def test_something():
  - unittest: class inherits unittest.TestCase, method name starts with test
  - assert <condition>  -> passes silently; if False -> AssertionError

RUN (from the project root)
  pip install pytest
  python -m pytest -v
"""
import unittest

import pytest

from netlab.app import get_operation, connect
from netlab.regex_tools import (
    find_ips,
    mask_ips,
    find_states,
    is_valid_device_name,
    parse_interface,
)


# ---- 1. plain assert (Notes: assert 10 == 10) --------------------------------
def test_plain_assert():
    assert 10 == 10


def test_port_greater_than_3000():
    port = 5000
    assert port > 3000                    # passes


def test_port_less_than_3000_fails_as_expected():
    port = 5000
    # 'assert port < 3000' on its own would raise AssertionError (as in the notes).
    # pytest.raises checks that the error HAPPENS, so this test passes.
    with pytest.raises(AssertionError):
        assert port < 3000


# ---- 2. app.py tests ---------------------------------------------------------
def test_get_operation_https():
    assert get_operation("https://www.google.com") == "SECURE_GET"


def test_get_operation_http():
    assert get_operation("http://router1.local") == "PLAIN_GET"


def test_get_operation_invalid():
    assert get_operation("ftp://files.local") == "INVALID"


def test_connect_object_methods():
    conn = connect("router1")
    assert conn.method1() == "show ip interface brief"
    assert conn.method2() == ("router1", "STDOUT")


# ---- 3. regex_tools tests ----------------------------------------------------
def test_find_ips():
    text = "gateway 192.168.1.1 and dns 8.8.8.8"
    assert find_ips(text) == ["192.168.1.1", "8.8.8.8"]


def test_mask_ips():
    assert mask_ips("host 10.0.0.5 is up") == "host x.x.x.x is up"


def test_find_states():
    assert find_states("ge0/0 UP, ge0/1 DOWN, ge0/2 UP") == ["UP", "DOWN", "UP"]


def test_valid_device_name():
    assert is_valid_device_name("router1")
    assert not is_valid_device_name("1router")
    assert not is_valid_device_name("llm-gateway")


def test_parse_interface_groups():
    assert parse_interface("link ge0/0 UP") == ("ge", "0/0")


# ---- 4. unittest style (same ideas, class-based) ----------------------------
class TestConnectUnittest(unittest.TestCase):
    def test_connect_dsn(self):
        conn = connect("switch1")
        self.assertEqual(conn.method2(), ("switch1", "STDOUT"))
        self.assertTrue(conn.method1().startswith("show"))


if __name__ == "__main__":
    unittest.main()
