"""Set: a colourful cookie shop on a small plaza, with a giant rooftop cookie (returned as `spin`)."""
import random
from ..kit import *

# ------------------------------------------------------------ materials


PINK = mat("Wall_Pink", (0.95, 0.45, 0.55), 0, 0.7)
CREAM = mat("Cream", (0.95, 0.86, 0.68), 0, 0.7)
TEAL = mat("Teal", (0.05, 0.55, 0.55), 0, 0.5)
YELLOW = mat("Yellow", (1.0, 0.72, 0.08), 0, 0.5)
WHITE = mat("White", (0.92, 0.92, 0.9), 0, 0.5)
HOTPINK = mat("Awning_Pink", (0.9, 0.12, 0.35), 0, 0.6)
BROWN = mat("Sign_Brown", (0.22, 0.10, 0.04), 0, 0.6)
GLASS = mat("Glass", (0.75, 0.92, 1.0), 0, 0.05, 0, 0.08)
GOLD = mat("Gold", (0.9, 0.6, 0.15), 1, 0.3)
GREEN = mat("Leaf_Green", (0.08, 0.42, 0.10), 0, 0.6)
SOIL = mat("Soil", (0.10, 0.06, 0.03), 0, 0.9)
POT = mat("Terracotta", (0.70, 0.30, 0.15), 0, 0.7)
ROAD = mat("Road", (0.07, 0.07, 0.08), 0, 0.8)
GRASS = mat("Grass", (0.30, 0.62, 0.22), 0, 0.9)
BULB = mat("Bulb", (1.0, 0.75, 0.35), 0, 0.3, 5)
SIGNTXT = mat("Sign_Text", (1.0, 0.86, 0.55), 0, 0.4, 1.2)
CHIP = mat("Choc_Chip", (0.07, 0.03, 0.012), 0, 0.35)
METAL = mat("Metal", (0.75, 0.75, 0.78), 1, 0.3)
FL = [mat("Flower_Pink", (1.0, 0.25, 0.5)), mat("Flower_Yellow", (1.0, 0.8, 0.1)),
      mat("Flower_Purple", (0.5, 0.2, 0.9)), mat("Flower_White", (0.95, 0.95, 0.95)), mat("Flower_Red", (0.9, 0.08, 0.08))]


def _brick(t):
    t.inputs["Color1"].default_value = (0.20, 0.62, 0.62, 1); t.inputs["Color2"].default_value = (0.12, 0.50, 0.52, 1)
    t.inputs["Mortar"].default_value = (0.9, 0.88, 0.8, 1); t.inputs["Scale"].default_value = 3.2
    t.inputs["Mortar Size"].default_value = 0.012
BRICK = tex_mat("Brick_Teal", "ShaderNodeTexBrick", _brick, 0.75)


def _checker(t):
    t.inputs["Color1"].default_value = (0.93, 0.80, 0.66, 1); t.inputs["Color2"].default_value = (0.98, 0.93, 0.85, 1)
    t.inputs["Scale"].default_value = 1.0
TILE = tex_mat("Plaza_Tile", "ShaderNodeTexChecker", _checker, 0.55)


def _floor(t):
    t.inputs["Color1"].default_value = (0.95, 0.95, 0.92, 1); t.inputs["Color2"].default_value = (0.9, 0.35, 0.45, 1)
    t.inputs["Scale"].default_value = 2.0
FLOOR = tex_mat("Shop_Floor", "ShaderNodeTexChecker", _floor, 0.3)


WOOD = wood_mat("Wood", (0.35, 0.17, 0.06), (0.62, 0.36, 0.15))


def cookie_mat():
    m = mat("Cookie_Dough", (1, 1, 1), 0, 0.75); nt = m.node_tree
    n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 9.0; n.inputs["Detail"].default_value = 6.0
    r = nt.nodes.new("ShaderNodeValToRGB")
    r.color_ramp.elements[0].color = (0.50, 0.26, 0.07, 1); r.color_ramp.elements[1].color = (0.86, 0.58, 0.24, 1)
    r.color_ramp.elements[0].position = 0.3; r.color_ramp.elements[1].position = 0.7
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs["Fac"], r.inputs["Fac"]); nt.links.new(r.outputs["Color"], bsdf(m).inputs["Base Color"])
    nt.links.new(n.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], bsdf(m).inputs["Normal"])
    return m
DOUGH = cookie_mat()


# ------------------------------------------------------------ geometry helpers


def make_cookie(name, radius, thick, chips, parent=None):
    """Cookie lying flat in XY, centred on its own origin."""
    bm = bmesh.new()
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=radius, radius2=radius, depth=thick)
    rim = [e for e in bm.edges if all(abs(abs(v.co.z) - thick / 2) < 1e-5 for v in e.verts) and
           all(v.co.xy.length > radius * 0.9 for v in e.verts)]
    bmesh.ops.bevel(bm, geom=rim, offset=thick * 0.42, segments=4, affect='EDGES', profile=0.6)
    for v in bm.verts:
        a = math.atan2(v.co.y, v.co.x); k = 1 + 0.035 * math.sin(a * 5 + 1) + 0.02 * math.sin(a * 11)
        v.co.x *= k; v.co.y *= k
    for f in bm.faces: f.smooth = True
    for i in range(chips):
        side = 1 if i % 2 == 0 else -1
        rr = radius * 0.78 * math.sqrt(random.random()); a = random.random() * 2 * math.pi
        s = radius * random.uniform(0.07, 0.115)
        add_ball(bm, (rr * math.cos(a), rr * math.sin(a), side * thick * 0.47), (s, s, s * 0.55), mi=1, seg=10)
    return obj(name, bm, [DOUGH, CHIP], smooth=True, parent=parent)


def build(scene, seed=7):
    random.seed(seed)
    # ------------------------------------------------------------ ground
    box("Grass", (-40, 40), (-40, 40), (-0.3, -0.12), GRASS)
    box("Road", (-40, 40), (-11, -6.2), (-0.14, -0.08), ROAD)
    box("Plaza", (-7.5, 7.5), (-6, 5), (-0.12, 0.0), TILE)
    for k in range(-7, 8, 2):
        box(f"Road_Dash_{k}", (k * 2.5 - 0.6, k * 2.5 + 0.6), (-8.7, -8.5), (-0.085, -0.075), WHITE)

    # ------------------------------------------------------------ building
    H = 3.8
    shop = empty("Shop")
    box("Shop_Floor", (-2.8, 2.8), (0.0, 3.8), (0.0, 0.02), FLOOR, shop)
    box("Wall_Back", (-3, 3), (3.8, 4.0), (0, H), PINK, shop)
    box("Wall_Left", (-3, -2.8), (0, 3.8), (0, H), PINK, shop)
    box("Wall_Right", (2.8, 3), (0, 3.8), (0, H), PINK, shop)
    box("Wall_Interior", (-2.8, 2.8), (3.76, 3.8), (0, H), CREAM, shop)
    box("Front_Left", (-3, -2.6), (0, 0.2), (0, H), PINK, shop)
    box("Front_Right", (2.3, 3), (0, 0.2), (0, H), PINK, shop)
    box("Front_Mid", (0.6, 1.2), (0, 0.2), (0, 2.4), PINK, shop)
    box("Front_Top", (-2.6, 2.3), (0, 0.2), (2.4, H), PINK, shop)
    box("Front_Brick", (-2.6, 0.6), (-0.03, 0.2), (0, 0.9), BRICK, shop)
    box("Base_Trim", (-3.04, 3.04), (-0.05, 4.04), (0, 0.18), TEAL, shop)
    box("Roof", (-3.25, 3.25), (-0.3, 4.25), (H, H + 0.22), CREAM, shop)
    box("Roof_Cornice", (-3.35, 3.35), (-0.4, 4.35), (H + 0.22, H + 0.32), TEAL, shop)
    # window
    box("Window_Sill", (-2.7, 0.7), (-0.12, 0.85), (0.86, 0.92), CREAM, shop)
    box("Window_Glass", (-2.6, 0.6), (0.08, 0.11), (0.92, 2.4), GLASS, shop)
    bm = bmesh.new()
    for x in (-2.6, -1.0, 0.55): add_box(bm, (x, x + 0.06), (0.04, 0.16), (0.92, 2.4))
    add_box(bm, (-2.6, 0.6), (0.04, 0.16), (2.34, 2.4))
    obj("Window_Frame", bm, WHITE, parent=shop)
    # door
    box("Door", (1.24, 2.26), (0.06, 0.14), (0.0, 2.36), TEAL, shop)
    box("Door_Glass", (1.42, 2.08), (0.04, 0.16), (1.05, 2.15), GLASS, shop)
    bm = bmesh.new(); add_ball(bm, (1.36, 0.0, 1.05), (0.045, 0.045, 0.045)); obj("Door_Knob", bm, GOLD, True, shop)
    box("Door_Step", (1.1, 2.4), (-0.35, 0.0), (0.0, 0.06), CREAM, shop)
    # interior counter + shelves
    box("Counter", (-2.4, 0.3), (1.5, 2.2), (0.02, 1.0), TEAL, shop)
    box("Counter_Top", (-2.5, 0.4), (1.42, 2.28), (1.0, 1.07), WOOD, shop)
    for i, z in enumerate((1.6, 2.3)):
        box(f"Shelf_{i}", (-2.5, 2.5), (3.4, 3.76), (z, z + 0.05), WOOD, shop)
        for j in range(7):
            bm = bmesh.new(); add_cyl(bm, (-2.2 + j * 0.72, 3.58, z + 0.05 + 0.17), 0.13, 0.34, seg=20)
            obj(f"Jar_{i}_{j}", bm, [YELLOW, HOTPINK, TEAL, WHITE, FL[2]][(i + j) % 5], True, shop)

    # awning (striped) + scalloped valance
    aw = empty("Awning", parent=shop); n = 14; x0, x1 = -2.95, 2.95; w = (x1 - x0) / n
    for k in range(n):
        bm = bmesh.new(); a, b = x0 + k * w, x0 + (k + 1) * w
        v = [bm.verts.new(p) for p in ((a, 0.0, 2.92), (b, 0.0, 2.92), (b, -1.35, 2.48), (a, -1.35, 2.48),
                                        (a, 0.0, 2.86), (b, 0.0, 2.86), (b, -1.35, 2.42), (a, -1.35, 2.42))]
        for f in ((0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2), (0, 4, 5, 1)):
            bm.faces.new([v[i] for i in f])
        add_cyl(bm, ((a + b) / 2, -1.35, 2.42), w / 2, 0.05, seg=20, rot=Euler((math.radians(90), 0, 0)))
        obj(f"Awning_Stripe_{k:02d}", bm, HOTPINK if k % 2 == 0 else WHITE, parent=aw)
    bm = bmesh.new()
    for x in (-2.9, 2.9): add_cyl(bm, (x, -1.3, 1.24), 0.035, 2.48, seg=12)
    obj("Awning_Posts", bm, WHITE, True, aw)
    # string lights along the awning edge
    bm = bmesh.new()
    for k in range(25):
        x = -2.9 + k * 5.8 / 24
        add_ball(bm, (x, -1.42, 2.36 - 0.05 * math.sin(k / 24 * math.pi * 6) ** 2), (0.045, 0.045, 0.055), seg=8)
    obj("String_Lights", bm, BULB, True, aw)

    # sign
    box("Sign_Board", (-2.45, 2.45), (-0.12, 0.0), (3.02, 3.70), BROWN, shop)
    box("Sign_Frame", (-2.52, 2.52), (-0.08, 0.0), (2.96, 3.76), GOLD, shop)
    cu = bpy.data.curves.new("Sign_Text", 'FONT'); cu.body = "COOKIE SHOP"; cu.size = 0.50; cu.extrude = 0.035
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.bevel_depth = 0.006
    st = bpy.data.objects.new("Sign_Text", cu); link(st); st.parent = shop
    st.location = (0, -0.15, 3.36); st.rotation_euler = (math.radians(90), 0, 0); cu.materials.append(SIGNTXT)
    cu2 = bpy.data.curves.new("Open_Text", 'FONT'); cu2.body = "OPEN"; cu2.size = 0.16; cu2.extrude = 0.01
    cu2.align_x = 'CENTER'; cu2.align_y = 'CENTER'
    ot = bpy.data.objects.new("Open_Text", cu2); link(ot); ot.parent = shop
    ot.location = (1.75, 0.02, 1.6); ot.rotation_euler = (math.radians(90), 0, 0); cu2.materials.append(SIGNTXT)

    # giant rotating rooftop cookie
    bm = bmesh.new(); add_cyl(bm, (0, 0.9, H + 0.32 + 0.35), 0.08, 0.7, seg=16); add_cyl(bm, (0, 0.9, H + 0.36), 0.4, 0.08, seg=24)
    obj("Cookie_Pole", bm, METAL, True, shop)
    spin = empty("Cookie_Spin", (0, 0.9, H + 0.32 + 0.7 + 1.05))
    big = make_cookie("Giant_Cookie", 1.05, 0.30, 34, spin)
    big.rotation_euler = (math.radians(90), 0, 0)

    # display cookies in the window and on the counter
    disp = empty("Display_Cookies", parent=shop)
    for k in range(6):
        c = make_cookie(f"Window_Cookie_{k}", 0.2, 0.06, 12, disp)
        c.location = (-2.25 + k * 0.52, 0.5, 0.92 + 0.2 * math.cos(math.radians(18)) + 0.02)
        c.rotation_euler = (math.radians(72), 0, math.radians(random.uniform(-12, 12)))
        bm = bmesh.new(); add_box(bm, (-0.12, 0.12), (0.0, 0.04), (0, 0.22))
        s = obj(f"Cookie_Stand_{k}", bm, WHITE, parent=disp); s.location = (-2.25 + k * 0.52, 0.6, 0.92)
    bm = bmesh.new(); add_cyl(bm, (-1.0, 1.85, 1.085), 0.34, 0.03, seg=32); obj("Counter_Plate", bm, WHITE, True, disp)
    for k in range(5):
        c = make_cookie(f"Plate_Cookie_{k}", 0.17, 0.05, 10, disp)
        c.location = (-1.0 + random.uniform(-0.05, 0.05), 1.85 + random.uniform(-0.05, 0.05), 1.125 + k * 0.052)
        c.rotation_euler = (0, 0, random.random() * 6)


    # ------------------------------------------------------------ furniture
    def chair(name, x, y, ang, m):
        bm = bmesh.new()
        add_box(bm, (-0.21, 0.21), (-0.21, 0.21), (0.44, 0.49))
        for sx in (-1, 1):
            for sy in (-1, 1):
                add_box(bm, (sx * 0.19 - 0.02, sx * 0.19 + 0.02), (sy * 0.19 - 0.02, sy * 0.19 + 0.02), (0, 0.44))
            add_box(bm, (sx * 0.19 - 0.02, sx * 0.19 + 0.02), (0.17, 0.21), (0.49, 0.95))
        add_box(bm, (-0.21, 0.21), (0.17, 0.21), (0.72, 0.95)); add_box(bm, (-0.21, 0.21), (0.17, 0.21), (0.57, 0.63))
        o = obj(name, bm, m); o.location = (x, y, 0); o.rotation_euler = (0, 0, ang); return o


    def table(name, x, y, top_mat, umbrella=None):
        root = empty(name, (x, y, 0)); bm = bmesh.new()
        add_cyl(bm, (0, 0, 0.74), 0.58, 0.05, seg=40); obj(name + "_Top", bm, top_mat, True, root)
        bm = bmesh.new(); add_cyl(bm, (0, 0, 0.37), 0.045, 0.72, seg=12); add_cyl(bm, (0, 0, 0.02), 0.3, 0.04, seg=24)
        obj(name + "_Leg", bm, WHITE, True, root)
        if umbrella:
            bm = bmesh.new(); add_cyl(bm, (0, 0, 1.25), 0.03, 2.5, seg=12); obj(name + "_Umbrella_Pole", bm, WHITE, True, root)
            seg = 12
            for k in range(seg):
                bm = bmesh.new(); a0, a1 = 2 * math.pi * k / seg, 2 * math.pi * (k + 1) / seg
                top = bm.verts.new((0, 0, 2.6))
                p0 = bm.verts.new((1.25 * math.cos(a0), 1.25 * math.sin(a0), 2.15)); p1 = bm.verts.new((1.25 * math.cos(a1), 1.25 * math.sin(a1), 2.15))
                q0 = bm.verts.new((1.25 * math.cos(a0), 1.25 * math.sin(a0), 2.03)); q1 = bm.verts.new((1.25 * math.cos(a1), 1.25 * math.sin(a1), 2.03))
                bm.faces.new((top, p0, p1)); bm.faces.new((p0, q0, q1, p1))
                o = obj(f"{name}_Umbrella_{k:02d}", bm, umbrella[k % 2], parent=root)
                sd = o.modifiers.new("Solid", 'SOLIDIFY'); sd.thickness = 0.015
        else:
            bm = bmesh.new(); add_cyl(bm, (0, 0, 0.83), 0.05, 0.13, r2=0.065, seg=16); obj(name + "_Vase", bm, WHITE, True, root)
            flower_batch([(x, y, 0.89)], 0.22, group=name + "_Flower")
        return root


    def flower_batch(spots, height, group="Flowers"):
        stems = bmesh.new(); heads = [bmesh.new() for _ in FL]; centers = bmesh.new()
        for (x, y, z) in spots:
            h = height * random.uniform(0.8, 1.2); lean = Vector((random.uniform(-0.04, 0.04), random.uniform(-0.04, 0.04), 0))
            add_cyl(stems, (x + lean.x / 2, y + lean.y / 2, z + h / 2), 0.011, h, seg=6)
            add_ball(stems, (x + 0.03, y, z + h * 0.45), (0.045, 0.018, 0.012), seg=8)
            add_ball(stems, (x - 0.03, y + 0.01, z + h * 0.6), (0.04, 0.018, 0.012), seg=8)
            c = Vector((x, y, z + h)) + lean; k = random.randrange(len(FL))
            add_ball(centers, c + Vector((0, 0, 0.01)), (0.026, 0.026, 0.02), seg=8)
            for p in range(6):
                a = p * math.pi / 3
                add_ball(heads[k], c + Vector((0.042 * math.cos(a), 0.042 * math.sin(a), 0)), (0.032, 0.032, 0.014), seg=8)
        root = empty(group)
        obj(group + "_Stems", stems, GREEN, True, root); obj(group + "_Centers", centers, YELLOW, True, root)
        for k, b in enumerate(heads):
            if len(b.verts): obj(f"{group}_Petals_{k}", b, FL[k], True, root)
            else: b.free()
        return root


    t1 = table("Table_1", -2.6, -3.1, WOOD, umbrella=(YELLOW, WHITE))
    chair("Chair_1A", -3.55, -3.1, math.radians(90), TEAL); chair("Chair_1B", -1.65, -3.1, math.radians(-90), TEAL)
    chair("Chair_1C", -2.6, -4.05, math.radians(180), TEAL)
    t2 = table("Table_2", 2.3, -3.5, WOOD)
    chair("Chair_2A", 1.4, -3.2, math.radians(105), YELLOW); chair("Chair_2B", 3.2, -3.8, math.radians(-75), YELLOW)
    for k, (x, y) in enumerate(((-2.6, -3.1), (2.5, -3.35))):
        bm = bmesh.new(); add_cyl(bm, (x + 0.25, y - 0.18, 0.775), 0.14, 0.015, seg=24); obj(f"Table_Plate_{k}", bm, WHITE, True)
        c = make_cookie(f"Table_Cookie_{k}", 0.1, 0.035, 8); c.location = (x + 0.25, y - 0.18, 0.80)

    # planters under the window, pots by the door, corner bushes
    box("Planter_Window", (-2.55, 0.55), (-0.42, -0.1), (0.0, 0.34), WOOD)
    box("Planter_Soil", (-2.5, 0.5), (-0.38, -0.14), (0.3, 0.35), SOIL)
    flower_batch([(-2.4 + i * 0.2 + random.uniform(-0.04, 0.04), -0.26 + random.uniform(-0.07, 0.07), 0.35) for i in range(15)],
                 0.32, "Window_Flowers")
    for k, x in enumerate((0.92, 2.6)):
        bm = bmesh.new(); add_cyl(bm, (x, -0.32, 0.2), 0.17, 0.4, r2=0.24, seg=20); obj(f"Door_Pot_{k}", bm, POT, True)
        bm = bmesh.new()
        for _ in range(9):
            add_ball(bm, (x + random.uniform(-0.12, 0.12), -0.32 + random.uniform(-0.12, 0.12), 0.55 + random.uniform(0, 0.28)),
                     (0.16, 0.16, 0.15), seg=10)
        obj(f"Door_Bush_{k}", bm, GREEN, True)
        flower_batch([(x + random.uniform(-0.2, 0.2), -0.32 + random.uniform(-0.2, 0.12), 0.62) for _ in range(6)], 0.24, f"Door_Flowers_{k}")
    for k, (x, y) in enumerate(((-5.6, 0.8), (5.6, 0.8), (-6.2, -4.6), (6.3, -4.4))):
        bm = bmesh.new(); add_cyl(bm, (x, y, 0.3), 0.3, 0.6, r2=0.42, seg=20); obj(f"Plaza_Pot_{k}", bm, POT, True)
        bm = bmesh.new(); add_cyl(bm, (x, y, 1.1), 0.05, 1.1, seg=8); obj(f"Tree_Trunk_{k}", bm, BROWN, True)
        bm = bmesh.new()
        for _ in range(10):
            add_ball(bm, (x + random.uniform(-0.3, 0.3), y + random.uniform(-0.3, 0.3), 1.9 + random.uniform(-0.25, 0.35)), (0.42, 0.42, 0.4), seg=12)
        obj(f"Tree_Leaves_{k}", bm, GREEN, True)

    # ------------------------------------------------------------ lighting + world
    def light(name, kind, loc, energy, color, size=None, rot=None):
        d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
        if size and kind == 'AREA': d.size = size
        if kind == 'POINT': d.shadow_soft_size = 0.15
        o = bpy.data.objects.new(name, d); link(o); o.location = loc
        if rot: o.rotation_euler = rot
        return o
    sun = light("Sun", 'SUN', (6, -8, 10), 1.5, (1.0, 0.86, 0.70), rot=(math.radians(58), 0, math.radians(38)))
    sun.data.angle = math.radians(3)
    light("Shop_Light_1", 'POINT', (-1.4, 1.6, 3.2), 450, (1.0, 0.78, 0.5))
    light("Shop_Light_2", 'POINT', (1.6, 1.8, 3.2), 350, (1.0, 0.78, 0.5))
    light("Window_Glow", 'AREA', (-1.0, 0.5, 2.3), 120, (1.0, 0.8, 0.55), size=2.5)
    light("Awning_Glow", 'POINT', (0, -1.3, 2.2), 160, (1.0, 0.75, 0.45))
    light("Cookie_Spot", 'POINT', (0, -2.2, 6.4), 500, (1.0, 0.9, 0.75))


    # world: sunset gradient sky
    w = bpy.data.worlds.new("CS_Sky"); w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (1.0, 0.62, 0.42, 1)
    rp.color_ramp.elements[1].position = 0.45; rp.color_ramp.elements[1].color = (0.16, 0.42, 0.95, 1)
    nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 0.7
    scene.world = w
    light_energy = {"Shop_Light_1": 260, "Shop_Light_2": 200, "Window_Glow": 60, "Awning_Glow": 70, "Cookie_Spot": 220}
    for n, e in light_energy.items(): get(n).data.energy = e
    try: scene.view_settings.view_transform = 'Standard'
    except Exception: pass
    scene.view_settings.exposure = -0.35
    return dict(shop=shop, spin=spin, sun=sun, world_bg=bg, light_energy=light_energy)
