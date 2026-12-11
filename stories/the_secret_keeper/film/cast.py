"""The people drawn in this film, as original stylised designs in the dress of their time, not likenesses: Julius Caesar, Al-Kindi,
Charles Babbage, Marian Rejewski, Alan Turing and Claude Shannon, all historical. Living people (Diffie, Hellman, Rivest, Shamir,
Adleman, Cocks, Zimmermann, Daemen, Rijmen, Shor) appear only as names in type. Nobody is given words to say. The Keeper, a padlock
with a face, is the film's own character for encryption itself: leather as a child, brass when young, steel today."""
from da2 import person, cast_sheet, bust, Pen, OUT, shade
import math
from kit import keeper, plate, SM

CAESAR = person("Julius Caesar", age="adult", skin="#e4b890", hair="#4a3626", style="short", top="#ece4d2", bottom="#ece4d2", shirt="#ece4d2", accent="#8a1f2a",
                outfit="dress", jaw="narrow")
ALKINDI = person("Al-Kindi, 9th century", age="adult", skin="#c9996a", hair="#1c1512", style="short", top="#2f5a56", bottom="#3a3a44", shirt="#e6dcc0", accent="#ece4d2",
                 outfit="coat", beard="full", hat="headscarf", jaw="narrow")
BABBAGE = person("Charles Babbage, 1850s", age="old", skin="#eec6a2", hair="#b9b2a6", style="balding", top="#2b2a33", bottom="#3a342e", shirt="#ece4d2", accent="#3a2a2a",
                 outfit="coat", beard="chops", jaw="broad")
REJEWSKI = person("Marian Rejewski, 1932", age="adult", skin="#f1c9a0", hair="#4a3424", style="side", top="#4c4a44", bottom="#2b2a33", shirt="#e9e2d0", accent="#5a2a2a",
                  outfit="suit", glasses=True, jaw="round")
TURING = person("Alan Turing, 1940", age="adult", skin="#eec39c", hair="#2a1d14", style="parted", top="#6a5a44", bottom="#3a342e", shirt="#e9e2d0", accent="#2f4a6a",
                outfit="vest", jaw="square")
SHANNON = person("Claude Shannon, 1949", age="adult", skin="#f1c9a0", hair="#3a2a1c", style="swept", top="#3b4658", bottom="#2b2a33", shirt="#e9e2d0", accent="#7a2c2c",
                 outfit="suit", jaw="narrow")


def caesar_bust(img, cx, by, h=820, T=0.0, **kw):
    """Caesar with his laurel wreath (the head is held still so that the leaves stay on it)."""
    bust(img, CAESAR, cx, by, h, T, tilt=0, bob=False, **kw); u = h / 100.0; cy = by - 77 * u
    with Pen((cx - 30 * u, by - 110 * u, cx + 30 * u, by - 60 * u)).on(img) as p:
        for d in (-1, 1):
            for i in range(6):
                a = math.radians(196 + i * 13); x = cx + d * math.cos(a) * 20.5 * u; y = cy + math.sin(a) * 24 * u
                dx, dy = -d * math.sin(a) * 5.4 * u, math.cos(a) * 5.4 * u; nx, ny = -dy * .42, dx * .42
                p.poly([(x - dx, y - dy), (x + nx, y + ny), (x + dx, y + dy), (x - nx, y - ny)], "#7f9a3a" if i % 2 else "#93ad45", max(2, u * .45))


def _keeper(age, label):
    def draw(img, cx, cy):
        keeper(img, cx, cy + 20, 1.0, 0.5, age); plate(img, cx, cy + 135, [SM(label, size=20, tr=2)], 1, pad=8)
    return draw


def _caesar(img, cx, cy): caesar_bust(img, cx, cy + 150, 300, 0.5)


def sheet():
    return cast_sheet("The Secret Keeper", [CAESAR, ALKINDI, BABBAGE, REJEWSKI, TURING, SHANNON],
                      extras=[("Caesar's laurel wreath", _caesar), ("The Keeper, a child", _keeper("child", "ANCIENT WORLD")), ("The Keeper, young", _keeper("young", "THE MACHINE AGE")), ("The Keeper, today", _keeper("adult", "TODAY"))])
