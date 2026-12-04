"""The film: one draw function per shot, one shot per 3 to 6 second phrase. Every start time comes from the narration (line, word),
never a typed-in second. Read the docstring of da2.py (the skill's scripts folder) for everything that can be drawn."""
from da2 import *                              # shot, run_shots, room, street, stage, chibi, bust, figure, chapter_card, ... and line, word, after
from sfkit import DUR, line, line_end, word, after
from cast import *


def s_cold_open(img, t, T, D):                 # img: the frame; t: seconds into the shot; T: seconds into the film; D: the shot's length
    img.paste(stage())                         # a set is drawn once and cached: paste it, then draw what moves
    figure(img, 960, 860, 430, "stand", hat="bowler", T=T, rim="#ffe2a8")


def s_question(img, t, T, D):
    img.paste(stage(blur=8, dim=.7))
    bust(img, HERO, 760, 1090, T=T, expr="worried", face=1)
    slam(img, "?", T - word("question"), size=420, y=470, color="#f2b04a", x=1400)


def s_home(img, t, T, D):
    img.paste(room(pattern="diamond", window=("night", 960), curtains="#8a2c2c", props=[("stove", 430), ("armchair", 1380), ("lamp", 1560), ("picture", 1300)]))
    chibi(img, MOTHER, 1130, 900, h=380, T=T, face=-1, arms="hold", expr="smile")
    x = lerp(620, 900, ease(t / D * 1.4))      # a walk: slide the figure and run the walk cycle while it moves
    chibi(img, CHILD, x, 930, h=300, T=T, face=1, walk=x < 899, expr="smile")


def s_card(img, t, T, D):
    chapter_card(img, t, D, "II", "The World Gets Darker", "flame")


def s_grown(img, t, T, D):                     # the switch from chibi to bust is the signal that the child has grown up
    img.paste(street(skyline=True, blur=6, dim=.8)); rain(img, T, k=.35)
    bust(img, HERO, 1100, 1090, T=T, face=-1, light=1)


@static
def desk():                                    # everything on the table lies still, so it is drawn once
    im = tabletop().copy()
    place(im, newspaper("THE DAILY RECORD", "A LIFE NOT YET WRITTEN", "Who was it? Readers are asked to say", "NO DATE"), 640, 590, 9)
    place(im, envelope("To whom it may concern"), 1400, 330, -8); place(im, photo_of(HERO, "?", stamp="UNKNOWN"), 1430, 760, 7)
    return im


def s_insert(img, t, T, D):
    img.paste(desk()); place(img, coin(), 1130 + 4 * math.sin(T * 2), 930)


SHOTS = [
    shot(0, s_cold_open, cam="in", grade="tension"),
    shot(word("one", 1), s_question, cam="in", grade="tension"),
    shot(line(1), s_home, cam="right", grade="warm", trans="dissolve", tag="A SMALL ROOM · LONG AGO"),
    shot(line_end(1) + 0.3, s_card, cam="still", grade="card", trans="black"),
    shot(line(2), s_grown, cam="in", grade="night", trans="black", tag="THE CITY · YEARS LATER"),
    shot(line(3), s_insert, cam="left", grade="warm"),
]

if __name__ == "__main__":
    run_shots(SHOTS, cast=sheet)
