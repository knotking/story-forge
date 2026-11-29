"""Set: a storybook forest clearing - tall pines and round trees, a log, mushrooms, rocks, ferns and a little stream.

Acting area: the clearing, x -3.5..3.5, y -2.5..1.5. The fallen log (a seat, 0.4 m) lies at (2.2, 0.6).
"""
import random
from ..kit import *
from .common import sky, light, tree, flowers


def build(scene, seed=6, time="day"):
    rnd = random.Random(seed)
    box("Forest_Floor", (-45, 45), (-45, 45), (-0.2, 0), mat("Forest_Floor", (0.16, 0.33, 0.11), 0, 0.95))
    PINE = mat("Forest_Pine", (0.04, 0.24, 0.1), 0, 0.8); BARK = mat("Forest_Bark", (0.2, 0.11, 0.05), 0, 0.85)
    trunks = bmesh.new(); needles = bmesh.new(); n = 0
    while n < 46:
        x, y = rnd.uniform(-20, 20), rnd.uniform(-9, 22)
        if abs(x) < 4.6 and -3.6 < y < 2.6 or (y < -3 and abs(x) < 9): continue
        h = rnd.uniform(5, 9); n += 1
        if n % 4 == 0: tree(f"Forest_Tree_{n}", x, y, rnd.uniform(3.5, 5), rnd.uniform(1.3, 1.9), rnd=rnd); continue
        add_cyl(trunks, (x, y, h * 0.25), 0.18, h * 0.5, r2=0.1, seg=8)
        for k in range(4): add_cyl(needles, (x, y, h * (0.42 + 0.17 * k)), (1.7 - 0.36 * k) * h / 7, h * 0.26, r2=0.02, seg=10)
    obj("Forest_Trunks", trunks, BARK, True); obj("Forest_Pines", needles, PINE, True)
    bm = bmesh.new(); add_cyl(bm, (2.2, 0.6, 0.2), 0.2, 2.2, seg=14, rot=Euler((0, math.radians(90), math.radians(12))))
    log = obj("Forest_Log", bm, BARK, True)
    caps = bmesh.new(); stems = bmesh.new()
    for _ in range(14):
        x, y, s = rnd.uniform(-4.2, 4.2), rnd.uniform(-3, 2.2), rnd.uniform(0.06, 0.13)
        add_cyl(stems, (x, y, s * 0.8), s * 0.3, s * 1.6, seg=8); add_ball(caps, (x, y, s * 1.7), (s, s, s * 0.6), seg=10)
    obj("Forest_Mushroom_Stems", stems, mat("Forest_Stem", (0.92, 0.9, 0.82), 0, 0.7), True); obj("Forest_Mushroom_Caps", caps, mat("Forest_Cap", "#d62828", 0, 0.5), True)
    bm = bmesh.new()
    for _ in range(18):
        s = rnd.uniform(0.15, 0.5); add_ball(bm, (rnd.uniform(-9, 9), rnd.uniform(-4, 7), s * 0.35), (s, s * 0.8, s * 0.55), seg=8)
    obj("Forest_Rocks", bm, mat("Forest_Rock", (0.38, 0.38, 0.4), 0, 0.9), True)
    bm = bmesh.new()
    for i in range(50): xx = -12 + i * 0.5; add_cyl(bm, (xx, 3.4 + 0.8 * math.sin(xx * 0.5), 0.012), 0.55, 0.02, seg=12)
    stream = obj("Forest_Stream", bm, mat("Forest_Water", (0.1, 0.4, 0.6), 0.2, 0.08), True)
    bm = bmesh.new()
    for _ in range(40):
        x, y = rnd.uniform(-8, 8), rnd.uniform(-4, 6)
        if abs(x) < 3 and -2 < y < 1: continue
        for k in range(5): a = k * 1.256; add_ball(bm, (x + 0.16 * math.cos(a), y + 0.16 * math.sin(a), 0.14), (0.16, 0.05, 0.07), seg=6)
    obj("Forest_Ferns", bm, mat("Forest_Fern", (0.1, 0.42, 0.14), 0, 0.8), True)
    flowers("Forest_Flowers", [(rnd.uniform(-4, 4), rnd.uniform(-3, 2), 0) for _ in range(30)], 0.2, rnd=rnd)
    if time == "day":
        sun = light("Sun", 'SUN', (4, -5, 12), 2.6, (1.0, 0.95, 0.8), rot=(math.radians(38), 0, math.radians(25))); bg = sky(scene, "#cfe8d8", "#5fa8e8", 0.7, "Forest_Sky")
    else:
        sun = light("Sun", 'SUN', (-4, -5, 9), 0.45, (0.6, 0.72, 1.0), rot=(math.radians(50), 0, math.radians(-30))); bg = sky(scene, "#1b2a4a", "#04060f", 0.25, "Forest_Sky")
    light("Forest_Fill", 'AREA', (0, -8, 4), 350, (0.9, 1.0, 0.92), size=8, aim=(0, 0, 1)); scene.view_settings.exposure = -0.15
    return dict(log=log, stream=stream, sun=sun, world_bg=bg)
