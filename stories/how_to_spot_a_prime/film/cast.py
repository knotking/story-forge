"""This story's own pictures, and the sheet of every picture the film uses."""
from wb import *
import icons


def mask(b, color=None):                        # an impostor: a face behind a mask
    b.circle((0, 0), 40, color=color)
    b.rrect(-34, -20, 34, 6, r=10, color=RED); b.dot((-15, -7), 5, color=RED); b.dot((15, -7), 5, color=RED)
    b.curve([(-14, 20), (0, 27), (14, 20)], color=color)


def sheet():
    return icon_sheet("Pictures", [("impostor", mask), ("lock", icons.lock), ("clock", icons.clock), ("dice", icons.dice), ("lightning", icons.lightning),
                                   ("monitor", icons.monitor), ("book", icons.book), ("person", icons.person, {"pose": "cheer"}), ("question", icons.question), ("check", icons.check)], cols=5)
