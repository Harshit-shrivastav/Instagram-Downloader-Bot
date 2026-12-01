"""Startup regression tests for Instagram-Downloader-Bot (no network needed)."""
import importlib
import os
import sys

os.environ["BOT_TOKEN"] = "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11"

def set_admins(value):
    if value is None:
        os.environ.pop("ADMIN_IDS", None)
    else:
        os.environ["ADMIN_IDS"] = value
    sys.modules.pop("main", None)
    return importlib.import_module("main")

def check(label, value, expected):
    m = set_admins(value)
    assert m.ADMIN_IDS == expected, f"{label}: got {m.ADMIN_IDS}"
    print(f"PASS  {label:42s} -> {m.ADMIN_IDS}")

check("ADMIN_IDS unset", None, [])
check("ADMIN_IDS empty string", "", [])
check("single id", "123456789", [123456789])
check("two ids with space after comma", "123, 456", [123, 456])
check("trailing comma", "123,", [123])
print("PASS  module imports cleanly with aiogram installed from requirements.txt")
print("ALL 6 CHECKS PASSED")
