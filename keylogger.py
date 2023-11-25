from tkinter import CENTER as _CENTER
from tkinter import RIGHT as _RIGHT
from tkinter import LEFT as _LEFT
from tkinter import Tk as _Tk
from tkinter import Button as _Button
from tkinter import Label as _Label
from pynput import keyboard as _keyboard
from typing import Any as _Any
from datetime import datetime as _dt

from json import dumps as _dumps

keys_used: list | None = []
flag: bool = False
keys: str = ""
now: _dt = _dt.now()

def generate_text_log(key: _Any) -> None:
    
    # write file
    with open("./out/key_log.txt", "w+") as KEYS:
        KEYS.write(key)

def generate_json_file(used_keys: _Any) -> None:

    with open("./out/key_log.json", "+wb") as key_log:
        key_list_bytes = _dumps(used_keys).encode()
        key_log.write(key_list_bytes)