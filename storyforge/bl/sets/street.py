"""Set: a small-town street - a row of colourful shopfronts and houses, pavement, road, street lamps and a zebra crossing.

The buildings stand along +Y facing the camera (-Y). Acting area: the pavement, x -9..9, y -1.6..0.4. The road is y -6.5..-2.2.
"""
import random
from ..kit import *
from .common import sky, light, tree


def build(scene, seed=8, time="day"):
    rnd = random.Random(seed)
    box("Street_Ground", (-45, 45), (-45, 45), (-0.3, -0.12), mat("Street_Grass", (0.22, 0.48, 0.16), 0, 0.9))
    box("Street_Road", (-45, 45), (-6.6, -2.2), (-0.14, -0.06), mat("Street_Road", (0.07, 0.07, 0.08), 0, 0.85))
    box("Street_Pavement", (-45, 45), (-2.2, 1.0), (-0.14, 0.0), mat("Street_Pavement", (0.62, 0.6, 0.57), 0, 0.8))
    box("Street_Kerb", (-45, 45), (-2.3, -2.2), (-0.1, 0.02), mat("Street_Kerb", (0.8, 0.8, 0.78), 0, 0.7))
    WHITE = mat("Street_White", (0.92, 0.92, 0.9), 0, 0.6); bm = bmesh.new()
    for k in range(-9, 10): add_box(bm, (k * 4 - 0.8, k * 4 + 0.8), (-4.5, -4.3), (-0.059, -0.055))
    for k in range(7): add_box(bm, (5.2, 6.4), (-6.3 + k * 0.6, -6.0 + k * 0.6), (-0.059, -0.054))
    obj("Street_Markings", bm, WHITE)
    cols = ("#f4a261", "#e9c46a", "#8ecae6", "#f28482", "#b5e48c", "#cdb4db"); x = -14.0; houses = []
    for i in range(7):
        w = rnd.uniform(3.4, 4.6); h = rnd.uniform(3.2, 4.6); root = empty(f"Street_House_{i}", (x + w / 2, 1.0, 0)); houses.append(root)
        box(f"House_{i}_Body", (-w / 2, w / 2), (0, 4), (0, h), mat(f"House_Wall_{i % 6}", cols[i % 6], 0, 0.8), root)
        bm = bmesh.new(); v = [bm.verts.new(p) for p in ((-w / 2 - 0.2, -0.2, h), (w / 2 + 0.2, -0.2, h), (w / 2 + 0.2, 4.2, h), (-w / 2 - 0.2, 4.2, h), (-w / 2 - 0.2, 2, h + 1.3), (w / 2 + 0.2, 2, h + 1.3))]
        for f in ((0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)): bm.faces.new([v[k] for k in f])
        obj(f"House_{i}_Roof", bm, mat("House_Roof", (0.45, 0.16, 0.12), 0, 0.7), parent=root)
        box(f"House_{i}_Door", (-0.45, 0.45), (-0.05, 0.02), (0, 2.0), mat(f"House_Door_{i % 3}", ("#264653", "#9d0208", "#3a5a40")[i % 3], 0, 0.5), root)
        bm = bmesh.new()
        for wx in (-w / 2 + 0.75, w / 2 - 0.75):
            add_box(bm, (wx - 0.45, wx + 0.45), (-0.04, 0.02), (1.1, 2.1))
            if h > 3.8: add_box(bm, (wx - 0.4, wx + 0.4), (-0.04, 0.02), (2.7, 3.5))
        obj(f"House_{i}_Windows", bm, mat("House_Glass", (0.55, 0.8, 1.0), 0, 0.1, 0.6 if time == "day" else 4.0), parent=root)
        if i % 2 == 0:
            bm = bmesh.new(); add_box(bm, (-w / 2 + 0.2, w / 2 - 0.2), (-0.9, 0), (2.3, 2.42))
            obj(f"House_{i}_Awning", bm, mat(f"House_Awning_{i % 3}", ("#e63946", "#2a9d8f", "#f77f00")[i % 3], 0, 0.7), parent=root)
        x += w + 0.25
    lamps = []
    for i, lx in enumerate((-8, 0, 8)):
        bm = bmesh.new(); add_cyl(bm, (lx, -1.9, 1.7), 0.05, 3.4, seg=8); add_box(bm, (lx - 0.03, lx + 0.03), (-2.5, -1.9), (3.35, 3.41))
        obj(f"Street_Lamp_{i}", bm, mat("Street_Metal", (0.1, 0.11, 0.13), 0.8, 0.4), True)
        bm = bmesh.new(); add_ball(bm, (lx, -2.5, 3.28), (0.16, 0.16, 0.1), seg=12)
        obj(f"Street_Lamp_Bulb_{i}", bm, mat("Street_Bulb", (1, 0.85, 0.55), 0, 0.3, 1.0 if time == "day" else 10.0), True)
        if time != "day": lamps.append(light(f"Street_Lamp_Light_{i}", 'POINT', (lx, -2.5, 3.1), 900, (1, 0.8, 0.5)))
    for i, tx in enumerate((-11, -4, 4, 11)): tree(f"Street_Tree_{i}", tx, -1.7, 3.2, 0.95, rnd=rnd)
    bm = bmesh.new(); add_box(bm, (2.2, 3.6), (0.35, 0.75), (0.4, 0.46)); add_box(bm, (2.2, 3.6), (0.72, 0.78), (0.46, 0.9))
    for sx in (2.3, 3.5): add_box(bm, (sx - 0.03, sx + 0.03), (0.38, 0.75), (0, 0.4))
    bench = obj("Street_Bench", bm, mat("Street_Bench", (0.36, 0.2, 0.09), 0, 0.6))
    if time == "day":
        sun = light("Sun", 'SUN', (5, -8, 10), 2.4, (1.0, 0.95, 0.86), rot=(math.radians(52), 0, math.radians(30))); bg = sky(scene, "#d7ebff", "#4d93ea", 0.9, "Street_Sky")
    else:
        sun = light("Sun", 'SUN', (-5, -6, 6), 0.35, (0.6, 0.7, 1.0), rot=(math.radians(60), 0, math.radians(-40))); bg = sky(scene, "#f08a5d", "#1b2452", 0.35, "Street_Sky")
    light("Street_Fill", 'AREA', (0, -10, 4), 400, (0.95, 0.97, 1.0), size=10, aim=(0, 0, 1.2)); scene.view_settings.exposure = -0.3
    return dict(houses=houses, bench=bench, sun=sun, world_bg=bg, lamps=lamps)
