"""The film: one scene function per one to three lines of narration. Times come from the narration, never typed in by hand."""
import math
from PIL import ImageDraw
from engine import *                       # W, H, put, put_prop, tag, caption, bubble, backdrop, ground, SKIES, ease, lerp, mixc, run_video
from sfkit import line, word, after, DUR   # line(i): when line i starts; word("someone"): when that word is spoken; after(T, t0): pop-in progress
from cast import *


def s_open(img, t, T):                     # t = seconds into this scene, T = seconds into the film
    backdrop(img, "day", t * 6, T); d = ImageDraw.Draw(img); ground(d, "day", t * 6)
    put(img, hero, "walk", int(T * 6) % 2, 60 + t * 22, 180)
    tag(d, 250, 150, "WANTS SOMETHING", "plain", after(T, word("wants")))


def s_blank(img, t, T):
    backdrop(img, "night", 0, T); d = ImageDraw.Draw(img); ground(d, "night", 0)
    put(img, hero, "idle", 0, 150, 180); put_prop(img, lambda p: sign(p, 14, 26), 28, 26, 230, 180)
    caption(d, "NOT WRITTEN YET", after(T, word("written")), y=20)


def s_ask(img, t, T):
    backdrop(img, "dawn", 0, T); d = ImageDraw.Draw(img); ground(d, "dawn", 0)
    put(img, hero, "cheer", 0, 190, 180 - abs(math.sin(T * 5)) * 3, s=2)
    bubble(d, 190, 100, "What is it about?", after(T, line(2) + 0.3))


SCENES = [(0.0, s_open), (line(1), s_blank), (line(2), s_ask)]

if __name__ == "__main__":
    run_video(SCENES, cast=sheet)
