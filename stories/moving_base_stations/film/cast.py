"""This story's own pictures: a sensor node, a base station (fixed, or on a remote-controlled vehicle).
Each is fn(b, ...) drawing on the board `b` in a box 100 units across centred on (0, 0). sheet() is what `pyfilm <story> cast` shows."""
from wb import *
import icons


def sensor(b, color=None, dead=False):
    """A sensor node: a round body with a short antenna and a small chip. dead: crossed out in red."""
    b.circle((0, 10), 28, color=color); b.line((0, -18), (0, -40), color=color); b.dot((0, -42), 4, color=BLUE)
    b.rect(-10, 2, 10, 20, color=color, width=3)
    if dead: b.line((-34, -22), (34, 42), color=RED, width=7); b.line((34, -22), (-34, 42), color=RED, width=7)


def waves(b, color=BLUE):
    """Radio waves leaving a point at (0, 0) to the right and left."""
    for r in (12, 22):
        b.arc((0, 0), r, -50, 50, color=color, width=3.5); b.arc((0, 0), r, 130, 230, color=color, width=3.5)


def station(b, wheels=False, color=None):
    """A base station: a box marked BS with a mast and radio waves. wheels: mounted on a remote-controlled vehicle."""
    b.rrect(-30, -4, 30, 32, r=5, color=color); b.text("BS", (-19, 25), 30, color=color)
    b.line((0, -4), (0, -34), color=color); b.dot((0, -36), 4, color=BLUE)
    with b.at((0, -36)): waves(b)
    if wheels:
        b.circle((-18, 40), 8, color=color); b.circle((18, 40), 8, color=color)
        b.line((-40, 32), (-30, 32), color=color); b.line((30, 32), (40, 32), color=color)


def mobile(b):
    station(b, wheels=True)


def dead_sensor(b):
    sensor(b, dead=True)


def low_battery(b):
    icons.battery(b, charge=1, fill=HI_PINK)


def sheet():
    return icon_sheet("Move the Base Stations!", [
        ("sensor", sensor), ("drained sensor", dead_sensor), ("base station", station), ("mobile base station", mobile), ("radio waves", waves),
        ("low battery", low_battery), ("battery", icons.battery, {"charge": 2}), ("monitor", icons.monitor), ("envelope", icons.envelope), ("check", icons.check)],
        cols=5)
