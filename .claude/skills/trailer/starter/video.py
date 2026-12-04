"""A five-card trailer that needs no footage: change the words in script.json, then swap the coloured panels for real clips.
Every time is a cue from cues.py (the narration, moved onto the beat). Each card returns a 1920x1080 picture and depends only on its times."""
from trailer import *
from cues import *

PANELS = [(255, 107, 74), (40, 200, 190), (255, 200, 60), (120, 110, 255)]


def c_hook(t, T, D):                         # the hook: on screen from the first frame, landed inside a second
    img = backdrop(INK, (60, 26, 40)).copy()
    slam(img, "THIS IS A", W / 2, 420, after(t, .05, 5), size=150, fill=PAPER)
    slam(img, "TRAILER.", W / 2, 620, after(t, word("trailer") - .1, 5), size=260, fill=CORAL)
    return img


def c_idea(t, T, D):                         # one idea, one card
    img = backdrop((20, 30, 60), INK).copy()
    wipe_in(img, "ONE IDEA", W / 2, 440, after(t, 0, 4), size=220, fill=WHITE)
    slab(img, "ON EVERY CARD", W / 2, 660, after(t, word("every", 0, 1) - IDEA, 3), size=110, anchor="m")
    return img


def c_beat(t, T, D):                         # type and a counter that move with the music
    img = shade(backdrop((90, 30, 20), INK), .25 * (1 - B.pulse(T)))
    pop(img, "CUT ON THE BEAT", W / 2, 300, after(t, 0, 4), size=150)
    k = sum(1 for c in COUNT[:-1] if T >= c)                               # 1, 2, 3, 4 in the pause after the line
    if k: counter(img, k, W / 2, 680, 420, p=(T - COUNT[k - 1]) * 6, fill=GOLD)
    return img


def c_footage(t, T, D):                      # where real footage goes: split(img, [cover(clip("a", t)), ...], ps)
    img = backdrop(INK, INK).copy()
    split(img, [Image.new("RGB", (640, 1080), c) for c in PANELS], [after(t, i * B.beat / 2, 4) for i in range(4)])
    band(img, 380, 700, .7)
    slam(img, "YOUR FOOTAGE HERE", W / 2, 540, after(t, B.beat, 5), size=150)
    return img


def c_end(t, T, D):                          # the end card: the name, one line, what to do next
    img = backdrop(INK, (60, 26, 40)).copy()
    pop(img, "YOUR TITLE", W / 2, 440, after(t, .05, 4), size=230, fill=CORAL)
    slide(img, "Then say what to do next.", W / 2, 640, after(t, B.beat * 2, 3), size=64, dy=40, dx=0, weight="bold", fill=PAPER)
    return img


run_trailer([card(HOOK, c_hook), card(IDEA, c_idea, "whip"), card(BEAT, c_beat, "flash"), card(FOOTAGE, c_footage, "zoom"), card(END, c_end, "wipe", .3)])
