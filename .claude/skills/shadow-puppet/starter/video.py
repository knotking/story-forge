"""The film: one scene function per one to three lines of narration. Times come from the narration, never typed in by hand.

A scene paints one frame back to front on the Stage `st`: the lit screen, lights, far scenery (pale, soft, slow), near scenery,
the puppets, then small lights in front. st.t is seconds into the scene, st.T seconds into the film."""
import math
from shadow import *                       # Stage things: GROUND, W, H, run_show, title_card, clamp, lerp, span, pulse, ease
from puppets import *                      # person, walk, mix, POSES, beast, bird, tree, hut, pot, hills, ground, ...
from sfkit import line, line_end, word, after, DUR
from cast import *


def far(L):                                # scenery sheets are cut once and kept; L is a pen in screen pixels
    mountains(L.at(0, 760), 2800, 260, seed=2)


def mid(L):
    hills(L.at(0, 830), 2800, 90, seed=4); tree(L.at(520, 850, .7), "pine", seed=1); tree(L.at(690, 860, .55), "pine", seed=2); tree(L.at(2050, 850, .8), "bare", seed=3)


def near(L):
    ground(L.at(0, GROUND), 2800, seed=1); reeds(L.at(1700, GROUND), seed=2); rock(L.at(2250, GROUND), 150, 70)


def s_title(st):                           # the title sits in the silence before the first line ("lead" in script.json)
    title_card(st, "A SHADOW TALE", "told with paper and light")


def s_wake(st):                            # the lamp comes up on an empty stage: dark, then teal
    st.backdrop("dark", "teal", span(st.t, 0, 2.5), lamp=(.68, .3)); st.stars(60, seed=2, a=span(st.t, 1, 3)); st.moon(1320, lerp(520, 300, span(st.t, 0, st.dur)), 80)
    st.layer("far", far, tone=.3, blur=3); st.layer("mid", mid, tone=.6, blur=1.2); st.layer("near", near)


def s_walk(st):                            # night: a teal gel, a moon, and the traveller walking in from the wings
    st.backdrop("teal", lamp=(.68, .3)); st.stars(60, seed=2); st.moon(1320, 300, 80)
    st.layer("far", far, x=st.t * 5, tone=.3, blur=3); st.layer("mid", mid, x=st.t * 12, tone=.6, blur=1.2); st.layer("near", near, x=st.t * 24)
    x = lerp(-120, 900, span(st.T, line(1) - .4, line_end(1) + 1.5))                    # where the traveller is now
    st.glow(x + 78, GROUND - 190, 150, (255, 200, 110), .8)                             # the lantern's light, behind the puppet
    with st.pen(x, GROUND) as p: traveller(p, walk(x + 120))
    st.fireflies(18, seed=3)


def s_things(st):                          # day: amber, a sun, and a few of the things the engine can cut
    st.backdrop("amber", lamp=(.4, .42)); st.sun(760, 400, 110)
    st.layer("mid", lambda L: (hills(L.at(0, 820), 2800, 80, seed=7), tree(L.at(1500, 840, .7), "baobab", seed=2)), x=st.t * 8, tone=.4, blur=2)
    st.layer("near", lambda L: (ground(L.at(0, GROUND), 2800, seed=3), tree(L.at(330, GROUND), "acacia", seed=7), hut(L.at(1560, GROUND))), x=st.t * 16)
    with st.pen(1000 + st.t * 40, GROUND) as p: beast(p, "antelope", st.t * 40)
    for i in range(3):
        with st.pen(500 + i * 130 + st.t * 90, 250 + i * 46 + 16 * math.sin(st.T * 2 + i), .8) as p: bird(p, st.T * 9 + i)
    st.dust(24)


def s_ask(st):                             # the last line: a fire, and the traveller bowing to the audience
    st.backdrop("ember", "amber", span(st.t, 0, 3), lamp=(.5, .6))
    st.layer("near", lambda L: (ground(L.at(0, GROUND), 2800, seed=5), tree(L.at(1550, GROUND, 1.1), "round", seed=4)))
    st.fire(960, GROUND - 6)
    with st.pen(960, GROUND) as p: logs(p)
    bow = pulse(st.T, word("shadows"), DUR, .8)
    with st.pen(640, GROUND) as p: traveller(p, mix("give", "bow", bow), talk=abs(math.sin(st.T * 11)) * (st.T < word("shadows")))
    with st.pen(1250, GROUND, flip=True) as p: person(p, mix("stand", "cheer", bow), CHILD)


# (start, scene) or (start, scene, how it arrives): "dissolve" (the default), "cut", "fade" or "curtain"
SCENES = [(0.0, s_title), (line(0) - .4, s_wake, "curtain"), (line(1) - .3, s_walk, "cut"), (line(2), s_things), (line(3), s_ask, "fade")]

if __name__ == "__main__":
    run_show(SCENES, cast=sheet)
