"""Set: a sunny park - lawn, a winding path, trees, a bench, a pond, a lamp post and flower beds.

The open lawn in the middle (x -4..4, y -3..1) is the acting area; the camera looks from -Y.
"""
import random
from ..kit import *
from .common import sky, light, tree, flowers


def build(scene, seed=3, time="day"):
    rnd = random.Random(seed)
    GRASS = mat("Park_Grass", (0.20, 0.50, 0.14), 0, 0.9); PATH = mat("Park_Path", (0.72, 0.60, 0.42), 0, 0.85)
    WOOD = mat("Park_Wood", (0.36, 0.19, 0.08), 0, 0.6); METAL = mat("Park_Metal", (0.12, 0.13, 0.15), 0.8, 0.4)
    WATER = mat("Park_Water", (0.10, 0.42, 0.62), 0.2, 0.08); STONE = mat("Park_Stone", (0.5, 0.5, 0.52), 0, 0.8)
    box("Park_Lawn", (-45, 45), (-45, 45), (-0.2, 0.0), GRASS)
    bm = bmesh.new()                                                  # winding path as overlapping discs
    for i in range(60):
        x = -15 + i * 0.5; add_cyl(bm, (x, -1.6 + 0.7 * math.sin(x * 0.45), 0.012), 0.75, 0.02, seg=16)
    obj("Park_Path", bm, PATH)
    bm = bmesh.new(); add_cyl(bm, (-5.2, 3.2, 0.015), 2.2, 0.03, seg=40); pond = obj("Park_Pond", bm, WATER, True); pond.scale = (1.3, 0.8, 1)
    bm = bmesh.new()
    for i in range(22):
        a = i / 22 * 2 * math.pi; add_ball(bm, (-5.2 + 2.95 * math.cos(a), 3.2 + 1.85 * math.sin(a), 0.05), (0.2 + rnd.random() * 0.1, 0.2, 0.12), seg=8)
    obj("Park_Pond_Stones", bm, STONE, True)
    for i, (x, y, h, c) in enumerate(((-7.5, 6, 4.2, 1.5), (-2.5, 7, 3.6, 1.3), (2.5, 6.5, 4.5, 1.6), (7, 5.5, 3.8, 1.4), (10.5, 2, 4.0, 1.5),
                                      (-10.5, 1.5, 3.9, 1.4), (5.5, 2.6, 3.0, 1.1), (-8.5, -4.5, 3.4, 1.2), (9, -4.8, 3.6, 1.3))):
        tree(f"Park_Tree_{i}", x, y, h, c, rnd=rnd)
    bench = empty("Park_Bench", (2.6, 1.6, 0)); bm = bmesh.new()
    for k in range(3): add_box(bm, (-0.8, 0.8), (-0.24 + k * 0.17, -0.10 + k * 0.17), (0.43, 0.47))
    for k in range(3): add_box(bm, (-0.8, 0.8), (0.27, 0.31), (0.56 + k * 0.15, 0.68 + k * 0.15))
    obj("Park_Bench_Seat", bm, WOOD, parent=bench)
    bm = bmesh.new()
    for sx in (-0.7, 0.7):
        add_box(bm, (sx - 0.03, sx + 0.03), (-0.24, -0.18), (0, 0.43)); add_box(bm, (sx - 0.03, sx + 0.03), (0.25, 0.31), (0, 1.0))
        add_box(bm, (sx - 0.03, sx + 0.03), (-0.24, 0.31), (0.39, 0.43))
    obj("Park_Bench_Frame", bm, METAL, parent=bench)
    bm = bmesh.new(); add_cyl(bm, (-3.2, 1.9, 1.5), 0.05, 3.0, seg=10); add_cyl(bm, (-3.2, 1.9, 0.08), 0.16, 0.16, seg=12)
    obj("Park_Lamp_Post", bm, METAL, True)
    bm = bmesh.new(); add_ball(bm, (-3.2, 1.9, 3.1), (0.2, 0.2, 0.22), seg=14)
    obj("Park_Lamp", bm, mat("Park_Lamp", (1.0, 0.85, 0.55), 0, 0.3, 8.0 if time != "day" else 1.5), True)
    flowers("Park_Flowers_A", [(rnd.uniform(-2.2, 0.6), rnd.uniform(2.6, 4.0), 0) for _ in range(40)], rnd=rnd)
    flowers("Park_Flowers_B", [(rnd.uniform(4.5, 7.5), rnd.uniform(-0.2, 1.2), 0) for _ in range(30)], rnd=rnd)
    flowers("Park_Flowers_C", [(rnd.uniform(-8, -5), rnd.uniform(-2.8, -0.8), 0) for _ in range(25)], rnd=rnd)
    bm = bmesh.new()
    for _ in range(14):
        x, y = rnd.uniform(-12, 12), rnd.uniform(8, 10); add_ball(bm, (x, y, 0.5), (1.1, 0.8, 0.75), seg=10)
    obj("Park_Hedge", bm, mat("Park_Hedge", (0.05, 0.28, 0.08), 0, 0.8), True)
    if time == "day":
        sun = light("Sun", 'SUN', (6, -6, 10), 2.2, (1.0, 0.95, 0.86), rot=(math.radians(50), 0, math.radians(35)))
        bg = sky(scene, "#cfe6ff", "#4a90e8", 0.9, "Park_Sky"); lamp = light("Park_Lamp_Light", 'POINT', (-3.2, 1.9, 3.0), 30, (1, 0.85, 0.6))
    else:
        sun = light("Sun", 'SUN', (-6, -4, 8), 0.5, (1.0, 0.6, 0.4), rot=(math.radians(72), 0, math.radians(-50)))
        bg = sky(scene, "#ff9a5c", "#2b3a7a", 0.5, "Park_Sky"); lamp = light("Park_Lamp_Light", 'POINT', (-3.2, 1.9, 3.0), 900, (1, 0.8, 0.5))
    light("Park_Fill", 'AREA', (0, -9, 4), 250, (0.9, 0.95, 1.0), size=8, aim=(0, 0, 1))
    scene.view_settings.exposure = -0.3
    return dict(bench=bench, pond=pond, sun=sun, world_bg=bg, lamp=lamp)
