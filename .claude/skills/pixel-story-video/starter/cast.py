"""This story's characters and props. Every character: fn(d, x, y, pose="idle", frame=0), feet at (x, y), about 28 px tall,
a 1-px dark outline K. Start from the closest library in the skill's casts/ folder (copy what you need in here and change it)."""
from PIL import Image, ImageDraw
from engine import cast_sheet

K = (26, 22, 30)
SKIN, HAIR = (232, 184, 140), (70, 44, 32)


def R(d, x0, y0, x1, y1, c):                    # a filled box with the outline
    d.rectangle([x0 - 1, y0 - 1, x1 + 1, y1 + 1], fill=K); d.rectangle([x0, y0, x1, y1], fill=c)


def hero(d, x, y, pose="idle", frame=0):
    a = (1 if frame % 2 else -1) if pose == "walk" else 0
    R(d, x - 3 + a, y - 7, x - 2 + a, y - 1, (60, 80, 130)); R(d, x + 1 - a, y - 7, x + 2 - a, y - 1, (60, 80, 130))          # legs
    R(d, x - 4, y - 16, x + 3, y - 8, (230, 120, 60))                                                                        # body
    up = pose == "cheer"
    R(d, x - 6, y - (22 if up else 15), x - 6, y - (17 if up else 10), SKIN); R(d, x + 5, y - (22 if up else 15), x + 5, y - (17 if up else 10), SKIN)
    R(d, x - 4, y - 25, x + 3, y - 18, SKIN); d.rectangle([x - 4, y - 26, x + 3, y - 23], fill=HAIR)                          # head, hair
    d.point((x - 2, y - 21), fill=K); d.point((x + 1, y - 21), fill=K)


def sign(d, x, y):                               # a prop: (x, y) is its bottom centre
    R(d, x - 1, y - 14, x, y, (120, 84, 50)); R(d, x - 12, y - 24, x + 11, y - 13, (236, 226, 196))


def sheet():
    return cast_sheet("Cast", [("hero", hero, ["idle", "walk", "walk", "cheer"])], [("sign", sign, 28, 26)])
