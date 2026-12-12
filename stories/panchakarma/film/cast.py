"""The people of this film, each defined once so they stay the same in every shot. Everyone is invented: no real person is drawn,
and the authors of the old texts (of whom no portrait exists) are never shown. sheet() is the character sheet, with the props."""
from da2 import *
from kit import *

ANITA = person("Anita, who is curious", skin="#c99468", hair="#1e1612", style="long", outfit="dress", top="#3d7a8a", accent="#f0b93a", jaw="round")
VAIDYA = person("The vaidya (Ayurvedic physician)", age="old", skin="#b07a4e", hair="#d8d4cc", style="bun", outfit="dress", top="#efe6d2", accent="#b8683a", glasses=True, jaw="narrow")
THERAPIST = person("A therapist", skin="#a8704a", hair="#1c1512", style="short", outfit="shirt", top="#6fa85a", bottom="#efe6d2", jaw="square")
DOCTOR = person("Anita's own doctor", skin="#e0b088", hair="#5a3a22", style="parted", outfit="coat", top="#f3efe6", bottom="#3a4a66", shirt="#9fc6d8", accent="#58c4b6", moustache="neat", jaw="square")


def sheet():
    def P(fn):
        def f(img, cx, cy):
            with Pen((cx - 200, cy - 200, cx + 200, cy + 200)).on(img) as p: fn(p, cx, cy)
        return f
    return cast_sheet("Panchakarma: the cast and the props", [ANITA, VAIDYA, THERAPIST, DOCTOR], extras=[
        ("POT, SPOUTED POT", P(lambda p, x, y: (lota(p, x - 90, y + 110, .8), kindi(p, x + 70, y + 110, .8, COPPER)))),
        ("BOWLS, CUP", P(lambda p, x, y: (bowl(p, x - 90, y + 100, .8), bowl(p, x + 70, y + 100, .6, COPPER, DECOC), cup(p, x + 160, y + 100, .7)))),
        ("HERBS, MORTAR", P(lambda p, x, y: (sprig(p, x - 120, y + 110, .9, -12), sprig(p, x - 50, y + 110, .8, 14), mortar(p, x + 90, y + 110, .9)))),
        ("MANUSCRIPT", lambda img, cx, cy: put(img, manuscript("CHARAKA SAMHITA", 360), cx, cy + 30)),
        ("STEAM BOX", P(lambda p, x, y: steam_box(p, x, y + 190, .8))),
        ("TABLE, RESTING", P(lambda p, x, y: (table(p, x, y + 60, 360, .6), resting(p, x, y + 60, 300, .6)))),
        ("SHIRODHARA POT", P(lambda p, x, y: dhara(p, x - 40, y - 20, .42, 1.0))),
        ("INSTRUMENTS", P(lambda p, x, y: (tray(p, x, y + 80, 380, .8), horn(p, x - 90, y + 80, .7), gourd(p, x + 20, y + 90, .7), lancet(p, x + 110, y + 100, .6, -20)))),
        ("HAND, DROP", P(lambda p, x, y: (hand(p, x, y + 60, 1.0, 20), drop(p, x - 6, y + 110, 1.4)))),
        ("HALL, JAR", lambda img, cx, cy: (P(lambda p, x, y: hall(p, x - 50, y + 150, 250, 200))(img, cx, cy), put(img, jar_sp("PILLS", "#7a5a8a", 110, 160), cx + 140, cy + 70))),
    ])
