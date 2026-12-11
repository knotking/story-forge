"""Who is drawn in this film. The Shifter, a mask, is the film's own character for the AI cyber threat itself: a paper face as a
child (junk mail), a smooth pale mask once it has learned to talk, dark steel with lit eyes today. The two people are invented and
stand for roles (a finance worker who is deceived, a defender); they are nobody's likeness, and no real person is drawn anywhere:
real organisations appear only as names in type, never as logos. Nobody speaks but the narrator."""
from da2 import person, cast_sheet, Pen
from kit import shifter, plate, SM, chip, agent, shield, bug, head_tile, REDC

CLERK = person("The finance worker (invented)", age="adult", skin="#e2b48c", hair="#2a1d14", style="side", top="#3b4658", bottom="#2b2a33", shirt="#e9e2d0", accent="#7a2c2c",
               outfit="shirt", jaw="round")
DEFENDER = person("The defender (invented)", age="adult", skin="#b9825a", hair="#1c1512", style="bun", top="#2f5a56", bottom="#2b2a33", shirt="#e6dcc0", accent="#f2b04a",
                  outfit="vest", glasses=True, jaw="narrow")


def _shifter(age, label):
    def draw(img, cx, cy):
        shifter(img, cx, cy - 10, 1.0, 0.5, age); plate(img, cx, cy + 135, [SM(label, size=20, tr=2)], 1, pad=8)
    return draw


def _icons(img, cx, cy):
    with Pen((cx - 200, cy - 150, cx + 200, cy + 150)).on(img) as p:
        chip(p, cx - 120, cy - 60, .6); agent(p, cx + 90, cy - 20, .6, T=.3); shield(p, cx - 120, cy + 80, .6); bug(p, cx, cy + 90, .7)
        head_tile(p, (cx + 50, cy + 40, cx + 190, cy + 140), ring=REDC)


def sheet():
    return cast_sheet("The Shape-Shifter", [CLERK, DEFENDER],
                      extras=[("The Shifter, a child", _shifter("child", "JUNK MAIL")), ("The Shifter, young", _shifter("young", "IT LEARNS TO TALK")), ("The Shifter, today", _shifter("adult", "TODAY")),
                              ("The icons", _icons)])
