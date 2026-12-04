"""This story's own pictures. Each is fn(b, ...) drawing on the board `b` in a box 100 units across centred on (0, 0), x right,
y down, with the board's drawing calls (b.line, b.curve, b.circle, b.rect, b.text ...). Ready ones are in the skill's icons.py:
copy the nearest and change it. sheet() is what `pyfilm <story> cast` shows: every picture the film uses, finished."""
from wb import *
import icons


def easel(b, color=None):                       # a board on a stand
    b.rect(-36, -40, 36, 12, color=color); b.line((-22, 12), (-32, 46), color=color); b.line((22, 12), (32, 46), color=color); b.line((0, 12), (0, 40), color=color)
    b.curve([(-24, -8), (-10, -26), (2, -12), (22, -28)], color=RED, width=4)


def sheet():
    return icon_sheet("Pictures", [("easel", easel), ("bulb", icons.bulb), ("gear", icons.gear), ("person, think", icons.person, {"pose": "think"}),
                                   ("person, cheer", icons.person, {"pose": "cheer", "shirt": HI_BLUE})], cols=5)
