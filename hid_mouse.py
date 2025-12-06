# hid_mouse.py

import ctypes
import random
import time

# Constants
MOUSE_LEFTDOWN = 0x0002
MOUSE_LEFTUP = 0x0004
MOUSE_MOVE = 0x0001
INPUT_MOUSE = 0

# Exception class
class DeviceNotFoundError(Exception):
    pass

# SendInput structures
class MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_ulong),
        ("dwFlags", ctypes.c_ulong),
        ("time", ctypes.c_ulong),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong)),
    ]

class INPUT(ctypes.Structure):
    class _INPUT(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT)]
    _anonymous_ = ("input",)
    _fields_ = [("type", ctypes.c_ulong), ("input", _INPUT)]

SendInput = ctypes.windll.user32.SendInput

class MouseInstruct:
    def __init__(self):
        self.connected = True

    def move_mouse(self, dx, dy):
        mi = MOUSEINPUT(dx=dx, dy=dy, mouseData=0, dwFlags=MOUSE_MOVE, time=0, dwExtraInfo=None)
        inp = INPUT(type=INPUT_MOUSE, mi=mi)
        SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

    def click_mouse(self):
        down = MOUSEINPUT(dx=0, dy=0, mouseData=0, dwFlags=MOUSE_LEFTDOWN, time=0, dwExtraInfo=None)
        up = MOUSEINPUT(dx=0, dy=0, mouseData=0, dwFlags=MOUSE_LEFTUP, time=0, dwExtraInfo=None)
        SendInput(1, ctypes.byref(INPUT(type=INPUT_MOUSE, mi=down)), ctypes.sizeof(INPUT))
        SendInput(1, ctypes.byref(INPUT(type=INPUT_MOUSE, mi=up)), ctypes.sizeof(INPUT))

    def human_like_move(self, total_dx, total_dy, steps=10):
        for _ in range(steps):
            dx = total_dx // steps + random.randint(-1, 1)
            dy = total_dy // steps + random.randint(-1, 1)
            self.move_mouse(dx, dy)
            time.sleep(random.uniform(0.01, 0.03))
