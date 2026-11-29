"""Set: an empty stage - coloured floor, soft sky and three-point lighting. A blank canvas for a new story."""
from ..kit import *


def build(scene, floor=(0.75, 0.80, 0.90), horizon=(1.0, 0.78, 0.62), sky=(0.25, 0.50, 0.95), size=40):
    bm = bmesh.new(); add_box(bm, (-size, size), (-size, size), (-0.2, 0.0))
    ground = obj("Stage_Floor", bm, mat("Stage_Floor", floor, 0, 0.7))

    def light(name, kind, location, energy, color, size_=4.0):
        d = bpy.data.lights.new(name, kind); d.energy = energy; d.color = color
        if kind == 'AREA': d.size = size_
        o = link(bpy.data.objects.new(name, d)); o.location = location
        dirv = Vector((0, 0, 1.0)) - Vector(location); o.rotation_euler = dirv.to_track_quat('-Z', 'Y').to_euler()
        return o
    sun = light("Sun", 'SUN', (5, -7, 9), 1.0, (1.0, 0.92, 0.82))
    key = light("Key_Light", 'AREA', (3, -5, 5), 250, (1.0, 0.95, 0.9))
    rim = light("Rim_Light", 'AREA', (-4, 4, 4), 300, (0.6, 0.75, 1.0))
    w = bpy.data.worlds.new("Stage_Sky"); w.use_nodes = True; nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*horizon, 1)
    rp.color_ramp.elements[1].position = 0.45; rp.color_ramp.elements[1].color = (*sky, 1)
    nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bg.inputs["Color"])
    scene.world = w
    try: scene.view_settings.view_transform = 'Standard'
    except Exception: pass
    return dict(ground=ground, sun=sun, key=key, rim=rim, world_bg=bg)
