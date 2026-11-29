"""Pieces shared by sets: sky, lights, trees, flowers."""
import random
from ..kit import *


def sky(scene, horizon=(1.0, 0.78, 0.62), zenith=(0.25, 0.50, 0.95), strength=1.0, name="Sky"):
    w = bpy.data.worlds.new(name); w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*rgb(horizon), 1)
    rp.color_ramp.elements[1].position = 0.45; rp.color_ramp.elements[1].color = (*rgb(zenith), 1)
    nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength; scene.world = w
    try: scene.view_settings.view_transform = 'Standard'
    except Exception: pass
    return bg


def light(name, kind, location, energy, color=(1, 1, 1), size=3.0, aim=None, rot=None):
    d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = rgb(color)
    if kind == 'AREA': d.size = size
    if kind == 'POINT': d.shadow_soft_size = 0.15
    o = link(bpy.data.objects.new(name, d)); o.location = location
    if rot is not None: o.rotation_euler = rot
    elif kind != 'POINT':
        o.rotation_euler = (Vector(aim or (0, 0, 1)) - Vector(location)).to_track_quat('-Z', 'Y').to_euler()
    return o


def tree(name, x, y, height=3.0, crown=1.1, leaf=None, trunk=None, rnd=random):
    bm = bmesh.new(); add_cyl(bm, (x, y, height * 0.3), 0.13, height * 0.6, r2=0.09, seg=10)
    t = obj(name + "_Trunk", bm, trunk or mat("Tree_Trunk", (0.16, 0.08, 0.03), 0, 0.8), True)
    bm = bmesh.new()
    for _ in range(9):
        add_ball(bm, (x + rnd.uniform(-0.5, 0.5) * crown, y + rnd.uniform(-0.5, 0.5) * crown, height * 0.75 + rnd.uniform(-0.3, 0.5) * crown),
                 (crown * 0.62, crown * 0.62, crown * 0.56), seg=12)
    obj(name + "_Leaves", bm, leaf or mat("Tree_Leaf", (0.07, 0.36, 0.09), 0, 0.7), True, t)
    return t


def flowers(name, spots, height=0.25, colors=("#ff5a8a", "#ffd23a", "#9a5cff", "#ffffff"), rnd=random):
    stems = bmesh.new(); heads = [bmesh.new() for _ in colors]
    for (x, y, z) in spots:
        h = height * rnd.uniform(0.8, 1.2); k = rnd.randrange(len(colors))
        add_cyl(stems, (x, y, z + h / 2), 0.01, h, seg=6)
        for p in range(6):
            a = p * math.pi / 3
            add_ball(heads[k], (x + 0.04 * math.cos(a), y + 0.04 * math.sin(a), z + h), (0.03, 0.03, 0.013), seg=8)
        add_ball(stems, (x, y, z + h + 0.008), (0.022, 0.022, 0.016), seg=8)
    root = empty(name); obj(name + "_Stems", stems, mat("Flower_Stem", (0.1, 0.42, 0.1), 0, 0.6), True, root)
    for k, b in enumerate(heads):
        if len(b.verts): obj(f"{name}_Petals_{k}", b, mat(f"Flower_{k}", colors[k], 0, 0.5), True, root)
        else: b.free()
    return root
