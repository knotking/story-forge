"""This story's own pictures: the robot in its states, its brain as a network, the simulation on a screen.
Each is fn(b, ...) drawing on the board `b` in a box 100 units across centred on (0, 0). sheet() is what `pyfilm <story> cast` shows."""
from wb import *
import icons


def fallen(b, stars=True):
    """The robot flat on the ground, head to the right, seeing stars. The ground is at about y = 38."""
    with b.at((0, 14), rot=90): icons.robot(b, pose="fall", eyes="x", arms=("up", "up"))
    if stars:
        for x, y, k in ((48, -26, .16), (66, -42, .11), (28, -40, .12)):
            with b.at((x, y), k): icons.star(b, color=ORANGE)


def broken(b):
    """The robot after too many falls: tipping over, a crack across its body, a spring out of its head, a bolt on the floor."""
    icons.robot(b, pose="wobble", eyes="x", lean=-9, arms=("out", "up"))
    b.path([(-22, -24), (-10, -14), (-16, -6), (-4, 2)], color=RED, width=4)
    b.zigzag((-2, -52), (16, -70), amp=4, n=4, color=GREY, width=3); b.circle((38, 42), 4, color=GREY, width=3); b.circle((-40, 40), 3, color=GREY, width=3)
    with b.at((40, -44), .3): icons.lightning(b)
    with b.at((-46, -38), .24): icons.lightning(b)


def network(b, color=BLUE):
    """The brain as a small neural network: three layers of dots, every dot joined to the next layer."""
    layers = [[(-38, y) for y in (-26, 0, 26)], [(0, y) for y in (-36, -12, 12, 36)], [(38, y) for y in (-26, 0, 26)]]
    for col in layers:
        for p in col: b.circle(p, 6.5, color=color)
    for a, c in zip(layers, layers[1:]):
        for p in a:
            for q in c: b.line((p[0] + 7.5, p[1]), (q[0] - 7.5, q[1]), color=GREY, width=2.2, wobble=.5)


def sim_world(b):
    """What is on the simulation's screen: a little robot walking over blocks under an arrow for gravity. Goes inside icons.monitor."""
    b.line((-36, 10), (36, 10), color=GREEN, width=4); b.rect(12, 2, 22, 10, color=GREY, width=3); b.rect(22, -5, 32, 10, color=GREY, width=3)
    with b.at((-12, -7.5), .36): icons.robot(b, pose="walk")
    b.arrow((-30, -28), (-30, -10), color=BLUE, width=3, head=5); b.text("g", (-26, -18), 12, color=BLUE)


def sim_screen(b):
    icons.monitor(b); sim_world(b)


def bot(b, **kw):
    icons.robot(b, **kw)


def sheet():
    return icon_sheet("How a Robot Learns to Walk", [
        ("robot", bot), ("shuffle", bot, {"pose": "shuffle"}), ("walk", bot, {"pose": "walk"}), ("stride", bot, {"pose": "stride", "eyes": "happy", "lean": 5}),
        ("wobble", bot, {"pose": "wobble", "eyes": "wide", "lean": -10}), ("fallen", fallen), ("broken", broken), ("network", network),
        ("simulation", sim_screen), ("brain", icons.brain), ("dice", icons.dice), ("book", icons.book), ("clock", icons.clock), ("sun", icons.sun), ("grass", icons.grass)],
        cols=5)
