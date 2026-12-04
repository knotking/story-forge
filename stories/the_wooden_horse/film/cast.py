"""The Wooden Horse: the cast and the props, drawn in code.

Every character is fn(d, x, y, pose="idle", frame=0) with its feet at (x, y), about 28 px tall, a 1-px dark outline K, and
faces right (the scenes flip it to face left). Every prop is fn(d, x, y, ...) with (x, y) its bottom centre.
Greeks are bronze, blue and red; Trojans are purple, teal, green and gold, so a glance tells the sides apart.
Started from the skill's casts/troy_greeks_trojans.py; Odysseus, the builder, King Priam, the priest, the big wall, the far
city, the gift, the tents and the fire were added for this story. `sheet()` at the bottom is the character sheet."""
import math
from PIL import Image, ImageDraw
from engine import cast_sheet

K = (26, 22, 30)                                                     # the outline
SKIN, SKIN_D = (236, 190, 150), (196, 146, 110)                      # Greeks
SKIN2, SKIN2_D = (196, 140, 96), (156, 104, 70)                      # Trojans
BRONZE, BRONZE_D, BRONZE_L = (206, 150, 60), (150, 100, 40), (250, 210, 120)
RED, RED_D = (200, 40, 40), (140, 24, 30)
BLUE, BLUE_D = (40, 70, 150), (28, 48, 110)
PURP, PURP_D = (110, 50, 130), (74, 32, 92)
TEAL = (40, 140, 140)
GOLD = (240, 200, 60)
WOOD, WOOD_D, WOOD_L, WOOD_DD = (176, 120, 66), (130, 84, 46), (214, 164, 100), (92, 58, 34)
STONE, STONE_D, STONE_L = (212, 190, 150), (168, 146, 110), (236, 220, 186)
ROPE = (224, 200, 150)


def R(d, x0, y0, x1, y1, c, o=True):
    """A filled box, with the outline unless o is False."""
    if o: d.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=K)
    d.rectangle([x0, y0, x1, y1], fill=c)


def legs(d, x, y, frame, pose, col, sandal=(120, 80, 50)):
    if pose == "walk":
        a, b = (-2, 2) if frame % 2 == 0 else (0, 0)
        R(d, x - 3 + a, y - 7, x - 2 + a, y - 1, col); R(d, x + 1 + b, y - 7, x + 2 + b, y - 1, col)
        d.rectangle([x - 4 + a, y - 1, x - 1 + a, y], fill=sandal); d.rectangle([x + b, y - 1, x + 3 + b, y], fill=sandal)
    elif pose == "crouch":
        R(d, x - 4, y - 3, x - 1, y - 1, col); R(d, x + 1, y - 3, x + 4, y - 1, col)
    else:
        R(d, x - 3, y - 7, x - 2, y - 1, col); R(d, x + 1, y - 7, x + 2, y - 1, col)
        d.rectangle([x - 4, y - 1, x - 1, y], fill=sandal); d.rectangle([x + 1, y - 1, x + 4, y], fill=sandal)


def head(d, x, y, skin, skin_d, eye=(20, 20, 28), beard=None, hair=None, shut=False):
    R(d, x - 3, y - 6, x + 3, y, skin)
    d.rectangle([x - 3, y - 1, x + 3, y], fill=skin_d)
    if shut: d.line([x + 1, y - 3, x + 3, y - 3], fill=skin_d)
    else: d.point((x + 1, y - 4), fill=eye); d.point((x + 3, y - 4), fill=eye)
    if beard: d.rectangle([x - 2, y - 2, x + 3, y], fill=beard)
    if hair: d.rectangle([x - 3, y - 7, x + 3, y - 5], fill=hair); d.rectangle([x - 4, y - 6, x - 2, y - 2], fill=hair)


# ---------------- the Greeks ----------------
def _helmet(d, x, hy, crest, crest_l):
    R(d, x - 4, hy - 9, x + 4, hy - 4, BRONZE)                                             # a Corinthian helmet
    d.rectangle([x - 4, hy - 4, x - 2, hy], fill=BRONZE); d.rectangle([x + 3, hy - 4, x + 4, hy - 1], fill=BRONZE_D)
    d.point((x - 2, hy - 7), fill=BRONZE_L)
    R(d, x - 5, hy - 13, x + 3, hy - 10, crest); d.line([x - 5, hy - 13, x + 3, hy - 13], fill=crest_l)


def _greek(d, x, y, pose, frame, chief):
    """A hoplite. Poses: idle, walk, crouch (hiding behind the shield), sit (worn out, helmet off), climb (seen from behind),
    and for the chief: think, idea, shh."""
    tunic, tunic_d = ((240, 240, 230), (190, 190, 186)) if chief else (BLUE, BLUE_D)
    crest, crest_l = (GOLD, (255, 240, 150)) if chief else (RED, (255, 120, 110))
    boss = (30, 30, 40) if chief else RED
    beard = (90, 56, 34) if chief else None
    if pose == "sit":
        R(d, x - 12, y - 6, x - 7, y - 1, BRONZE); R(d, x - 13, y - 9, x - 8, y - 8, crest)   # the helmet, set down
        R(d, x - 1, y - 3, x + 7, y - 1, SKIN_D); d.rectangle([x + 7, y - 4, x + 8, y], fill=(120, 80, 50))
        by = y - 3 + frame % 2
        if chief: R(d, x - 6, by - 9, x - 4, by, RED)
        R(d, x - 4, by - 9, x + 3, by, BRONZE); d.rectangle([x - 4, by - 2, x + 3, by], fill=tunic)
        R(d, x + 2, by - 6, x + 5, by - 4, SKIN)                                            # an arm on the knee
        head(d, x + 1, by - 8, SKIN, SKIN_D, beard=beard, hair=(84, 54, 34), shut=True)
        return
    if pose == "climb":
        up = frame % 2
        R(d, x - 3, y - 7 - up, x - 2, y - 1 - up, SKIN_D); R(d, x + 1, y - 6 + up, x + 2, y - 1 + up * 0, SKIN_D)
        by = y - 8
        R(d, x - 4, by - 10, x + 4, by, BRONZE); d.rectangle([x - 4, by - 3, x + 4, by], fill=tunic)
        R(d, x - 6, by - 14 - up * 2, x - 5, by - 7, SKIN); R(d, x + 5, by - 12 + up * 2, x + 6, by - 7, SKIN)   # arms reaching up
        d.ellipse([x - 6, by - 11, x + 6, by + 1], fill=K); d.ellipse([x - 5, by - 10, x + 5, by], fill=BRONZE)  # shield on the back
        d.ellipse([x - 2, by - 7, x + 2, by - 3], fill=boss)
        hy = by - 10
        R(d, x - 4, hy - 8, x + 4, hy - 1, BRONZE); d.point((x - 2, hy - 6), fill=BRONZE_L)
        R(d, x - 1, hy - 12, x + 1, hy - 9, crest)
        return
    if pose == "crouch": y += 4
    legs(d, x, y, frame, pose, SKIN_D)
    by = y - 8 + (1 if pose == "walk" and frame % 2 else 0)
    if chief: R(d, x - 6, by - 10, x - 3, by + 3, RED)                                      # the cape
    R(d, x - 4, by - 10, x + 4, by, BRONZE)                                                 # the cuirass
    d.rectangle([x - 4, by - 3, x + 4, by], fill=tunic); d.line([x - 4, by - 1, x + 4, by - 1], fill=tunic_d)
    d.point((x - 1, by - 8), fill=BRONZE_L); d.point((x + 1, by - 6), fill=BRONZE_D)
    hy = by - 10
    head(d, x, hy, SKIN, SKIN_D, beard=beard)
    _helmet(d, x, hy, crest, crest_l)
    if pose in ("think", "idea", "shh"):                                                    # hands free: no spear, no shield
        R(d, x - 6, by - 8, x - 5, by - 3, SKIN)
        if pose == "think": R(d, x + 5, by - 9, x + 6, by - 6, SKIN); d.rectangle([x + 3, hy - 1, x + 5, hy + 1], fill=SKIN)
        elif pose == "idea": R(d, x + 5, hy - 11, x + 6, hy - 1, SKIN)
        else: R(d, x + 5, by - 9, x + 6, by - 7, SKIN); d.rectangle([x + 2, hy - 3, x + 3, hy + 2], fill=SKIN); d.point((x + 2, hy - 4), fill=K)
        d.rectangle([x - 3, by - 5, x + 3, by - 4], fill=(110, 70, 40))                     # a sword belt
        return
    if pose != "crouch":                                                                    # the spear
        sx = x + 6
        d.line([sx, hy - 16, sx, y], fill=(120, 80, 46), width=1); d.polygon([(sx - 1, hy - 16), (sx + 1, hy - 16), (sx, hy - 20)], fill=(210, 210, 220))
        R(d, x + 4, by - 9, x + 6, by - 6, SKIN)
    sh = x - 4 if pose != "crouch" else x + 2                                               # the round shield
    d.ellipse([sh - 7, by - 12, sh + 5, by + 0], fill=K); d.ellipse([sh - 6, by - 11, sh + 4, by - 1], fill=BRONZE)
    d.ellipse([sh - 4, by - 9, sh + 2, by - 3], fill=boss); d.point((sh - 1, by - 6), fill=BRONZE_L)


def greek_soldier(d, x, y, pose="idle", frame=0): _greek(d, x, y, pose, frame, False)
def odysseus(d, x, y, pose="idle", frame=0): _greek(d, x, y, pose, frame, True)


def builder(d, x, y, pose="idle", frame=0):
    """A Greek shipwright, no armour. Poses: idle, walk, hammer (two frames), carry (a plank overhead)."""
    legs(d, x, y, frame, "walk" if pose in ("walk", "carry") else "idle", SKIN_D)
    by = y - 8 + (1 if pose in ("walk", "carry") and frame % 2 else 0)
    R(d, x - 4, by - 10, x + 4, by, BLUE); d.rectangle([x + 1, by - 10, x + 4, by - 7], fill=SKIN)       # one bare shoulder
    d.line([x - 4, by - 4, x + 4, by - 4], fill=(110, 70, 40)); d.line([x - 4, by - 1, x + 4, by - 1], fill=BLUE_D)
    hy = by - 10
    head(d, x, hy, SKIN, SKIN_D, hair=(70, 46, 30)); d.rectangle([x - 3, hy - 6, x + 3, hy - 6], fill=RED)   # a red headband
    if pose == "carry":
        R(d, x - 6, hy - 8, x - 5, hy - 1, SKIN); R(d, x + 5, hy - 8, x + 6, hy - 1, SKIN)
        R(d, x - 13, hy - 11, x + 13, hy - 9, WOOD_L); d.line([x - 13, hy - 9, x + 13, hy - 9], fill=WOOD_D)
    elif pose == "hammer" and frame % 2 == 0:                                                # the hammer raised
        R(d, x - 6, by - 8, x - 5, by - 3, SKIN); R(d, x + 5, hy - 7, x + 6, hy, SKIN)
        d.line([x + 6, hy - 13, x + 6, hy - 7], fill=WOOD_DD); R(d, x + 4, hy - 16, x + 9, hy - 14, (130, 130, 144))
    elif pose == "hammer":                                                                   # the hammer down
        R(d, x - 6, by - 8, x - 5, by - 3, SKIN); R(d, x + 5, by - 8, x + 8, by - 7, SKIN)
        d.line([x + 8, by - 8, x + 12, by - 8], fill=WOOD_DD); R(d, x + 12, by - 11, x + 14, by - 5, (130, 130, 144))
    else:
        R(d, x - 6, by - 8, x - 5, by - 3, SKIN); R(d, x + 5, by - 8, x + 6, by - 3, SKIN)
        d.line([x + 7, by - 4, x + 7, by + 2], fill=WOOD_DD); R(d, x + 6, by + 2, x + 9, by + 3, (130, 130, 144))


# ---------------- the Trojans ----------------
def trojan_guard(d, x, y, pose="idle", frame=0):
    """Poses: idle, walk, celebrate (a cup raised), doze (asleep on his feet)."""
    legs(d, x, y, frame, pose, (70, 50, 80))
    by = y - 8 + (1 if pose == "walk" and frame % 2 else 0)
    R(d, x - 5, by - 10, x - 2, by + 2, PURP_D)                                              # the cloak
    R(d, x - 4, by - 10, x + 4, by, PURP)
    d.rectangle([x - 4, by - 7, x + 4, by - 6], fill=BRONZE)                                 # the belt
    for i in range(-3, 5, 2): d.point((x + i, by - 3), fill=PURP_D)
    hy = by - 10 + (2 if pose == "doze" else 0)
    head(d, x, hy, SKIN2, SKIN2_D, beard=(40, 30, 30), shut=pose == "doze")
    R(d, x - 4, hy - 9, x + 4, hy - 5, (190, 190, 200)); d.rectangle([x - 4, hy - 5, x - 3, hy - 1], fill=(160, 160, 172))   # a helmet with a forward crest
    R(d, x - 1, hy - 13, x + 5, hy - 10, TEAL); d.point((x + 5, hy - 9), fill=TEAL)
    if pose == "celebrate":
        up = frame % 2
        R(d, x - 6, hy - 6 + up, x - 5, hy - 2 + up, SKIN2); R(d, x + 5, hy - 6 - up, x + 6, hy - 2, SKIN2)
        d.rectangle([x + 5, hy - 9 - up, x + 7, hy - 7 - up], fill=GOLD); d.point((x + 6, hy - 9 - up), fill=(150, 30, 60))
        return
    R(d, x + 3, by - 13, x + 8, by + 1, (150, 40, 40)); d.rectangle([x + 4, by - 12, x + 7, by - 11], fill=BRONZE)             # a tall shield
    d.rectangle([x + 4, by - 1, x + 7, by], fill=BRONZE); d.line([x + 5, by - 9, x + 6, by - 4], fill=BRONZE_L)
    lean = 2 if pose == "doze" else 0
    d.line([x - 7 - lean, y - 38, x - 7, y], fill=(120, 80, 46)); d.polygon([(x - 8 - lean, y - 38), (x - 6 - lean, y - 38), (x - 7 - lean, y - 42)], fill=(210, 210, 220))


def citizen(d, x, y, pose="idle", frame=0, woman=False):
    """Poses: idle, walk, celebrate (hopping, a cup raised)."""
    robe, robe_d = ((230, 200, 120), (190, 156, 80)) if woman else ((90, 140, 90), (60, 104, 64))
    skin, skin_d = (SKIN, SKIN_D) if woman else (SKIN2, SKIN2_D)
    y += -2 if pose == "celebrate" and frame % 2 else 0
    if woman:
        y += 1 if pose == "walk" and frame % 2 else 0
        R(d, x - 4, y - 16, x + 4, y - 1, robe); d.line([x - 1, y - 12, x - 1, y - 1], fill=robe_d)
        d.rectangle([x - 4, y - 11, x + 4, y - 10], fill=(200, 60, 80))
        if pose == "walk": d.rectangle([x - 3 + 3 * (frame % 2), y - 1, x - 1 + 3 * (frame % 2), y], fill=(120, 80, 50))
    else:
        legs(d, x, y, frame, "walk" if pose == "walk" else "idle", skin_d)
        R(d, x - 4, y - 16, x + 4, y - 6, robe); d.line([x - 4, y - 14, x + 4, y - 8], fill=robe_d)
    hy = y - 16
    if woman:
        head(d, x, hy, skin, skin_d)
        R(d, x - 4, hy - 8, x + 3, hy - 5, (60, 34, 24)); d.rectangle([x - 5, hy - 6, x - 3, hy + 3], fill=(60, 34, 24))
        d.rectangle([x - 4, hy - 8, x + 3, hy - 8], fill=GOLD)                               # a headband
    else:
        head(d, x, hy, skin, skin_d, beard=(50, 36, 30), hair=(50, 36, 30))
        d.rectangle([x - 3, hy - 8, x + 3, hy - 7], fill=(60, 140, 60)); d.point((x + 4, hy - 8), fill=(60, 140, 60))   # a laurel
    if pose == "celebrate":
        up = frame % 2
        R(d, x - 6, hy - 5 - up, x - 5, hy, skin); R(d, x + 5, hy - 5 - (1 - up), x + 6, hy, skin)
        d.rectangle([x + 5, hy - 9 - (1 - up), x + 7, hy - 6 - (1 - up)], fill=GOLD); d.point((x + 6, hy - 9 - (1 - up)), fill=(150, 30, 60))
    else:
        R(d, x - 5, hy + 2, x - 4, hy + 8, skin); R(d, x + 4, hy + 2, x + 5, hy + 8, skin)


def citizen_woman(d, x, y, pose="idle", frame=0): citizen(d, x, y, pose, frame, woman=True)


def priam(d, x, y, pose="idle", frame=0):
    """The king of Troy. Poses: idle, walk, decree (the staff raised)."""
    y += 1 if pose == "walk" and frame % 2 else 0
    R(d, x - 6, y - 17, x - 4, y - 4, (150, 40, 70))                                         # a crimson cloak
    R(d, x - 4, y - 17, x + 4, y - 1, PURP); d.rectangle([x - 4, y - 3, x + 4, y - 2], fill=GOLD); d.line([x, y - 16, x, y - 4], fill=GOLD)
    d.rectangle([x - 3 + 3 * (frame % 2 if pose == "walk" else 0), y - 1, x - 1 + 3 * (frame % 2 if pose == "walk" else 0), y], fill=(120, 80, 50))
    hy = y - 17
    head(d, x, hy, SKIN2, SKIN2_D, beard=(232, 232, 236), hair=(232, 232, 236))
    d.rectangle([x - 2, hy + 1, x + 2, hy + 3], fill=(232, 232, 236))                        # the long beard
    R(d, x - 3, hy - 9, x + 3, hy - 7, GOLD); d.point((x - 3, hy - 11), fill=GOLD); d.point((x, hy - 11), fill=GOLD); d.point((x + 3, hy - 11), fill=GOLD)
    d.point((x, hy - 8), fill=RED)
    if pose == "decree":
        R(d, x + 5, hy - 5, x + 6, hy + 2, SKIN2); d.line([x + 8, hy - 15, x + 8, hy + 2], fill=WOOD_DD); R(d, x + 7, hy - 18, x + 9, hy - 16, GOLD)
        R(d, x - 6, hy + 2, x - 5, hy + 7, SKIN2)
    else:
        R(d, x + 5, hy + 3, x + 6, hy + 7, SKIN2); d.line([x + 8, hy - 8, x + 8, y], fill=WOOD_DD); R(d, x + 7, hy - 11, x + 9, hy - 9, GOLD)


def priest(d, x, y, pose="idle", frame=0):
    """The priest who warns against the horse. Poses: idle, walk, shout (the torch held high)."""
    y += 1 if pose == "walk" and frame % 2 else 0
    R(d, x - 4, y - 17, x + 4, y - 1, (238, 234, 222)); d.line([x - 4, y - 16, x + 4, y - 8], fill=RED, width=2)   # white robe, red sash
    d.line([x + 2, y - 7, x + 2, y - 1], fill=(200, 196, 184))
    hy = y - 17
    head(d, x, hy, SKIN2, SKIN2_D, beard=(170, 170, 176), hair=(170, 170, 176))
    d.rectangle([x - 2, hy + 1, x + 2, hy + 2], fill=(170, 170, 176))
    f = frame % 2
    if pose == "shout":
        d.point((x + 2, hy - 2), fill=K)
        R(d, x - 8, hy + 3, x - 5, hy + 4, SKIN2)                                            # one arm flung out
        R(d, x + 5, hy - 6, x + 6, hy + 2, SKIN2); d.line([x + 7, hy - 12, x + 7, hy - 3], fill=WOOD_DD)
        d.polygon([(x + 5, hy - 12), (x + 7, hy - 19 - f), (x + 10, hy - 12)], fill=(255, 140, 40)); d.point((x + 7, hy - 14), fill=(255, 236, 120))
    else:
        R(d, x - 5, hy + 2, x - 4, hy + 8, SKIN2); R(d, x + 5, hy + 2, x + 6, hy + 5, SKIN2)
        d.line([x + 7, hy - 2, x + 7, hy + 7], fill=WOOD_DD)
        d.polygon([(x + 5, hy - 2), (x + 7, hy - 7 - f), (x + 9, hy - 2)], fill=(255, 140, 40)); d.point((x + 7, hy - 4), fill=(255, 236, 120))


# ---------------- props ----------------
def horse(d, x, y, open_=0.0, rope=0.0, roll=0.0):
    """The wooden horse, 84 px long and 91 px tall, on a wheeled platform, facing right.
    open_ 0..1 drops the belly hatch, rope 0..1 lets a rope down from it to the ground, roll turns the wheels (radians)."""
    R(d, x - 34, y - 10, x + 30, y - 6, WOOD_D)                                              # the platform and its wheels
    for wx in (-26, -8, 10, 24):
        d.ellipse([x + wx - 5, y - 10, x + wx + 5, y], fill=K); d.ellipse([x + wx - 4, y - 9, x + wx + 4, y - 1], fill=WOOD_DD)
        cx, cy = x + wx, y - 5; ca, sa = math.cos(roll + wx), math.sin(roll + wx)
        d.line([cx - 3 * ca, cy - 3 * sa, cx + 3 * ca, cy + 3 * sa], fill=WOOD_L); d.line([cx + 3 * sa, cy - 3 * ca, cx - 3 * sa, cy + 3 * ca], fill=WOOD)
    for lx in (-24, -14, 10, 20):                                                            # legs
        R(d, x + lx - 2, y - 32, x + lx + 2, y - 11, WOOD); d.line([x + lx + 2, y - 32, x + lx + 2, y - 11], fill=WOOD_D)
    R(d, x - 30, y - 50, x + 26, y - 30, WOOD)                                               # the planked body
    for py in range(y - 46, y - 30, 4): d.line([x - 30, py, x + 26, py], fill=WOOD_D)
    for px in range(x - 26, x + 26, 9): d.point((px, y - 48), fill=WOOD_L); d.point((px + 4, y - 40), fill=WOOD_DD)
    d.line([x - 30, y - 50, x + 26, y - 50], fill=WOOD_L)
    d.polygon([(x + 14, y - 50), (x + 26, y - 50), (x + 36, y - 74), (x + 26, y - 78)], fill=K)             # neck and head
    d.polygon([(x + 16, y - 50), (x + 25, y - 50), (x + 34, y - 73), (x + 27, y - 76)], fill=WOOD)
    R(d, x + 26, y - 84, x + 46, y - 72, WOOD); d.rectangle([x + 40, y - 76, x + 46, y - 72], fill=WOOD_D)
    d.rectangle([x + 33, y - 81, x + 35, y - 79], fill=K); d.point((x + 34, y - 81), fill=(240, 230, 200))  # the eye
    d.polygon([(x + 27, y - 84), (x + 30, y - 91), (x + 32, y - 84)], fill=WOOD_D)                          # the ear
    for i in range(6): d.rectangle([x + 20 - i, y - 78 + i * 5, x + 24 - i, y - 75 + i * 5], fill=(110, 60, 40))   # the mane
    d.line([x - 30, y - 46, x - 38, y - 34], fill=(110, 60, 40), width=3)                                   # the tail
    hx0, hx1 = x - 10, x + 6                                                                                # the belly hatch
    if open_ <= 0: d.rectangle([hx0, y - 33, hx1, y - 31], outline=WOOD_DD)
    else:
        d.rectangle([hx0, y - 33, hx1, y - 30], fill=(10, 8, 12))
        d.line([hx0, y - 30, hx0 - 1, y - 30 + int(12 * open_)], fill=K, width=3); d.line([hx0, y - 30, hx0 - 1, y - 31 + int(12 * open_)], fill=WOOD_D)
    if rope > 0:
        end = y - 30 + int(30 * rope)
        d.line([x - 2, y - 30, x - 2, end], fill=ROPE)
        for ky in range(y - 26, end, 6): d.point((x - 3, ky), fill=WOOD_D)


def mini_horse(d, x, y, col=WOOD, dark=WOOD_DD):
    """The horse as a small drawing, 24 px long: for a thought bubble or a plan."""
    d.rectangle([x - 11, y - 3, x + 9, y - 2], fill=dark)
    for wx in (-8, 6): d.ellipse([x + wx - 2, y - 4, x + wx + 2, y], fill=dark)
    for lx in (-7, -3, 3, 7): d.rectangle([x + lx, y - 10, x + lx + 1, y - 4], fill=col)
    d.rectangle([x - 9, y - 16, x + 9, y - 10], fill=col); d.line([x - 9, y - 13, x + 9, y - 13], fill=dark)
    d.polygon([(x + 5, y - 16), (x + 9, y - 16), (x + 12, y - 23), (x + 8, y - 24)], fill=col)
    d.rectangle([x + 8, y - 27, x + 15, y - 23], fill=col); d.point((x + 11, y - 26), fill=dark)
    d.line([x - 9, y - 15, x - 12, y - 10], fill=dark)


def ship(d, x, y, frame=0, lamp=False):
    """A Greek ship, about 96 px long, its waterline at y, the prow to the right. frame rocks it and moves the oars."""
    y += int(math.sin(frame * .3) * 1)
    d.polygon([(x - 46, y - 10), (x + 40, y - 10), (x + 48, y - 18), (x + 44, y - 2), (x - 40, y), (x - 52, y - 16)], fill=K)
    d.polygon([(x - 44, y - 9), (x + 40, y - 9), (x + 46, y - 16), (x + 42, y - 3), (x - 39, y - 1), (x - 49, y - 15)], fill=(70, 46, 34))
    d.line([x - 44, y - 7, x + 42, y - 7], fill=GOLD)
    d.rectangle([x - 40, y - 5, x + 38, y - 4], fill=(30, 50, 80))
    d.ellipse([x + 34, y - 9, x + 38, y - 5], fill=(240, 240, 240)); d.point((x + 36, y - 7), fill=(20, 40, 120))    # the painted eye
    sw = (-5, -3, -1, -3)[frame // 2 % 4]
    for ox in range(-36, 36, 6): d.line([x + ox, y - 3, x + ox + sw, y + 5], fill=(150, 110, 70))                   # oars
    d.line([x - 2, y - 10, x - 2, y - 52], fill=(100, 70, 44), width=2)
    d.line([x - 22, y - 48, x + 18, y - 48], fill=(100, 70, 44), width=1)
    R(d, x - 20, y - 47, x + 16, y - 20, (236, 228, 206))
    for sx in range(-20, 16, 6): d.rectangle([x + sx, y - 47, x + sx + 2, y - 20], fill=(180, 50, 46))
    if lamp: d.rectangle([x + 46, y - 22, x + 48, y - 19], fill=(255, 200, 90)); d.point((x + 47, y - 23), fill=(255, 240, 180))


def troy_wall(d, x, y, w=300, open_=0.0, bar=None, inside=(40, 26, 20)):
    """The wall of Troy seen front-on, its great gate at x: the wall is 118 px tall, the two gate towers 150, the gate 62 wide
    and 108 tall. open_ 0..1 slides the doors apart; bar (0 in place .. 1 lifted away) draws the bar that locks it from inside."""
    x0, x1 = x - w // 2, x + w // 2
    R(d, x0, y - 118, x1, y, STONE)
    for row, yy in enumerate(range(y - 116, y, 7)):
        d.line([x0, yy, x1, yy], fill=STONE_D)
        for xx in range(x0 + (0 if row % 2 else 9), x1, 18): d.line([xx, yy, xx, yy + 6], fill=STONE_D); d.point((xx + 2, yy + 2), fill=STONE_L)
    for bx in range(x0, x1 - 6, 14): R(d, bx, y - 126, bx + 7, y - 119, STONE)               # battlements
    for tx in (x - 52, x + 52):                                                              # the gate towers
        R(d, tx - 17, y - 150, tx + 17, y, STONE); d.rectangle([tx + 12, y - 150, tx + 17, y], fill=STONE_D)
        for row, yy in enumerate(range(y - 146, y, 7)):
            d.line([tx - 17, yy, tx + 11, yy], fill=STONE_D)
            for xx in range(tx - 17 + (4 if row % 2 else 12), tx + 11, 16): d.line([xx, yy, xx, yy + 6], fill=STONE_D)
        for bx in range(tx - 17, tx + 14, 10): R(d, bx, y - 157, bx + 5, y - 151, STONE)
        R(d, tx - 2, y - 136, tx + 2, y - 124, (40, 30, 40)); d.line([tx - 17, y - 150, tx + 17, y - 150], fill=STONE_L)
    gw = 31
    d.ellipse([x - gw - 4, y - 112, x + gw + 4, y - 68], fill=K); d.rectangle([x - gw - 4, y - 90, x + gw + 4, y], fill=K)
    d.ellipse([x - gw - 3, y - 111, x + gw + 3, y - 69], fill=STONE_D); d.rectangle([x - gw - 3, y - 90, x + gw + 3, y], fill=STONE_D)
    d.ellipse([x - gw - 1, y - 109, x + gw + 1, y - 71], fill=K); d.rectangle([x - gw - 1, y - 90, x + gw + 1, y], fill=K)
    d.ellipse([x - gw, y - 108, x + gw, y - 72], fill=inside); d.rectangle([x - gw, y - 90, x + gw, y], fill=inside)
    door = int(gw * (1 - open_))
    if door > 0:
        d.pieslice([x - gw, y - 108, x + gw, y - 72], 180, 360, fill=WOOD_DD)                # the fixed fan of planks over the doors
        for k in range(-3, 4): d.line([x, y - 90, x + k * 9, y - 108], fill=WOOD_D)
        for a, b in ((x - gw, x - gw + door), (x + gw - door, x + gw)):
            d.rectangle([a, y - 90, b, y], fill=WOOD_D)
            for px in range(a + 3, b, 5): d.line([px, y - 90, px, y], fill=WOOD_DD)
            for by in (y - 74, y - 20): d.line([a, by, b, by], fill=(84, 84, 96), width=2)
        d.line([x - gw, y - 90, x + gw, y - 90], fill=K)
        if open_ <= 0: d.line([x, y - 90, x, y], fill=K)
    if bar is not None and bar < 1:
        up = int(bar * 14); tilt = int(bar * 9)
        d.line([x - gw + 2, y - 46 - up, x + gw - 2, y - 46 - up - tilt], fill=K, width=7)
        d.line([x - gw + 3, y - 46 - up, x + gw - 3, y - 46 - up - tilt], fill=WOOD_L, width=5)
        d.line([x - gw + 3, y - 44 - up, x + gw - 3, y - 44 - up - tilt], fill=WOOD, width=1)
        for bx in (x - gw + 1, x + gw - 4): d.rectangle([bx, y - 51, bx + 3, y - 41], outline=(84, 84, 96))


def far_city(d, x, y):
    """Troy from far away on its hill, 120 px wide and 72 tall (show it at s=2)."""
    d.polygon([(x - 60, y), (x - 50, y - 12), (x - 30, y - 22), (x + 30, y - 22), (x + 50, y - 12), (x + 60, y)], fill=K)
    d.polygon([(x - 58, y), (x - 49, y - 11), (x - 30, y - 21), (x + 30, y - 21), (x + 49, y - 11), (x + 58, y)], fill=(126, 150, 84))
    for hx, hy, hw, hh in ((-34, -30, 14, 12), (-16, -34, 12, 16), (4, -32, 16, 14), (24, -30, 12, 12), (-26, -44, 14, 12), (-8, -48, 12, 14), (10, -46, 14, 12)):
        R(d, x + hx, y + hy - hh, x + hx + hw, y + hy, (226, 204, 160)); d.rectangle([x + hx, y + hy - hh, x + hx + hw, y + hy - hh + 2], fill=(190, 90, 60))
        d.point((x + hx + 3, y + hy - hh + 6), fill=(60, 44, 50)); d.point((x + hx + hw - 3, y + hy - hh + 6), fill=(60, 44, 50))
    R(d, x - 10, y - 68, x + 10, y - 60, (240, 232, 214))                                    # the palace on top
    d.polygon([(x - 12, y - 68), (x, y - 74), (x + 12, y - 68)], fill=(190, 90, 60))
    for cx in range(x - 8, x + 10, 4): d.line([cx, y - 67, cx, y - 60], fill=(190, 180, 160))
    R(d, x - 46, y - 30, x + 46, y - 16, STONE)                                              # the wall round it
    d.line([x - 46, y - 22, x + 46, y - 22], fill=STONE_D)
    for bx in range(x - 46, x + 44, 6): d.rectangle([bx, y - 33, bx + 2, y - 31], fill=STONE); d.point((bx + 3, y - 26), fill=STONE_D)
    for tx in (-46, -18, 18, 46): R(d, x + tx - 4, y - 38, x + tx + 4, y - 16, STONE); d.line([x + tx + 3, y - 38, x + tx + 3, y - 16], fill=STONE_D)
    R(d, x - 4, y - 26, x + 4, y - 16, WOOD_DD)                                              # the gate


def tent(d, x, y, flap=0, burnt=False):
    c = (236, 226, 196) if not burnt else (70, 62, 62)
    if burnt:                                                                                # only the charred poles are left
        d.line([x - 14, y, x, y - 18], fill=K); d.line([x + 12, y, x, y - 18], fill=K); d.line([x - 6, y, x - 2, y - 9], fill=c)
        d.polygon([(x - 15, y), (x - 8, y - 6), (x + 2, y - 3), (x + 13, y)], fill=c); return
    d.polygon([(x - 17, y), (x, y - 22), (x + 17, y)], fill=K); d.polygon([(x - 15, y - 1), (x, y - 20), (x + 15, y - 1)], fill=c)
    d.polygon([(x, y - 20), (x + 15, y - 1), (x + 4, y - 1)], fill=(196, 180, 150))
    d.polygon([(x - 3, y - 1), (x, y - 10), (x + 3 + flap, y - 1)], fill=(50, 40, 40))
    d.line([x, y - 20, x, y - 27], fill=(100, 70, 44)); d.polygon([(x, y - 27), (x + 6 + flap, y - 25), (x, y - 23)], fill=BLUE)


def campfire(d, x, y, frame=0):
    f = frame % 3
    d.line([x - 6, y - 1, x + 6, y - 3], fill=K, width=3); d.line([x - 6, y - 3, x + 6, y - 1], fill=K, width=3)
    d.line([x - 5, y - 1, x + 5, y - 3], fill=WOOD_D); d.line([x - 5, y - 3, x + 5, y - 1], fill=WOOD_DD)
    d.polygon([(x - 4, y - 3), (x - 2 + f, y - 12 - f), (x + 1, y - 7), (x + 3 - f, y - 10), (x + 4, y - 3)], fill=(255, 140, 40))
    d.polygon([(x - 2, y - 3), (x - 1 + f, y - 8), (x + 2, y - 3)], fill=(255, 236, 120))


def gift(d, x, y, open_=0.0):
    """A wrapped present. open_ 0..1 lifts the lid, and a small wooden horse looks out."""
    up = int(open_ * 13)
    if up > 2:
        R(d, x - 2, y - 13 - up, x + 2, y - 12, WOOD); R(d, x - 2, y - 17 - up, x + 7, y - 13 - up, WOOD)
        d.point((x + 3, y - 16 - up), fill=K); d.rectangle([x - 4, y - 16 - up, x - 3, y - 12 - up + 4], fill=(110, 60, 40))
    R(d, x - 8, y - 12, x + 7, y - 1, (200, 44, 64)); d.rectangle([x - 1, y - 12, x, y - 1], fill=GOLD); d.line([x - 8, y - 1, x + 7, y - 1], fill=(150, 30, 46))
    ly = y - 16 - up; lx = x - int(open_ * 9)
    R(d, lx - 9, ly, lx + 8, ly + 3, (226, 70, 90)); d.rectangle([lx - 1, ly, lx, ly + 3], fill=GOLD)
    R(d, lx - 4, ly - 4, lx - 1, ly - 2, GOLD); R(d, lx + 1, ly - 4, lx + 4, ly - 2, GOLD)   # the bow


def logs(d, x, y):
    for i, (lx, ly) in enumerate(((-9, 0), (0, 0), (9, 0), (-4, -7), (5, -7), (0, -14))):
        d.ellipse([x + lx - 5, y + ly - 8, x + lx + 4, y + ly], fill=K); d.ellipse([x + lx - 4, y + ly - 7, x + lx + 3, y + ly - 1], fill=WOOD)
        d.ellipse([x + lx - 2, y + ly - 5, x + lx + 1, y + ly - 3], fill=WOOD_L)


# ---------------- the character sheet ----------------
def _poses(name, fn, poses):
    """One character as a labelled strip of poses (frames 0 and 1 alternate), in the form cast_sheet takes for a prop."""
    label = name + ":  " + "  ".join(poses); w = max(len(poses) * 26 + 8, len(label) * 5 + 4)
    def draw(d, x, y):
        for i, p in enumerate(poses):
            px = x - w // 2 + 16 + i * 26; d.ellipse([px - 7, y - 1, px + 7, y + 2], fill=(18, 16, 24)); fn(d, px, y, p, i % 2)
    return (label, draw, w, 44)


def sheet():
    """The character sheet. The engine's cast_sheet() lays out labelled items one under another; its character rows put the
    label where a spear tip goes and let long pose lists run into the next column, so every character here is passed as a
    labelled strip instead, and three columns made that way are set side by side."""
    cols = [[_poses("greek soldier", greek_soldier, ["idle", "walk", "walk", "crouch", "sit", "climb", "climb"]),
             _poses("odysseus", odysseus, ["idle", "walk", "walk", "think", "idea", "shh", "crouch"]),
             _poses("builder", builder, ["idle", "walk", "walk", "hammer", "hammer", "carry"]),
             _poses("trojan guard", trojan_guard, ["idle", "walk", "walk", "celebrate", "celebrate", "doze"]),
             _poses("trojan man", citizen, ["idle", "walk", "walk", "celebrate", "celebrate"]),
             _poses("trojan woman", citizen_woman, ["idle", "walk", "walk", "celebrate", "celebrate"]),
             _poses("king priam", priam, ["idle", "walk", "walk", "decree"]),
             _poses("the priest", priest, ["idle", "walk", "walk", "shout", "shout"])],
            [("the wooden horse", lambda d, x, y: horse(d, x - 4, y), 100, 94),
             ("hatch open, rope down", lambda d, x, y: horse(d, x - 4, y, open_=1, rope=1), 100, 94),
             ("greek ship", lambda d, x, y: ship(d, x, y - 8), 110, 62),
             ("troy from afar", far_city, 124, 76),
             ("tent, burnt tent, fire, logs", lambda d, x, y: (tent(d, x - 44, y), tent(d, x - 8, y, burnt=True), campfire(d, x + 22, y), logs(d, x + 46, y)), 140, 30),
             ("gift, opened, and the idea", lambda d, x, y: (gift(d, x - 40, y), gift(d, x - 10, y, 1), mini_horse(d, x + 34, y)), 140, 32)],
            [("the wall of troy and its gate", lambda d, x, y: troy_wall(d, x, y, w=180), 184, 160),
             ("from inside, barred", lambda d, x, y: troy_wall(d, x, y, w=180, bar=0), 184, 160),
             ("the gate open", lambda d, x, y: troy_wall(d, x, y, w=180, open_=1), 184, 160)]]
    parts = [cast_sheet("", [], props, scale=1) for props in cols]
    parts = [p.crop((124, 6, p.width, p.height)) for p in parts]                     # drop the empty column kept for character rows
    img = Image.new("RGB", (sum(p.width for p in parts) + 8, max(p.height for p in parts) + 14), (30, 26, 38)); x = 8
    for p in parts: img.paste(p, (x, 14)); x += p.width
    from engine import F8
    ImageDraw.Draw(img).text((12, 5), "THE WOODEN HORSE  ·  GREEKS IN BRONZE, BLUE AND RED  ·  TROJANS IN PURPLE, TEAL, GREEN AND GOLD", font=F8, fill=(255, 214, 90))
    return img.resize((img.width * 3, img.height * 3), Image.NEAREST)
