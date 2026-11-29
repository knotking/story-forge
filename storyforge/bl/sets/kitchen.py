"""Set: a bright family kitchen - counters, stove, fridge, window, and a table with four chairs.

Open towards -Y (the camera side). Acting area: x -2.5..3, y -1.5..1.6. The table is at (1.2, 0.2), top at 0.75 m;
chairs seat at 0.45 m at (1.2, -0.75) facing +Y... and (1.2, 1.15), (0.2, 0.2), (2.2, 0.2). Counter top is 0.92 m high.
"""
import random
from ..kit import *
from .common import sky, light


def build(scene, seed=4, wall="#f6e3b4", cabinet="#4f9d8f"):
    WALL = mat("Kit_Wall", wall, 0, 0.9); FLOOR = mat("Kit_Floor", (1, 1, 1), 0, 0.4); WOOD = mat("Kit_Wood", (0.5, 0.3, 0.14), 0, 0.5)
    CAB = mat("Kit_Cabinet", cabinet, 0, 0.5); TOP = mat("Kit_Counter", (0.85, 0.85, 0.82), 0, 0.3); STEEL = mat("Kit_Steel", (0.7, 0.7, 0.72), 0.9, 0.3)
    WHITE = mat("Kit_White", (0.93, 0.93, 0.9), 0, 0.5); nt = FLOOR.node_tree; ch = nt.nodes.new("ShaderNodeTexChecker"); tc = nt.nodes.new("ShaderNodeTexCoord")
    ch.inputs["Color1"].default_value = (0.9, 0.9, 0.86, 1); ch.inputs["Color2"].default_value = (0.55, 0.72, 0.78, 1); ch.inputs["Scale"].default_value = 2.0
    nt.links.new(tc.outputs["Object"], ch.inputs["Vector"]); nt.links.new(ch.outputs["Color"], bsdf(FLOOR).inputs["Base Color"])
    box("Kit_Floor", (-4.5, 4.5), (-3.5, 3.0), (-0.1, 0), FLOOR)
    box("Kit_Wall_L", (-4.5, -1.2), (2.8, 3.0), (0, 3), WALL); box("Kit_Wall_R", (0.8, 4.5), (2.8, 3.0), (0, 3), WALL)
    box("Kit_Wall_Low", (-1.2, 0.8), (2.8, 3.0), (0, 1.15), WALL); box("Kit_Wall_Top", (-1.2, 0.8), (2.8, 3.0), (2.3, 3), WALL)
    box("Kit_Wall_Left", (-4.7, -4.5), (-3.5, 3), (0, 3), WALL); box("Kit_Wall_Right", (4.5, 4.7), (-3.5, 3), (0, 3), WALL)
    bm = bmesh.new()
    for x in (-1.2, -0.23, 0.74): add_box(bm, (x, x + 0.06), (2.74, 2.82), (1.15, 2.3))
    for z in (1.15, 2.24): add_box(bm, (-1.2, 0.8), (2.74, 2.82), (z, z + 0.06))
    obj("Kit_Window", bm, WHITE); box("Kit_Outside", (-4, 4), (6, 6.1), (-1, 6), mat("Kit_Outside", (0.45, 0.72, 1.0), 0, 1, 1.2))
    box("Kit_Counter_Base", (-4.4, 2.4), (2.1, 2.8), (0, 0.88), CAB); box("Kit_Counter_Top", (-4.45, 2.45), (2.05, 2.8), (0.88, 0.92), TOP)
    bm = bmesh.new()
    for k in range(8): add_box(bm, (-4.3 + k * 0.84, -3.56 + k * 0.84), (2.07, 2.1), (0.1, 0.8))
    obj("Kit_Doors", bm, mat("Kit_Door", (0.9, 0.9, 0.86), 0, 0.5))
    box("Kit_Upper_L", (-4.4, -1.4), (2.4, 2.8), (1.7, 2.6), CAB); box("Kit_Upper_R", (1.0, 2.4), (2.4, 2.8), (1.7, 2.6), CAB)
    box("Kit_Stove", (-3.3, -2.4), (2.08, 2.8), (0.92, 0.95), mat("Kit_Stove", (0.05, 0.05, 0.06), 0.3, 0.3))
    bm = bmesh.new(); add_cyl(bm, (-2.85, 2.42, 1.03), 0.17, 0.16, seg=20); add_cyl(bm, (-2.6, 2.3, 1.06), 0.02, 0.22, seg=6, rot=Euler((0, math.radians(90), 0)))
    obj("Kit_Pot", bm, STEEL, True)
    box("Kit_Fridge", (2.6, 3.6), (2.0, 2.8), (0, 2.0), WHITE); box("Kit_Fridge_Handle", (2.68, 2.72), (1.95, 2.0), (0.9, 1.6), STEEL)
    bm = bmesh.new(); add_cyl(bm, (-0.2, 2.45, 0.925), 0.3, 0.02, seg=24); obj("Kit_Sink", bm, STEEL, True)
    bm = bmesh.new(); add_cyl(bm, (-0.2, 2.68, 1.07), 0.02, 0.3, seg=8); add_cyl(bm, (-0.2, 2.58, 1.21), 0.018, 0.2, seg=8, rot=Euler((math.radians(90), 0, 0)))
    obj("Kit_Tap", bm, STEEL, True)
    table = empty("Kit_Table", (1.2, 0.2, 0)); box("Kit_Table_Top", (-0.9, 0.9), (-0.55, 0.55), (0.71, 0.75), WOOD, table)
    bm = bmesh.new()
    for sx in (-0.8, 0.8):
        for sy in (-0.45, 0.45): add_box(bm, (sx - 0.035, sx + 0.035), (sy - 0.035, sy + 0.035), (0, 0.71))
    obj("Kit_Table_Legs", bm, WOOD, parent=table)
    chairs = []
    for i, (x, y, a) in enumerate(((1.2, -0.75, 0), (1.2, 1.15, 180), (0.0, 0.2, -90), (2.4, 0.2, 90))):
        bm = bmesh.new(); add_box(bm, (-0.2, 0.2), (-0.2, 0.2), (0.41, 0.45))
        for sx in (-0.17, 0.17):
            for sy in (-0.17, 0.17): add_box(bm, (sx - 0.02, sx + 0.02), (sy - 0.02, sy + 0.02), (0, 0.41))
            add_box(bm, (sx - 0.02, sx + 0.02), (-0.2, -0.16), (0.45, 0.9))
        add_box(bm, (-0.2, 0.2), (-0.2, -0.16), (0.68, 0.9))
        c = obj(f"Kit_Chair_{i}", bm, mat("Kit_Chair", "#e76f51", 0, 0.6)); c.location = (x, y, 0); c.rotation_euler = (0, 0, math.radians(a)); chairs.append(c)
    bm = bmesh.new(); add_cyl(bm, (1.2, 0.2, 0.78), 0.2, 0.06, r2=0.26, seg=20); obj("Kit_Fruit_Bowl", bm, WHITE, True)
    bm = bmesh.new()
    for k, (dx, dy) in enumerate(((0, 0), (0.09, 0.04), (-0.08, 0.05), (0.02, -0.09))): add_ball(bm, (1.2 + dx, 0.2 + dy, 0.86), (0.055, 0.055, 0.055), seg=10)
    obj("Kit_Fruit", bm, mat("Kit_Fruit", "#e63946", 0, 0.4), True)
    sun = light("Sun", 'SUN', (2, -3, 8), 0.7, (1.0, 0.96, 0.9), rot=(math.radians(35), 0, math.radians(20)))
    win = light("Kit_Window_Light", 'AREA', (-0.2, 2.5, 2.0), 300, (1.0, 0.97, 0.9), size=2.0, aim=(0.5, -1, 0.5))
    fill = light("Kit_Fill", 'AREA', (0.5, -5, 3.5), 260, (1.0, 0.98, 0.95), size=7, aim=(0.5, 0.5, 1))
    bg = sky(scene, "#dff0ff", "#7fb2f0", 0.9, "Kit_World"); scene.view_settings.exposure = -0.2
    return dict(table=table, chairs=chairs, sun=sun, window_light=win, fill=fill, world_bg=bg)
