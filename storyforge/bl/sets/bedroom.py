"""Set: a cosy bedroom at night - bed, window with a moon, bedside lamp, rug, shelf and toy box.

The room is open towards -Y (the camera side). Floor area for acting: x -1..3, y -0.5..2.2. The bed is on the left.
"""
import random
from ..kit import *
from .common import sky, light


def build(scene, seed=5, wall="#8fa8d8"):
    rnd = random.Random(seed)
    WALL = mat("Room_Wall", wall, 0, 0.9); FLOOR = mat("Room_Floor", (0.33, 0.19, 0.09), 0, 0.5); WHITE = mat("Room_White", (0.9, 0.9, 0.88), 0, 0.6)
    WOOD = mat("Room_Wood", (0.42, 0.24, 0.11), 0, 0.5); BLANKET = mat("Room_Blanket", "#d9534f", 0, 0.8); RUG = mat("Room_Rug", "#e9c46a", 0, 0.95)
    box("Room_Floor", (-4, 4), (-3.5, 3.2), (-0.1, 0.0), FLOOR)
    box("Room_Wall_Back_L", (-4, -0.2), (3.0, 3.2), (0, 3.0), WALL); box("Room_Wall_Back_R", (1.8, 4), (3.0, 3.2), (0, 3.0), WALL)
    box("Room_Wall_Back_Low", (-0.2, 1.8), (3.0, 3.2), (0, 1.0), WALL); box("Room_Wall_Back_Top", (-0.2, 1.8), (3.0, 3.2), (2.4, 3.0), WALL)
    box("Room_Wall_Left", (-4.2, -4), (-3.5, 3.2), (0, 3.0), WALL); box("Room_Wall_Right", (4, 4.2), (-3.5, 3.2), (0, 3.0), WALL)
    box("Room_Skirting", (-4, 4), (2.95, 3.0), (0, 0.12), WHITE)
    bm = bmesh.new()                                                  # window frame + night sky panel + moon
    for x in (-0.2, 0.77, 1.74): add_box(bm, (x, x + 0.06), (2.94, 3.02), (1.0, 2.4))
    for z in (1.0, 1.68, 2.34): add_box(bm, (-0.2, 1.8), (2.94, 3.02), (z, z + 0.06))
    add_box(bm, (-0.3, 1.9), (2.8, 3.02), (0.94, 1.0)); obj("Room_Window_Frame", bm, WHITE)
    box("Room_Night_Sky", (-3, 5), (6.0, 6.1), (-1, 6), mat("Room_Night", (0.02, 0.04, 0.14), 0, 1, 0.6))
    bm = bmesh.new(); add_ball(bm, (1.25, 5.8, 2.15), (0.3, 0.05, 0.3), seg=24); obj("Room_Moon", bm, mat("Room_Moon", (1.0, 0.97, 0.8), 0, 0.5, 9), True)
    bm = bmesh.new()
    for _ in range(40): add_ball(bm, (rnd.uniform(-2.5, 4.5), 5.9, rnd.uniform(0.6, 5)), (0.02, 0.02, 0.02), seg=6)
    obj("Room_Stars", bm, mat("Room_Star", (1, 1, 0.9), 0, 0.5, 12), True)
    for sx in (-0.42, 1.95):
        bm = bmesh.new()
        for k in range(6): add_cyl(bm, (sx + k * 0.05, 2.9, 1.7), 0.045, 1.6, seg=8)
        obj(f"Room_Curtain_{'L' if sx < 0 else 'R'}", bm, mat("Room_Curtain", "#f4a261", 0, 0.9), True)
    bed = empty("Room_Bed", (-2.3, 1.7, 0))
    box("Bed_Frame", (-0.75, 0.75), (-1.1, 1.15), (0.12, 0.34), WOOD, bed); box("Bed_Head", (-0.8, 0.8), (1.1, 1.2), (0.12, 1.1), WOOD, bed)
    box("Bed_Mattress", (-0.7, 0.7), (-1.05, 1.08), (0.34, 0.52), WHITE, bed)
    bm = bmesh.new(); add_ball(bm, (0, 0.75, 0.6), (0.42, 0.24, 0.1), seg=16); obj("Bed_Pillow", bm, WHITE, True, bed)
    bm = bmesh.new(); add_box(bm, (-0.74, 0.74), (-1.08, 0.35), (0.50, 0.58)); obj("Bed_Blanket", bm, BLANKET, parent=bed)
    for sx in (-0.7, 0.7):
        for sy in (-1.05, 1.1): box(f"Bed_Leg_{sx}_{sy}", (sx - 0.04, sx + 0.04), (sy - 0.04, sy + 0.04), (0, 0.12), WOOD, bed)
    box("Room_Bedside", (-1.25, -0.75), (2.4, 2.9), (0, 0.55), WOOD)
    bm = bmesh.new(); add_cyl(bm, (-1.0, 2.65, 0.67), 0.03, 0.24, seg=8); add_cyl(bm, (-1.0, 2.65, 0.57), 0.09, 0.03, seg=12); obj("Room_Lamp_Stand", bm, WOOD, True)
    bm = bmesh.new(); add_cyl(bm, (-1.0, 2.65, 0.88), 0.17, 0.2, r2=0.1, seg=16)
    shade = obj("Room_Lamp_Shade", bm, mat("Room_Lamp_Shade", (1.0, 0.8, 0.45), 0, 0.5, 4.0), True)
    bm = bmesh.new(); add_cyl(bm, (1.3, 0.6, 0.012), 1.25, 0.024, seg=40); obj("Room_Rug", bm, RUG, True)
    box("Room_Toybox", (2.9, 3.7), (2.2, 2.85), (0, 0.5), mat("Room_Toybox", "#2a9d8f", 0, 0.6))
    bm = bmesh.new(); add_ball(bm, (3.15, 2.5, 0.62), (0.14, 0.14, 0.14), seg=12); add_box(bm, (3.4, 3.6), (2.35, 2.55), (0.5, 0.7))
    obj("Room_Toys", bm, mat("Room_Toys", "#e76f51", 0, 0.5), True)
    box("Room_Shelf", (2.3, 3.8), (2.75, 3.0), (1.6, 1.65), WOOD)
    for k in range(9):
        box(f"Room_Book_{k}", (2.4 + k * 0.14, 2.51 + k * 0.14), (2.78, 2.98), (1.65, 1.9 + rnd.random() * 0.1),
            mat(f"Room_Book_{k % 4}", ("#e63946", "#457b9d", "#f1c40f", "#2a9d8f")[k % 4], 0, 0.7))
    lamp = light("Room_Lamp_Light", 'POINT', (-1.0, 2.55, 0.95), 160, (1.0, 0.72, 0.4))
    moon = light("Room_Moonlight", 'AREA', (1.0, 2.6, 2.3), 220, (0.55, 0.68, 1.0), size=1.4, aim=(1.0, -1.0, 0.0))
    fill = light("Room_Fill", 'AREA', (1, -5, 3.2), 260, (0.75, 0.8, 1.0), size=6, aim=(0, 1, 1))
    bg = sky(scene, "#0b1030", "#02030a", 0.15, "Room_World"); scene.view_settings.exposure = 0.0
    return dict(bed=bed, lamp=lamp, lamp_shade=shade, moonlight=moon, fill=fill, world_bg=bg)
