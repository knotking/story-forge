"""Set: the surface of a small moon - grey ground with craters, a rocket, a starry sky and a blue planet on the horizon.

Acting area: x -4..3, y -3..1. The rocket stands at the right (x 4.5, y 2).
"""
import random
from ..kit import *
from .common import sky, light


def build(scene, seed=11):
    rnd = random.Random(seed)
    DUST = mat("Moon_Dust", (0.42, 0.42, 0.45), 0, 0.95); DARK = mat("Moon_Dark", (0.22, 0.22, 0.25), 0, 0.95)
    box("Moon_Ground", (-60, 60), (-60, 60), (-0.3, 0.0), DUST)
    bm = bmesh.new(); rims = bmesh.new()
    for _ in range(26):
        x, y, r = rnd.uniform(-22, 22), rnd.uniform(-8, 26), rnd.uniform(0.5, 2.2)
        if abs(x) < 4.5 and -3.5 < y < 1.5: continue
        add_cyl(bm, (x, y, 0.006), r, 0.012, seg=24)
        for k in range(18):
            a = k / 18 * 2 * math.pi; add_ball(rims, (x + r * math.cos(a), y + r * math.sin(a), 0.02), (r * 0.2, r * 0.2, 0.07 + r * 0.03), seg=6)
    obj("Moon_Craters", bm, DARK, True); obj("Moon_Crater_Rims", rims, DUST, True)
    bm = bmesh.new()
    for _ in range(40):
        s = rnd.uniform(0.08, 0.35); add_ball(bm, (rnd.uniform(-18, 18), rnd.uniform(-5, 20), s * 0.4), (s, s * 0.8, s * 0.6), seg=7)
    obj("Moon_Rocks", bm, DARK, True)
    bm = bmesh.new()
    for _ in range(420):
        a = rnd.uniform(0, 2 * math.pi); e = rnd.uniform(0.03, 1.45); R = 75; s = rnd.uniform(0.06, 0.2)
        add_ball(bm, (R * math.cos(e) * math.cos(a), R * math.cos(e) * math.sin(a), R * math.sin(e)), (s, s, s), seg=4)
    obj("Space_Stars", bm, mat("Space_Star", (1, 1, 0.95), 0, 0.5, 14), True)
    bm = bmesh.new(); add_ball(bm, (-18, 55, 16), (9, 9, 9), seg=32)
    planet = obj("Space_Planet", bm, mat("Space_Planet", (0.08, 0.3, 0.75), 0, 0.6, 0.35), True)
    bm = bmesh.new()
    for _ in range(12):
        a, e = rnd.uniform(3.2, 6.0), rnd.uniform(-0.8, 0.9)
        add_ball(bm, (-18 + 9.05 * math.cos(e) * math.cos(a), 55 + 9.05 * math.cos(e) * math.sin(a), 16 + 9.05 * math.sin(e)), (2.2, 1.0, 1.4), seg=10)
    obj("Space_Planet_Land", bm, mat("Space_Land", (0.15, 0.5, 0.2), 0, 0.7, 0.3), True)
    rocket = empty("Rocket", (4.6, 2.2, 0)); RW = mat("Rocket_White", (0.9, 0.9, 0.92), 0.2, 0.3); RR = mat("Rocket_Red", "#e63946", 0.2, 0.35)
    bm = bmesh.new(); add_cyl(bm, (0, 0, 2.3), 0.7, 3.0, seg=28); add_cyl(bm, (0, 0, 0.55), 0.5, 0.5, r2=0.7, seg=28); obj("Rocket_Body", bm, RW, True, rocket)
    bm = bmesh.new(); add_cyl(bm, (0, 0, 4.5), 0.7, 1.4, r2=0.02, seg=28)
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.5; bmesh.ops.create_cube(bm, size=1, matrix=Matrix.Translation((0.85 * math.cos(a), 0.85 * math.sin(a), 0.75)) @
                                                              Matrix.Rotation(a, 4, 'Z') @ Matrix.Diagonal((0.7, 0.07, 1.3, 1)))
    obj("Rocket_Trim", bm, RR, True, rocket)
    bm = bmesh.new(); add_cyl(bm, (0, -0.68, 2.9), 0.28, 0.08, seg=20, rot=Euler((math.radians(90), 0, 0)))
    obj("Rocket_Window", bm, mat("Rocket_Window", (0.4, 0.85, 1.0), 0, 0.1, 2.5), True, rocket)
    bm = bmesh.new()
    for k in range(3):
        a = k * 2 * math.pi / 3 + 0.5; add_cyl(bm, (0.95 * math.cos(a), 0.95 * math.sin(a), 0.15), 0.06, 0.3, seg=8)
    obj("Rocket_Legs", bm, mat("Rocket_Metal", (0.3, 0.3, 0.33), 0.9, 0.4), True, rocket)
    bm = bmesh.new(); add_cyl(bm, (-2.6, 2.0, 0.9), 0.02, 1.8, seg=6); add_box(bm, (-2.58, -1.9), (1.99, 2.01), (1.35, 1.78))
    obj("Moon_Flag", bm, mat("Moon_Flag", "#f4a261", 0, 0.7), True)
    sun = light("Sun", 'SUN', (8, -6, 9), 3.2, (1.0, 0.98, 0.95), rot=(math.radians(60), 0, math.radians(55)))
    light("Space_Fill", 'AREA', (-4, -8, 4), 500, (0.5, 0.65, 1.0), size=8, aim=(0, 0, 1))
    bg = sky(scene, "#05060f", "#000003", 0.2, "Space_World"); scene.view_settings.exposure = -0.2
    return dict(rocket=rocket, planet=planet, sun=sun, world_bg=bg)
