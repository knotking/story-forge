"""The Two-Minute Rule: its characters and props.

Every character is fn(d, x, y, pose="idle", frame=0) with feet at (x, y), about 28 px tall, a 1-px dark outline K, and fits the
40x56 canvas `put` draws on. Bigger things (the mountain monster, the furniture) are props drawn with (x, y) at their bottom
centre; video.py scales them with its own `sprite` helper. Started from the skill's casts/modern_self_improvement.py.

  you        the person the film talks to: hoodie, pajamas, running kit (socks until the shoes go on)
  tick       the two-minute timer: small, round, friendly; its face fills up as the time runs
  imp        the Later Imp and its sign
  note       a task, as a sticky note with a face
  brain      who actually decides, inside the head
  mountain   the task as your brain sees it: a mountain, then a monster, then (as you start) worried, then cute
  pebble     what is left of the monster
"""
import math
from PIL import Image, ImageDraw
from engine import cast_sheet

K = (26, 22, 30)
SKIN, SKIN_D = (232, 184, 140), (196, 146, 106)
HAIR = (70, 44, 32)
WHITE = (250, 250, 252)
GOLD, GOLD_D, CREAM, RED = (255, 196, 54), (214, 140, 30), (255, 250, 232), (236, 80, 76)
ROCK, ROCK_D, ROCK_L, SNOW = (116, 106, 156), (84, 76, 122), (150, 142, 190), (240, 244, 255)
NOTE_COLS = [(255, 226, 90), (255, 160, 190), (140, 210, 250), (170, 230, 140)]


def R(d, x0, y0, x1, y1, c, o=True):                    # a filled box, outlined unless o is False
    if o: d.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=K)
    d.rectangle([x0, y0, x1, y1], fill=c)


def dk(c, k=.72): return tuple(int(v * k) for v in c)
def lt(c, k=40): return tuple(min(255, v + k) for v in c)


# ---------------- a 3x5 pixel alphabet, for signs, screens and dials too small for the caption font ----------------
_G = {"A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110", "E": "111100110100111",
      "F": "111100110100100", "G": "011100101101011", "H": "101101111101101", "I": "111010010010111", "J": "001001001101010",
      "K": "101101110101101", "L": "100100100100111", "M": "101111111101101", "N": "111101101101101", "O": "111101101101111",
      "P": "110101110100100", "Q": "010101101111011", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010",
      "U": "101101101101111", "V": "101101101101010", "W": "101101111111101", "X": "101101010101101", "Y": "101101010010010",
      "Z": "111001010100111", "0": "111101101101111", "1": "010110010010111", "2": "110001010100111", "3": "110001010001110",
      "4": "101101111001001", "5": "111100110001110", "6": "011100111101111", "7": "111001010010010", "8": "111101111101111",
      "9": "111101111001110", ":": "000010000010000", "!": "010010010000010", "?": "110001010000010", ".": "000000000000010",
      ",": "000000000010100", "-": "000000111000000", "+": "000010111010000", "/": "001001010100100", " ": "000000000000000"}


def tiny(d, x, y, text, col, s=1):
    """Write text in the 3x5 alphabet with its top left at (x, y); s is the size of one dot. Returns the width drawn."""
    x, y = int(x), int(y)
    for i, ch in enumerate(text.upper()):
        g = _G.get(ch, _G[" "])
        for k, bit in enumerate(g):
            if bit == "1":
                px, py = x + (i * 4 + k % 3) * s, y + (k // 3) * s
                d.rectangle([px, py, px + s - 1, py + s - 1], fill=col)
    return tiny_w(text, s)


def tiny_w(text, s=1): return (len(text) * 4 - 1) * s


# ---------------- you ----------------
OUTFITS = {
    "hoodie":  dict(top=(230, 120, 60), top_d=(186, 90, 44), legs=(60, 80, 130), shoes=(240, 240, 240)),
    "pajamas": dict(top=(120, 150, 210), top_d=(90, 116, 170), legs=(120, 150, 210), shoes=(200, 160, 150)),
    "running": dict(top=(60, 190, 150), top_d=(40, 140, 110), legs=(40, 40, 52), shoes=(240, 80, 80)),
    "socks":   dict(top=(60, 190, 150), top_d=(40, 140, 110), legs=(40, 40, 52), shoes=(236, 236, 240)),     # running kit, no shoes yet
}


def you(d, x, y, pose="idle", frame=0, outfit="hoodie", mood="neutral"):
    """Poses: idle, walk, run, tired (slumped), action (looking at a phone), reach (arms out in front: pushing, typing, washing), cheer.
    Moods: neutral, happy, worried, tired. Faces right; flip to face left."""
    o = OUTFITS[outfit]
    slump = 2 if pose == "tired" else 0
    if pose in ("walk", "run"):
        a = (3 if pose == "run" else 1) * (1 if frame % 2 else -1)
        R(d, x - 3 + a, y - 7, x - 2 + a, y - 1, o["legs"]); R(d, x + 1 - a, y - 7, x + 2 - a, y - 1, o["legs"])
        d.rectangle([x - 4 + a, y - 1, x - 1 + a, y], fill=o["shoes"]); d.rectangle([x + 1 - a, y - 1, x + 4 - a, y], fill=o["shoes"])
    else:
        R(d, x - 3, y - 7, x - 2, y - 1, o["legs"]); R(d, x + 1, y - 7, x + 2, y - 1, o["legs"])
        d.rectangle([x - 4, y - 1, x - 1, y], fill=o["shoes"]); d.rectangle([x + 1, y - 1, x + 4, y], fill=o["shoes"])
    bob = -1 if pose == "run" and frame % 2 else (1 if pose == "walk" and frame % 2 else 0)
    if pose in ("cheer", "reach") and frame % 2: bob = -1
    if pose in ("idle", "action") and frame % 2: bob = 1                 # breathing: pass a slow frame, int(T * 2) % 2
    by = y - 7 + bob + slump // 2
    R(d, x - 4, by - 10 + slump, x + 4, by, o["top"]); d.rectangle([x + 2, by - 10 + slump, x + 4, by], fill=o["top_d"])
    if outfit == "hoodie":
        d.rectangle([x - 2, by - 4, x + 2, by - 2], fill=o["top_d"]); d.point((x - 1, by - 9 + slump), fill=WHITE); d.point((x + 1, by - 9 + slump), fill=WHITE)
    if outfit == "pajamas":
        for yy in range(by - 8 + slump, by, 3): d.point((x - 2, yy), fill=(240, 240, 255)); d.point((x + 1, yy + 1), fill=(240, 240, 255))
    if outfit in ("running", "socks"): d.line([x - 4, by - 6 + slump, x + 4, by - 6 + slump], fill=WHITE)
    hy = by - 10 + slump; hx = x + (1 if pose in ("tired", "reach") else 0)
    R(d, hx - 4, hy - 8, hx + 4, hy - 1, SKIN); d.rectangle([hx - 4, hy - 2, hx + 4, hy - 1], fill=SKIN_D)
    R(d, hx - 4, hy - 10, hx + 4, hy - 7, HAIR); d.rectangle([hx - 5, hy - 8, hx - 3, hy - 4], fill=HAIR); d.point((hx + 3, hy - 10), fill=lt(HAIR))
    if mood == "tired" or pose == "tired":
        d.line([hx, hy - 5, hx + 1, hy - 5], fill=K); d.line([hx + 2, hy - 5, hx + 3, hy - 5], fill=K)
        d.point((hx + 1, hy - 4), fill=(150, 110, 150)); d.point((hx + 3, hy - 4), fill=(150, 110, 150))
    elif mood == "happy":
        d.point((hx + 1, hy - 5), fill=K); d.point((hx + 3, hy - 5), fill=K); d.line([hx + 1, hy - 3, hx + 3, hy - 3], fill=(170, 60, 60))
    elif mood == "worried":
        d.point((hx + 1, hy - 5), fill=K); d.point((hx + 3, hy - 5), fill=K); d.line([hx, hy - 7, hx + 1, hy - 6], fill=K); d.line([hx + 4, hy - 7, hx + 3, hy - 6], fill=K)
        d.point((hx - 2, hy - 6), fill=(140, 200, 250))
    else:
        d.point((hx + 1, hy - 5), fill=K); d.point((hx + 3, hy - 5), fill=K)
    ac = o["top"]
    if pose == "action":
        R(d, x + 3, by - 7, x + 6, by - 6, ac); R(d, x + 6, by - 10, x + 8, by - 6, (40, 40, 50)); d.point((x + 7, by - 9), fill=(140, 220, 255))
        R(d, x - 6, by - 8, x - 5, by - 2, ac)
    elif pose == "reach":
        j = frame % 2
        R(d, x + 3, by - 8 + j, x + 8, by - 7 + j, ac); R(d, x + 3, by - 5 - j, x + 8, by - 4 - j, ac)
        d.rectangle([x + 8, by - 8 + j, x + 8, by - 7 + j], fill=SKIN); d.rectangle([x + 8, by - 5 - j, x + 8, by - 4 - j], fill=SKIN)
    elif pose == "run":
        a = 1 if frame % 2 else -1
        R(d, x - 6, by - 8 + a, x - 5, by - 4 + a, ac); R(d, x + 5, by - 8 - a, x + 6, by - 4 - a, ac)
    elif pose == "cheer":
        R(d, x - 6, by - 14, x - 5, by - 8, ac); R(d, x + 5, by - 14, x + 6, by - 8, ac)
        d.rectangle([x - 6, by - 14, x - 5, by - 14], fill=SKIN); d.rectangle([x + 5, by - 14, x + 6, by - 14], fill=SKIN)
    else:
        R(d, x - 6, by - 8 + slump, x - 5, by - 1 + slump, ac); R(d, x + 5, by - 8 + slump, x + 6, by - 1 + slump, ac)


def dressed(outfit="hoodie", mood="neutral", pose=None):
    """`you` in one outfit and mood, as a character function for `put`. With `pose` given, that pose is used whatever `put` passes."""
    return lambda d, x, y, p="idle", f=0: you(d, x, y, pose or p, f, outfit, mood)


# ---------------- the two-minute timer ----------------
def tick(d, x, y, pose="idle", frame=0, fill=None):
    """Tick, the two-minute timer. Poses: idle, walk, cheer. `fill` (0 to 1) is how much of its two minutes has gone: a red slice
    on the dial. Without it the slice follows `frame`."""
    a = (1 if frame % 2 else -1) if pose == "walk" else 0
    hop = (-2 if frame % 2 else 0) if pose == "cheer" else (-1 if frame % 2 else 0)               # it never quite stands still
    R(d, x - 4 + a, y - 1, x - 2 + a, y, RED, o=False); R(d, x + 2 - a, y - 1, x + 4 - a, y, RED, o=False)          # shoes
    d.line([x - 3 + a, y - 3, x - 3 + a, y - 2], fill=K); d.line([x + 3 - a, y - 3, x + 3 - a, y - 2], fill=K)      # legs
    cy = y - 11 + hop
    R(d, x - 1, cy - 10, x + 1, cy - 8, GOLD_D); R(d, x - 2, cy - 12, x + 2, cy - 11, RED)                          # stem and button
    if pose == "cheer":
        d.line([x - 8, cy - 3, x - 11, cy - 8], fill=K, width=2); d.line([x + 8, cy - 3, x + 11, cy - 8], fill=K, width=2)
    else:
        d.line([x - 8, cy + 1, x - 10, cy + 4 - a], fill=K, width=2); d.line([x + 8, cy + 1, x + 10, cy + 4 + a], fill=K, width=2)
    d.ellipse([x - 8, cy - 8, x + 8, cy + 8], fill=K); d.ellipse([x - 7, cy - 7, x + 7, cy + 7], fill=GOLD)
    d.arc([x - 7, cy - 7, x + 7, cy + 7], 300, 80, fill=GOLD_D); d.point((x - 5, cy - 4), fill=CREAM)
    d.ellipse([x - 5, cy - 5, x + 5, cy + 5], fill=CREAM)
    f = (frame % 8) / 8 if fill is None else max(0.0, min(1.0, fill))
    if f > .02: d.pieslice([x - 5, cy - 5, x + 5, cy + 5], -90, -90 + 360 * f, fill=(255, 168, 150))
    d.point((x, cy - 5), fill=GOLD_D)
    d.rectangle([x - 3, cy - 2, x - 2, cy - 1], fill=K); d.rectangle([x + 2, cy - 2, x + 3, cy - 1], fill=K)        # eyes
    d.point((x - 2, cy + 2), fill=K); d.line([x - 1, cy + 3, x + 1, cy + 3], fill=K); d.point((x + 2, cy + 2), fill=K)   # smile


# ---------------- the creatures in the way ----------------
def imp(d, x, y, pose="idle", frame=0):
    """The Later Imp, purple and pleased with itself, under its LATER sign. Poses: idle, walk, shock (it loses its grip on the sign)."""
    P, PD = (156, 96, 206), (110, 60, 150)
    b = -1 if frame % 2 else 0
    a = (1 if frame % 2 else -1) if pose == "walk" else 0
    R(d, x - 2 + a, y - 4, x - 1 + a, y - 1, PD); R(d, x + 1 - a, y - 4, x + 2 - a, y - 1, PD)
    d.line([x - 6, y - 5, x - 9, y - 7 + b, x - 10, y - 10 + b], fill=PD); d.point((x - 10, y - 11 + b), fill=RED)       # tail
    sy = y - 26 + b + (5 if pose == "shock" else 0); sx = x + (4 if pose == "shock" else 0)
    d.line([x + 7, y - 6 + b, x + 7, y - 21 + b], fill=(120, 80, 50))                                                    # pole
    R(d, sx - 11, sy, sx + 11, sy + 8, (250, 246, 230)); tiny(d, sx - 9, sy + 2, "LATER", (170, 40, 70))
    d.ellipse([x - 6, y - 16 + b, x + 6, y - 3 + b], fill=K); d.ellipse([x - 5, y - 15 + b, x + 5, y - 4 + b], fill=P)
    d.polygon([(x - 5, y - 13 + b), (x - 7, y - 19 + b), (x - 2, y - 15 + b)], fill=PD); d.polygon([(x + 5, y - 13 + b), (x + 7, y - 19 + b), (x + 2, y - 15 + b)], fill=PD)
    if pose == "shock":
        d.rectangle([x - 3, y - 12 + b, x - 2, y - 10 + b], fill=WHITE); d.rectangle([x + 2, y - 12 + b, x + 3, y - 10 + b], fill=WHITE)
        d.point((x - 2, y - 11 + b), fill=K); d.point((x + 2, y - 11 + b), fill=K); d.rectangle([x - 1, y - 8 + b, x + 1, y - 6 + b], fill=K)
    else:
        d.point((x - 2, y - 11 + b), fill=(255, 240, 120)); d.point((x + 2, y - 11 + b), fill=(255, 240, 120))
        d.line([x - 3, y - 8 + b, x - 1, y - 7 + b, x + 2, y - 7 + b, x + 3, y - 9 + b], fill=K)                         # smirk
    R(d, x + 5, y - 9 + b, x + 7, y - 8 + b, P)                                                                          # the hand on the pole


def note(d, x, y, pose="idle", frame=0, col=0):
    """A task: a sticky note with a face. Poses: idle (bobs), sad, done (a green tick). col picks the paper colour."""
    c = NOTE_COLS[col % len(NOTE_COLS)]
    y += (-1 if frame % 2 else 0) - 2
    R(d, x - 6, y - 14, x + 6, y, c); d.polygon([(x + 2, y), (x + 6, y), (x + 6, y - 4)], fill=dk(c, .8))
    for k in range(2): d.line([x - 4, y - 12 + k * 2, x + 3 - k * 3, y - 12 + k * 2], fill=dk(c, .75))
    if pose == "done":
        d.line([x - 4, y - 6, x - 1, y - 3, x + 4, y - 9], fill=(40, 150, 60), width=2); return
    d.point((x - 2, y - 7), fill=K); d.point((x + 2, y - 7), fill=K)
    if pose == "sad": d.line([x - 1, y - 4, x + 1, y - 4], fill=K); d.point((x - 2, y - 3), fill=K); d.point((x + 2, y - 3), fill=K)
    else: d.line([x - 1, y - 4, x + 1, y - 4], fill=K)


def brain(d, x, y, pose="idle", frame=0):
    """Your brain, at the controls. Poses: idle, look (telescope up, pointing right), alarm (it has seen the mountain)."""
    B, BD, BL = (246, 150, 170), (206, 104, 130), (255, 196, 206)
    b = -1 if frame % 2 else 0
    R(d, x - 3, y - 3, x - 2, y - 1, BD); R(d, x + 2, y - 3, x + 3, y - 1, BD)
    d.ellipse([x - 9, y - 17 + b, x + 9, y - 2 + b], fill=K); d.ellipse([x - 8, y - 16 + b, x + 8, y - 3 + b], fill=B)
    d.arc([x - 8, y - 16 + b, x + 1, y - 8 + b], 180, 20, fill=BL); d.line([x, y - 16 + b, x, y - 11 + b], fill=BD)
    d.arc([x - 6, y - 13 + b, x - 1, y - 8 + b], 200, 60, fill=BD); d.arc([x + 1, y - 14 + b, x + 7, y - 8 + b], 150, 350, fill=BD)
    if pose == "alarm":
        d.rectangle([x - 4, y - 10 + b, x - 2, y - 7 + b], fill=WHITE); d.rectangle([x + 2, y - 10 + b, x + 4, y - 7 + b], fill=WHITE)
        d.point((x - 3, y - 8 + b), fill=K); d.point((x + 3, y - 8 + b), fill=K); d.rectangle([x - 1, y - 6 + b, x + 1, y - 4 + b], fill=K)
        d.point((x + 9, y - 16 + b), fill=(140, 200, 250)); d.point((x + 10, y - 14 + b), fill=(140, 200, 250))
    else:
        d.point((x - 3, y - 8 + b), fill=K); d.point((x + 3, y - 8 + b), fill=K); d.line([x - 1, y - 5 + b, x + 1, y - 5 + b], fill=K)
    if pose == "look":
        d.line([x + 3, y - 8 + b, x + 13, y - 14 + b], fill=K, width=4); d.line([x + 4, y - 8 + b, x + 12, y - 13 + b], fill=(200, 160, 60), width=2)
        d.rectangle([x + 12, y - 16 + b, x + 14, y - 13 + b], fill=(140, 220, 255))


def mountain(d, x, y, frame=0, face="monster"):
    """The task as your brain sees it, 96 wide and 76 tall with (x, y) at the bottom centre. face: none (just a mountain of things
    to do), monster (eyes, teeth, claws), worried (it has noticed you starting), cute (nearly harmless)."""
    pts = [(x - 40, y), (x - 33, y - 16), (x - 27, y - 22), (x - 21, y - 38), (x - 13, y - 46), (x - 7, y - 58), (x, y - 64), (x + 6, y - 56),
           (x + 12, y - 50), (x + 17, y - 52), (x + 24, y - 34), (x + 31, y - 24), (x + 36, y - 10), (x + 40, y)]
    if face == "monster":                                                # rocky arms, raised, behind the body
        j = -1 if frame % 2 else 0
        for s in (-1, 1):
            arm = [(x + s * 30, y - 12), (x + s * 38, y - 24 + j), (x + s * 40, y - 38 + j), (x + s * 45, y - 36 + j), (x + s * 44, y - 22 + j), (x + s * 36, y - 8)]
            d.polygon(arm, fill=ROCK_D, outline=K)
            for c in (-3, 0, 3): d.polygon([(x + s * 42 + c - 1, y - 37 + j), (x + s * 42 + c, y - 42 + j), (x + s * 42 + c + 1, y - 37 + j)], fill=SNOW, outline=K)
    d.polygon(pts, fill=ROCK)
    d.polygon([(x, y - 64), (x + 6, y - 56), (x + 12, y - 50), (x + 17, y - 52), (x + 24, y - 34), (x + 31, y - 24), (x + 36, y - 10), (x + 40, y),
               (x + 16, y), (x + 20, y - 22), (x + 9, y - 40)], fill=ROCK_D)
    d.polygon([(x - 27, y - 22), (x - 21, y - 38), (x - 13, y - 46), (x - 16, y - 30), (x - 24, y - 14)], fill=ROCK_L)
    d.polygon([(x - 8, y - 56), (x, y - 63), (x + 6, y - 55), (x + 3, y - 51), (x, y - 55), (x - 3, y - 50), (x - 6, y - 54)], fill=SNOW)
    d.line(pts + [pts[0]], fill=K)
    d.line([x, y - 64, x, y - 72], fill=K); d.polygon([(x + 1, y - 72), (x + 7, y - 70), (x + 1, y - 68)], fill=RED)       # the flag on top
    for i, (px, py) in enumerate([(-31, -12), (-20, -28), (24, -20), (27, -7), (-12, -9), (9, -11), (-36, -5), (16, -40), (-3, -14)]):   # stuck-on tasks
        c = NOTE_COLS[i % 4]; R(d, x + px, y + py, x + px + 3, y + py + 3, c); d.point((x + px + 3, y + py + 3), fill=dk(c))
    if face == "monster":
        R(d, x - 15, y - 41, x - 8, y - 36, (255, 230, 90), o=True); R(d, x + 2, y - 41, x + 9, y - 36, (255, 230, 90), o=True)
        d.rectangle([x - 11, y - 40, x - 9, y - 37], fill=K); d.rectangle([x + 3, y - 40, x + 5, y - 37], fill=K)
        d.line([x - 17, y - 46, x - 7, y - 42], fill=K, width=2); d.line([x + 11, y - 46, x + 1, y - 42], fill=K, width=2)
        o = 1 if frame % 2 else 0
        d.rectangle([x - 14, y - 31, x + 9, y - 21 + o], fill=K); d.rectangle([x - 13, y - 30, x + 8, y - 22 + o], fill=(120, 30, 50))
        for tx in range(x - 13, x + 7, 4):
            d.polygon([(tx, y - 30), (tx + 3, y - 30), (tx + 1, y - 27)], fill=SNOW); d.polygon([(tx + 2, y - 22 + o), (tx + 5, y - 22 + o), (tx + 3, y - 25 + o)], fill=SNOW)
    elif face == "worried":
        R(d, x - 14, y - 42, x - 8, y - 36, WHITE); R(d, x + 2, y - 42, x + 8, y - 36, WHITE)
        d.rectangle([x - 13, y - 39, x - 12, y - 38], fill=K); d.rectangle([x + 3, y - 39, x + 4, y - 38], fill=K)
        d.line([x - 16, y - 44, x - 8, y - 46], fill=K); d.line([x + 10, y - 44, x + 2, y - 46], fill=K)
        d.line([x - 8, y - 26, x - 5, y - 28, x - 2, y - 26, x + 1, y - 28, x + 4, y - 26], fill=K, width=2)
        if frame % 2: d.polygon([(x + 14, y - 44), (x + 12, y - 40), (x + 16, y - 40)], fill=(140, 200, 250))
    elif face == "cute":
        d.rectangle([x - 12, y - 40, x - 9, y - 37], fill=K); d.rectangle([x + 3, y - 40, x + 6, y - 37], fill=K)
        d.point((x - 12, y - 40), fill=WHITE); d.point((x + 3, y - 40), fill=WHITE)
        d.rectangle([x - 16, y - 34, x - 13, y - 33], fill=(255, 150, 170)); d.rectangle([x + 8, y - 34, x + 11, y - 33], fill=(255, 150, 170))
        d.line([x - 6, y - 32, x - 4, y - 30, x - 1, y - 30, x + 1, y - 32], fill=K, width=2)


def pebble(d, x, y, pose="idle", frame=0):
    """What is left of the monster once you have started a few times: a pebble with the same snow cap and flag. Poses: idle, walk."""
    h = (-2 if frame % 2 else 0) if pose == "walk" else (-1 if frame % 2 else 0)
    y += h
    d.polygon([(x - 7, y), (x - 6, y - 5), (x - 3, y - 10), (x, y - 12), (x + 3, y - 10), (x + 6, y - 5), (x + 7, y)], fill=ROCK, outline=K)
    d.polygon([(x, y - 11), (x + 3, y - 9), (x + 5, y - 5), (x + 6, y - 1), (x + 3, y - 1)], fill=ROCK_D)
    d.polygon([(x - 2, y - 10), (x, y - 11), (x + 2, y - 10), (x, y - 8)], fill=SNOW)
    d.line([x, y - 12, x, y - 16], fill=K); d.rectangle([x + 1, y - 16, x + 3, y - 15], fill=RED)
    d.point((x - 3, y - 6), fill=K); d.point((x + 1, y - 6), fill=K); d.line([x - 2, y - 3, x, y - 3], fill=K)
    d.point((x - 5, y - 4), fill=(255, 150, 170)); d.point((x + 3, y - 4), fill=(255, 150, 170))


# ---------------- props: (x, y) is the bottom centre ----------------
def bed(d, x, y):
    R(d, x - 30, y - 12, x + 30, y - 4, (120, 80, 56)); R(d, x - 32, y - 24, x - 28, y, (100, 66, 46)); R(d, x + 28, y - 16, x + 32, y, (100, 66, 46))
    R(d, x - 27, y - 16, x + 27, y - 12, (240, 240, 250)); R(d, x - 26, y - 19, x - 16, y - 15, WHITE)
    R(d, x - 12, y - 17, x + 27, y - 11, (90, 110, 180)); d.line([x - 12, y - 14, x + 27, y - 14], fill=(110, 130, 200))


def phone(d, x, y, notes=0, sent=False):
    R(d, x - 6, y - 20, x + 6, y, (40, 40, 52)); d.rectangle([x - 5, y - 18, x + 5, y - 2], fill=(140, 200, 250))
    for k in range(min(notes, 4)): d.rectangle([x - 4, y - 17 + k * 4, x + 4, y - 15 + k * 4], fill=WHITE); d.point((x - 3, y - 16 + k * 4), fill=RED)
    if sent:
        d.rectangle([x - 4, y - 16, x + 1, y - 13], fill=WHITE); d.rectangle([x - 1, y - 10, x + 4, y - 7], fill=(120, 220, 130))
        d.line([x, y - 9, x + 1, y - 8, x + 3, y - 10], fill=(30, 110, 50))
    elif notes:
        d.ellipse([x + 2, y - 25, x + 10, y - 17], fill=K); d.ellipse([x + 3, y - 24, x + 9, y - 18], fill=(230, 50, 60)); tiny(d, x + 5, y - 23, str(min(notes, 9)), WHITE)


def laptop(d, x, y, lines=0, on=True):
    """lines: how many lines of writing are on the page (0 is the blank page and its cursor). on=False is the closed, dark screen."""
    R(d, x - 20, y - 26, x + 20, y - 4, (60, 60, 72)); d.rectangle([x - 18, y - 24, x + 18, y - 6], fill=WHITE if on else (34, 34, 44))
    if on:
        d.rectangle([x - 18, y - 24, x + 18, y - 23], fill=(90, 140, 220))
        for k in range(min(lines, 5)): d.line([x - 15, y - 20 + k * 3, x + 13 - (k * 5) % 9, y - 20 + k * 3], fill=(120, 120, 140))
        if lines < 5: d.line([x - 15, y - 21 + lines * 3, x - 15, y - 19 + lines * 3], fill=K)
    else: d.line([x - 14, y - 10, x - 6, y - 20], fill=(60, 60, 76))
    R(d, x - 24, y - 4, x + 24, y, (150, 150, 164)); d.line([x - 6, y - 2, x + 6, y - 2], fill=(120, 120, 134))


def plate(d, x, y, clean=True):
    """One plate, standing on its edge."""
    d.ellipse([x - 5, y - 11, x + 5, y], fill=K); d.ellipse([x - 4, y - 10, x + 4, y - 1], fill=WHITE if clean else (214, 206, 180))
    d.ellipse([x - 2, y - 8, x + 2, y - 3], outline=(190, 200, 220) if clean else (160, 140, 100))
    if not clean: d.point((x - 1, y - 6), fill=(150, 100, 60)); d.point((x + 2, y - 4), fill=(120, 150, 70))


def dish_tower(d, x, y, n=8, frame=0, city=True):
    """The dishes: n dirty plates in a leaning stack. With city=True they have been there long enough to have a flag and citizens."""
    for k in range(n):
        ox = int(round(math.sin(k * 1.3) * 1.5)); yy = y - k * 3
        R(d, x - 7 + ox, yy - 2, x + 7 + ox, yy - 1, (226, 220, 200) if k % 2 else (240, 236, 220)); d.point((x - 4 + ox + (k * 5) % 9, yy - 1), fill=(150, 110, 70))
    if city and n >= 3:
        top = y - n * 3; ox = int(round(math.sin((n - 1) * 1.3) * 1.5))
        d.line([x + ox, top, x + ox, top - 8], fill=K); d.polygon([(x + ox + 1, top - 8), (x + ox + 6, top - 6), (x + ox + 1, top - 4)], fill=(90, 190, 110))
        for i in range(2):                                              # two citizens, pacing
            cx = x + ox - 5 + ((frame + i * 5) % 10 if (frame // 10 + i) % 2 == 0 else 9 - (frame + i * 5) % 10)
            d.rectangle([cx, top - 3, cx, top - 1], fill=(120, 170, 80)); d.point((cx, top - 4), fill=K)


def sink(d, x, y, water=False, frame=0):
    """A kitchen counter with a basin and a tap, 60 wide. Dishes are drawn separately (dish_tower, plate)."""
    R(d, x - 30, y - 30, x + 30, y, (226, 222, 210)); d.rectangle([x - 30, y - 30, x + 30, y - 26], fill=(156, 156, 168))
    d.rectangle([x - 26, y - 20, x - 4, y - 3], outline=(190, 186, 172)); d.rectangle([x + 4, y - 20, x + 26, y - 3], outline=(190, 186, 172))
    d.point((x - 7, y - 12), fill=K); d.point((x + 7, y - 12), fill=K)
    R(d, x - 12, y - 28, x + 16, y - 24, (170, 206, 232))
    d.line([x + 2, y - 40, x + 2, y - 30], fill=K, width=4); d.line([x + 2, y - 40, x + 2, y - 30], fill=(180, 180, 192), width=2)
    d.line([x + 1, y - 41, x + 9, y - 41], fill=K, width=4); d.line([x + 2, y - 41, x + 8, y - 41], fill=(180, 180, 192), width=2)
    d.point((x - 1, y - 33), fill=RED)
    if water:
        for yy in range(y - 38, y - 25): d.point((x + 8 + ((yy + frame) % 3 == 0), yy), fill=(190, 230, 255)); d.point((x + 7, yy), fill=(140, 200, 250))


def rack(d, x, y, n=0):
    """A drying rack holding n clean plates."""
    for k in range(n): plate(d, x - 12 + k * 5, y - 2, clean=True)
    R(d, x - 16, y - 2, x + 16, y, (150, 110, 70));
    for k in range(-14, 16, 5): d.line([x + k, y - 6, x + k, y - 2], fill=(110, 78, 50))


def shoes(d, x, y):
    for ox in (-8, 6):
        d.polygon([(x + ox - 6, y), (x + ox - 6, y - 5), (x + ox - 1, y - 7), (x + ox + 6, y - 3), (x + ox + 7, y)], fill=K)
        d.polygon([(x + ox - 5, y - 1), (x + ox - 5, y - 5), (x + ox - 1, y - 6), (x + ox + 5, y - 3), (x + ox + 6, y - 1)], fill=(240, 80, 80))
        d.line([x + ox - 5, y - 1, x + ox + 6, y - 1], fill=WHITE); d.point((x + ox - 1, y - 5), fill=WHITE)


def boulder(d, x, y, rot=0.0, asleep=True):
    """A thing at rest: a round stone 30 across. rot (radians) turns its marks as it rolls; asleep gives it moss and closed eyes."""
    S, SD, SL = (150, 140, 130), (112, 102, 98), (190, 182, 170)
    cy = y - 15
    d.ellipse([x - 15, cy - 15, x + 15, cy + 15], fill=K); d.ellipse([x - 14, cy - 14, x + 14, cy + 14], fill=S)
    d.chord([x - 14, cy - 14, x + 14, cy + 14], 20, 160, fill=SD); d.arc([x - 12, cy - 12, x + 12, cy + 12], 200, 260, fill=SL)
    for k, r in enumerate((9, 5, 10, 7)):
        a = rot + k * 1.7; px, py = x + math.cos(a) * r, cy + math.sin(a) * r
        d.rectangle([px - 1, py - 1, px + 1, py], fill=SD if k % 2 else SL)
    if asleep:
        d.chord([x - 13, cy - 14, x + 9, cy - 4], 180, 360, fill=(110, 170, 80)); d.point((x - 6, cy - 8), fill=(150, 210, 100)); d.point((x + 2, cy - 11), fill=(150, 210, 100))
        d.line([x - 7, cy, x - 4, cy], fill=K); d.line([x + 2, cy, x + 5, cy], fill=K); d.line([x - 2, cy + 5, x, cy + 5], fill=K)


# ---------------- the character sheet ----------------
def sheet():
    """Three cast_sheet() panels side by side: the characters, the monster's four faces, the props.
    (One cast_sheet() call does not measure the row labels, so with props beside them the labels run into the props column;
    a blank 150-px prop gives the labels room, and the two prop panels have their empty character column cut off.)"""
    def small_things(d, x, y):
        shoes(d, x - 28, y); phone(d, x, y, notes=3); plate(d, x + 16, y, clean=False); plate(d, x + 30, y)
    def kitchen(d, x, y):
        sink(d, x - 2, y, water=True); dish_tower(d, x - 24, y - 31, 6); rack(d, x + 38, y, 2)
    rows = [("you (hoodie)", dressed("hoodie", "neutral"), ["idle", "walk", "walk", "action", "reach", "cheer"]),
            ("you (pajamas, tired)", dressed("pajamas", "tired"), ["idle", "tired", "walk", "walk"]),
            ("you (running, socks first)", lambda d, x, y, p, f: you(d, x, y, "idle" if p == "socks" else p, f, "socks" if p == "socks" else "running", "happy"), ["socks", "idle", "run", "run", "cheer"]),
            ("tick, the timer", tick, ["idle", "idle", "walk", "walk", "cheer", "cheer"]),
            ("the later imp", imp, ["idle", "walk", "walk", "shock"]),
            ("a task", note, ["idle", "idle", "sad", "done"]),
            ("your brain", brain, ["idle", "look", "alarm"]),
            ("pebble (the monster, later)", pebble, ["idle", "idle", "walk", "walk"])]
    faces = [("the task: a mountain", lambda d, x, y: mountain(d, x, y, 0, "none"), 100, 76),
             ("... a monster", lambda d, x, y: mountain(d, x, y, 1, "monster"), 100, 76),
             ("... worried", lambda d, x, y: mountain(d, x, y, 1, "worried"), 100, 76),
             ("... nearly harmless", lambda d, x, y: mountain(d, x, y, 0, "cute"), 100, 76)]
    props = [("bed", bed, 110, 26), ("laptop: off, written", lambda d, x, y: (laptop(d, x - 30, y, on=False), laptop(d, x + 24, y, lines=3)), 110, 28),
             ("sink, dishes, rack", kitchen, 110, 58), ("boulder: at rest, rolling", lambda d, x, y: (boulder(d, x - 20, y), boulder(d, x + 20, y, 1.0, False)), 110, 32),
             ("shoes, phone, plates", small_things, 110, 26)]
    left = cast_sheet("The Two-Minute Rule", rows, [("", lambda d, x, y: None, 110, 0)], scale=1)
    cut = 4 * 26 + 16                                                  # the character column cast_sheet leaves when there are no rows
    parts = [left] + [p.crop((cut, 0, p.width, p.height)) for p in (cast_sheet(" ", [], faces, scale=1), cast_sheet(" ", [], props, scale=1))]
    out = Image.new("RGB", (sum(p.width for p in parts), max(p.height for p in parts)), (30, 26, 38)); x = 0
    for p in parts: out.paste(p, (x, 0)); x += p.width
    return out.resize((out.width * 3, out.height * 3), Image.NEAREST)
