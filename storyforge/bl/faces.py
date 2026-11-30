"""Avatars: turn a face tracked in a photo, a video or the webcam (3D landmarks + a picture) into a mesh on a character's head.

An avatar lives in <repo>/avatars/<id>/ as avatar.json (landmarks, colours) and face.png (the photo, cropped square).
That folder is never committed. The mesh is a triangulated surface through the landmarks with the photo mapped onto it;
the face is straightened in 3D first, and the photo fades into the skin colour at its edge.
"""
import json, os
import bpy, bmesh
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
from .kit import link, rgb

AVATARS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "avatars")


def load(avatar_id):
    d = os.path.join(AVATARS, avatar_id)
    return json.load(open(os.path.join(d, "avatar.json"))), os.path.join(d, "face.png")


def frontal(landmarks):
    """Landmarks in the face's own frame (x right, y down, z away from the camera), whatever way the head was turned."""
    P = [Vector(p) for p in landmarks[:468]]; c = sum(P, Vector()) / len(P)
    ex = (P[454] - P[234]).normalized()
    if ex.x < 0: ex = -ex
    ey = P[152] - P[10]; ey = (ey - ex * ey.dot(ex)).normalized(); ez = ex.cross(ey)
    return [Vector(((p - c).dot(ex), (p - c).dot(ey), (p - c).dot(ez))) for p in P]


def aspect(avatar_id):
    """Width of the face divided by its height, used to shape the head to fit."""
    Q = frontal(load(avatar_id)[0]["landmarks"])
    return (max(q.x for q in Q) - min(q.x for q in Q)) / (max(q.y for q in Q) - min(q.y for q in Q))


def face_mesh(name, avatar_id, head_radius, skin="#d59c7a"):
    """Build the face as an object sized for a head of the given radius, centred where the head's centre is."""
    data, image_path = load(avatar_id); L = data["landmarks"][:468]; h = head_radius; Q = frontal(L)
    ys = [q.y for q in Q]; s = (2 * h * 0.95) / (max(ys) - min(ys))
    pts = [Vector((q.x * s, q.z * s * 0.85, -q.y * s)) for q in Q]
    back = max(p.y for p in pts); mid = (max(p.z for p in pts) + min(p.z for p in pts)) / 2
    for p in pts: p.y += -h * 0.36 - back; p.z += h - 0.02 - mid          # the rim of the face sits just inside the head
    out, _, faces, orig, _, _ = delaunay_2d_cdt([Vector((q.x, q.y)) for q in Q], [], [], 0, 1e-7)
    src = [o[0] for o in orig]; verts = [pts[i] for i in src]
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces]); me.update()
    if me.polygons and sum(p.normal.y for p in me.polygons) > 0: me.flip_normals()
    bm = bmesh.new(); bm.from_mesh(me)
    bad = [f for f in bm.faces if max(e.calc_length() for e in f.edges) > h * 0.5]
    bmesh.ops.delete(bm, geom=bad, context='FACES_ONLY')                      # FACES_ONLY keeps vertex numbering, which the photo mapping relies on
    dist = {}; frontier = [v for v in bm.verts if any(e.is_boundary for e in v.link_edges)]
    for v in frontier: dist[v.index] = 0
    for ring in (1, 2, 3):
        nxt = []
        for v in frontier:
            for e in v.link_edges:
                o = e.other_vert(v)
                if o.index not in dist: dist[o.index] = ring; nxt.append(o)
        frontier = nxt
    bm.to_mesh(me); bm.free(); me.update()
    fade = me.attributes.new("fade", 'FLOAT', 'POINT')
    for i in range(len(me.vertices)): fade.data[i].value = min(1.0, dist.get(i, 3) / 3.0)
    uv = me.uv_layers.new(name="photo")
    for poly in me.polygons:
        for li in poly.loop_indices:
            p = L[src[me.loops[li].vertex_index]]; uv.data[li].uv = (p[0], 1.0 - p[1])
    m = bpy.data.materials.new(name + "_Photo"); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(image_path, check_existing=True); tex.extension = 'EXTEND'
    att = nt.nodes.new("ShaderNodeAttribute"); att.attribute_name = "fade"; mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
    mix.inputs[6].default_value = (*rgb(skin), 1); nt.links.new(att.outputs["Fac"], mix.inputs[0]); nt.links.new(tex.outputs["Color"], mix.inputs[7])
    nt.links.new(mix.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.6
    me.materials.append(m); me.shade_smooth()
    return link(bpy.data.objects.new(name, me)), data
