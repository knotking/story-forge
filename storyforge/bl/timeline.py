"""Tech timeline: a technology-history film staged as a hardware museum on an infinite floor ("genre": "timeline" in story.json).

A story's scene.py makes one `Timeline`, stands exhibits along it (the rail runs along +X, the camera side is -Y), says where the one
camera stops and what is labelled, and ends with `build()`:

    tl = timeline.Timeline(story)
    ex = tl.exhibit("disk", x=7, color=timeline.ERA[1], year="1956", plinth=(2.2, 1.4, 0.4))
    box("Case", (-0.5, 0.5), (-0.3, 0.3), (0, 0.4), some_material, parent=ex.root)     # local metres, z = 0 is the plinth's top
    ex.reveal("n2-0.4")
    tl.stop("n2", "n2.end", ex, dist=6, yaw=18, pitch=12)                              # the camera eases to a near-stop here
    tl.label("Platters", part, tl.word("n2", "disks"), "n2.end", at=(0.2, 0.2))
    tl.build()                                                                          # always last

Every time is a number of seconds or a time expression ("n2+0.5", "n2.end-1", "end-3"), so the film follows the narration.
What is in here: the world (gradient sky, dark reflective hex floor, era rulers and LED strips, product lighting), exhibits on plinths with
year number plates, reveals in a light column (and dissolves), the one speed-ramped camera, exploded views, labels with leader lines that
are laid out in screen space (always facing the camera, always inside the frame), stat plates, helper shapes and copies for scale.
"""
import json, math, random

from .kit import *
from . import kit

SKY_LOW = "#a8cce0"; SKY_HIGH = "#7fb3d5"; FLOOR = "#2a2e33"
ERA = ("#ffab2e", "#17cdb4", "#ff5c4d", "#86d63f", "#b57bff", "#2fbcff", "#ff6fb5", "#ffd93d")      # one colour per era, in order
LABEL_DIST = 0.5            # labels live this far in front of the lens, so nothing in the world can hide them
MARGIN = 0.035              # and never come closer than this (a fraction of the frame) to its edge
DATA = "sf_timeline_labels"


def smooth(s):
    s = max(0.0, min(1.0, s))
    return s * s * s * (s * (s * 6 - 15) + 10)          # starts and ends with no speed and no jerk: the speed ramp


def _lerp(a, b, s):
    return a + (b - a) * s


def glow(name, color, strength=1.0):
    """A material that shows exactly its colour, lit by nothing (labels, LED strips, number plates)."""
    m = bpy.data.materials.get("CS_" + name) or bpy.data.materials.new("CS_" + name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Color"].default_value = (*rgb(color), 1); e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs["Emission"], out.inputs["Surface"])
    return m


def _fading(m, near=22.0, far=95.0):
    """Make a floor material melt into the sky's horizon colour with distance, so the floor has no edge and no hard horizon."""
    nt = m.node_tree; out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"); src = out.inputs["Surface"].links[0].from_socket
    cam = nt.nodes.new("ShaderNodeCameraData"); rng = nt.nodes.new("ShaderNodeMapRange"); rng.interpolation_type = 'SMOOTHSTEP'
    rng.inputs["From Min"].default_value = near; rng.inputs["From Max"].default_value = far
    sky = nt.nodes.new("ShaderNodeEmission"); sky.inputs["Color"].default_value = (*rgb(SKY_LOW), 1)
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(cam.outputs["View Distance"], rng.inputs["Value"]); nt.links.new(rng.outputs["Result"], mix.inputs["Fac"])
    nt.links.new(src, mix.inputs[1]); nt.links.new(sky.outputs["Emission"], mix.inputs[2]); nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    return m


def _no_shadow(o):
    try: o.visible_shadow = False
    except Exception: pass


def _show(o, frame, visible):
    o.hide_render = not visible; o.hide_viewport = not visible
    o.keyframe_insert("hide_render", frame=frame); o.keyframe_insert("hide_viewport", frame=frame)


def _hidden_at_first(o):
    if not (o.animation_data and o.animation_data.action): return False
    return any(c.data_path == "hide_render" and c.evaluate(1) > 0.5 for c in fcurves(o))


# ---------------------------------------------------------------- shapes

def slab(name, x, y, z, m, parent=None, bevel=0.03):
    """A box with softened edges: the basic piece of every device."""
    bm = bmesh.new(); add_box(bm, x, y, z)                   # (not kit.rbox: its bevel leaves notched corners in Blender 5)
    r = bmesh.ops.bevel(bm, geom=list(bm.verts) + list(bm.edges), offset=min(bevel, (x[1] - x[0]) * 0.45, (y[1] - y[0]) * 0.45, (z[1] - z[0]) * 0.45), segments=3, profile=0.5, affect='EDGES')
    for f in r["faces"]: f.smooth = True
    return obj(name, bm, m, parent=parent)


def ring(name, outer, inner, z0, z1, m, parent=None, seg=96, loc_=(0, 0, 0)):
    """A flat disc with a hole (inner=0: a plain disc), lying in X-Y from z0 to z1."""
    bm = bmesh.new()
    if inner <= 0:
        add_cyl(bm, (0, 0, (z0 + z1) / 2), outer, z1 - z0, seg=seg)
        for f in bm.faces: f.smooth = abs(f.normal.z) < 0.5
    else:
        rings = []
        for r, z in ((outer, z0), (outer, z1), (inner, z1), (inner, z0)):
            rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
        for k in range(4):
            a, b = rings[k], rings[(k + 1) % 4]
            for i in range(seg): bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = obj(name, bm, m, parent=parent); o.location = loc_
    return o


def prism(name, points, z0, z1, m, parent=None, bevel=0.0):
    """Extrude an outline [(x, y), ...] (counter-clockwise) from z0 to z1: cards, jackets, notched shapes."""
    bm = bmesh.new()
    face = bm.faces.new([bm.verts.new((x, y, z0)) for x, y in points])
    ext = bmesh.ops.extrude_face_region(bm, geom=[face])
    bmesh.ops.translate(bm, verts=[v for v in ext["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES')
    return obj(name, bm, m, parent=parent)


def picture_mat(name, image_path, rough=0.5):
    """A material painted with a picture the person supplied (never a downloaded one without its licence written down)."""
    m = mat(name, (1, 1, 1), 0, rough); nt = m.node_tree; t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(image_path); t.extension = 'EXTEND'
    nt.links.new(t.outputs["Color"], bsdf(m).inputs["Base Color"]); t.image.pack()
    return m


def picture_slab(name, w, h, d, side, image_path, parent=None):
    """Textured extrusion: a real box, w wide, d deep and h tall, with the picture on its front face (-Y) - never a flat billboard."""
    root = empty(name, parent=parent)
    slab(name + "_Body", (-w / 2, w / 2), (-d / 2, d / 2), (0, h), side, root, bevel=min(w, h, d) * 0.08)
    bm = bmesh.new(); y = -d / 2 - 0.001; i = min(w, h) * 0.02
    verts = [bm.verts.new(p) for p in ((-w / 2 + i, y, i), (w / 2 - i, y, i), (w / 2 - i, y, h - i), (-w / 2 + i, y, h - i))]
    f = bm.faces.new(verts); uv = bm.loops.layers.uv.new()
    for loop, c in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): loop[uv].uv = c
    obj(name + "_Face", bm, picture_mat(name + "_Picture", image_path), parent=root)
    return root


def text(name, body, size, m, loc_=(0, 0, 0), parent=None, extrude=0.0, align="CENTER", upright=True, bold=0.0):
    """Lettering in Blender's own font. upright=True stands it up facing the camera side (-Y); False lays it flat in X-Y."""
    cu = bpy.data.curves.new(name, 'FONT'); cu.body = body; cu.size = size; cu.align_x = align; cu.align_y = 'CENTER'; cu.extrude = extrude; cu.offset = bold * size
    cu.materials.append(m)
    o = bpy.data.objects.new(name, cu); link(o); o.location = loc_
    if upright: o.rotation_euler = (math.radians(90), 0, 0)
    if parent: o.parent = parent
    return o


def person(name, x, y, height=1.7, m=None, parent=None):
    """A plain grey mannequin to judge sizes against."""
    m = m or mat("Mannequin", "#c9ced6", 0, 0.7); root = empty(name, (x, y, 0), parent); k = height / 1.7
    bm = bmesh.new()
    for sx in (-0.1, 0.1): add_cyl(bm, (sx * k, 0, 0.42 * k), 0.075 * k, 0.84 * k, r2=0.09 * k, seg=16)
    add_cyl(bm, (0, 0, 1.13 * k), 0.17 * k, 0.6 * k, r2=0.21 * k, seg=20)
    for sx in (-0.27, 0.27): add_cyl(bm, (sx * k, 0, 1.08 * k), 0.05 * k, 0.66 * k, seg=12)
    add_ball(bm, (0, 0, 1.58 * k), (0.12 * k, 0.12 * k, 0.13 * k), seg=20)
    obj(name + "_Body", bm, m, True, root)
    return root


def copies(name, proto, places, parent=None):
    """Many of one thing sharing one mesh (cheap): `proto` is a mesh object, `places` a list of (x, y, z). Returns the copies."""
    out = []
    for i, p in enumerate(places):
        o = bpy.data.objects.new(f"{name}_{i:04d}", proto.data); link(o); o.location = p
        if parent: o.parent = parent
        out.append(o)
    return out


def join(name, objects, parent=None):
    """Weld several mesh objects (placed directly in their shared parent) into one mesh, ready for `copies`."""
    bm = bmesh.new(); mats = []
    for o in objects:
        me = o.data.copy(); me.transform(o.matrix_basis)
        slot = []
        for m in me.materials:
            if m not in mats: mats.append(m)
            slot.append(mats.index(m))
        for p in me.polygons: p.material_index = slot[p.material_index] if slot else 0
        bm.from_mesh(me); bpy.data.meshes.remove(me)
    for o in objects: bpy.data.objects.remove(o, do_unlink=True)
    return obj(name, bm, mats, parent=parent)


# ---------------------------------------------------------------- the museum

class Exhibit:
    """One thing on the timeline. Build it as children of `root`: local metres, z = 0 on the plinth's top, front toward -Y."""

    def __init__(self, tl, key, x, color, plinth):
        self.tl = tl; self.key = key; self.x = x; self.color = color; self.top = plinth[2]; self.plinth = plinth
        self.base = empty(f"Ex_{key}", (x, 0, plinth[2])); self.root = empty(f"Ex_{key}_Things", parent=self.base)
        self.shows = []

    def point(self, local=(0, 0, 0)):
        """A world position from one local to this exhibit."""
        return (self.x + local[0], local[1], self.top + local[2])

    def marker(self, name, local, parent=None):
        """An invisible point to hang a label on."""
        return empty(f"{self.key}_{name}", local, parent or self.root)

    def reveal(self, when, seconds=1.2, column=True):
        """Rise out of the plinth in a glowing column with upward streaks. Before this it is not there."""
        self.shows.append((self.tl.at(when), seconds, True, column)); return self

    def dissolve(self, when, seconds=1.0, column=True):
        """Leave the way it came."""
        self.shows.append((self.tl.at(when), seconds, False, column)); return self


class Timeline:
    def __init__(self, story, lens=42, motion_blur=True):
        self.story = story; self.scene = story.scene; self.lens = lens; self.exhibits = []; self.stops = []; self.labels = []; self.moves = []
        sc = self.scene
        try: sc.view_settings.view_transform = 'Standard'
        except Exception: pass
        try: sc.eevee.use_raytracing = True                    # reflections in the dark floor
        except Exception: pass
        if motion_blur:
            try: sc.render.use_motion_blur = True; sc.render.motion_blur_shutter = 0.35
            except Exception: pass
        self._sky(); self._floor(); self._lights()

    # ---- time

    def at(self, when):
        return self.story.at(when)

    def word(self, line_id, word, nth=1, early=0.1):
        """About when a word is said in a line (judged from its place in the sentence; good to a fraction of a second)."""
        said = next(m["text"] for m in self.story.lines if m["id"] == line_id).lower(); i = -1
        for _ in range(nth):
            i = said.find(word.lower(), i + 1)
            if i < 0: raise ValueError(f"line {line_id!r} does not say {word!r}" + (f" {nth} times" if nth > 1 else ""))
        return max(0.0, self.story.T[line_id] + self.story.D[line_id] * i / max(1, len(said)) - early)

    # ---- the world

    def _sky(self):
        w = bpy.data.worlds.new("Timeline_Sky"); w.use_nodes = True; nt = w.node_tree
        bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
        tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); rp = nt.nodes.new("ShaderNodeValToRGB")
        rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[0].color = (*rgb(SKY_LOW), 1)
        rp.color_ramp.elements[1].position = 0.4; rp.color_ramp.elements[1].color = (*rgb(SKY_HIGH), 1)
        nt.links.new(tc.outputs["Generated"], sp.inputs[0]); nt.links.new(sp.outputs[2], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], bg.inputs["Color"])
        self.scene.world = w

    def _floor(self, x0=-90.0, x1=150.0, y0=-60.0, y1=420.0):
        bm = bmesh.new(); add_box(bm, (x0, x1), (y0, y1), (-0.2, 0.0))
        obj("Timeline_Floor", bm, _fading(mat("Timeline_Floor", FLOOR, 0.25, 0.28)))
        # the hex tiling: thin lines just above the floor, over the part the camera comes near
        line = _fading(glow("Timeline_Hex", "#4a535d"))
        R = 0.7; w = math.sqrt(3) * R; bm = bmesh.new(); t = 0.007; z = 0.002
        rows = int((70 + 14) / (1.5 * R)); cols = int(140 / w)
        for r in range(rows):
            cy = -14 + r * 1.5 * R
            for c in range(cols):
                cx = -45 + c * w + (w / 2 if r % 2 else 0)
                pts = [(cx + R * math.sin(math.pi / 3 * k), cy + R * math.cos(math.pi / 3 * k)) for k in range(6)]
                for k in (0, 1, 2):                              # three sides of each hexagon: its neighbours draw the rest
                    (ax, ay), (bx, by) = pts[k], pts[k + 1]; L = math.hypot(bx - ax, by - ay); nx, ny = -(by - ay) / L * t, (bx - ax) / L * t
                    bm.faces.new([bm.verts.new(p) for p in ((ax - nx, ay - ny, z), (bx - nx, by - ny, z), (bx + nx, by + ny, z), (ax + nx, ay + ny, z))])
        o = obj("Timeline_Hex", bm, line); _no_shadow(o)

    def _lights(self):
        def sun(name, direction, energy, color, angle, shadows=True):
            d = bpy.data.lights.new(name, 'SUN'); d.energy = energy; d.color = rgb(color); d.angle = math.radians(angle)
            o = link(bpy.data.objects.new(name, d)); o.rotation_euler = Vector(direction).to_track_quat('-Z', 'Y').to_euler()
            if not shadows: d.use_shadow = False
        sun("Soft_Key", (0.45, 0.75, -0.8), 2.1, "#fff4e6", 35)
        sun("Broad_Fill", (-0.8, 0.5, -0.35), 0.7, "#dbe8ff", 60, False)
        sun("Back_Rim", (-0.2, -0.8, -0.5), 0.8, "#cfe4ff", 20, False)

    def exhibit(self, key, x, color, year=None, plinth=(2.2, 1.4, 0.45), caption=None):
        """Stand a plinth at x on the timeline, with an LED strip in the era's colour and the year as a number plate in front."""
        ex = Exhibit(self, key, x, color, plinth); w, d, h = plinth
        slab(f"{key}_Plinth", (-w / 2, w / 2), (-d / 2, d / 2), (-h, 0), mat("Plinth", "#3b424b", 0.3, 0.35), ex.base, bevel=0.04)
        led = glow(f"Led_{color}", color, 2.2); g = 0.015
        for i, (ax, ay) in enumerate((((-w / 2 - 0.05, w / 2 + 0.05), (-d / 2 - 0.07, -d / 2 - 0.04)), ((-w / 2 - 0.05, w / 2 + 0.05), (d / 2 + 0.04, d / 2 + 0.07)),
                                      ((-w / 2 - 0.07, -w / 2 - 0.04), (-d / 2 - 0.05, d / 2 + 0.05)), ((w / 2 + 0.04, w / 2 + 0.07), (-d / 2 - 0.05, d / 2 + 0.05)))):
            box(f"{key}_Led_{i}", ax, ay, (-h + 0.005, -h + 0.005 + g * 2), led, ex.base)
        box(f"{key}_Led_Top", (-w / 2 + 0.06, w / 2 - 0.06), (-d / 2 - 0.006, -d / 2 + 0.004), (-0.075, -0.05), led, ex.base)
        if year:
            text(f"{key}_Year", str(year), 0.28, glow(f"Year_{color}", color, 1.0), (x, -d / 2 - 0.5, 0.16), extrude=0.012)
        if caption:
            text(f"{key}_Caption", caption, 0.1, glow("Caption", "#e8eef4"), (x, -d / 2 - 0.42, 0.52 if year else 0.2), extrude=0.008)
        self.exhibits.append(ex)
        return ex

    def scale_up(self, thing, start, seconds=0.6):
        """Pop something into being at a time (a part of an exhibit that arrives on its word)."""
        t = self.at(start); f = max(2, F(t))
        for o in [thing] + list(thing.children_recursive):
            _show(o, 1, False); _show(o, f, True)
        full = tuple(thing.scale); scl(thing, t, (full[0] * 0.01, full[1] * 0.01, full[2] * 0.01)); scl(thing, t + seconds, full)

    def move(self, thing, start, seconds, to=None, turn=None):
        """Ease an object from where it is to a new place (local to its parent) and/or rotation (degrees)."""
        t = self.at(start)
        if to is not None:
            loc(thing, t, tuple(thing.location)); thing.location = to; thing.keyframe_insert("location", frame=F(t + seconds))
        if turn is not None:
            thing.keyframe_insert("rotation_euler", frame=F(t)); thing.rotation_euler = tuple(math.radians(a) for a in turn); thing.keyframe_insert("rotation_euler", frame=F(t + seconds))

    def explode(self, parts, offsets, start, seconds=1.1, stagger=0.15, back=None):
        """Exploded view: each part travels by its own offset along the assembly axis, one after another, never all at once.
        `back` (a time) puts it together again in the opposite order."""
        t = self.at(start); rests = [Vector(p.location) for p in parts]
        for i, (p, rest, off) in enumerate(zip(parts, rests, offsets)):
            a = t + i * stagger; loc(p, a, rest); loc(p, a + seconds, rest + Vector(off))
            if back is not None:
                b = self.at(back) + (len(parts) - 1 - i) * stagger * 0.6; loc(p, b, rest + Vector(off)); loc(p, b + seconds * 0.8, rest)

    # ---- the one camera

    def stop(self, start, end, target, dist=6.0, yaw=16.0, pitch=12.0, push=0.04, drift=3.0):
        """The camera eases in to arrive at `start`, all but stands still until `end`, then eases away to the next stop.

        target: an Exhibit (a little above its plinth, which keeps the year plate in the picture) or a world (x, y, z). dist in metres; yaw turns the view
        toward +X (the camera stands left of the target); pitch looks down; push creeps closer and drift turns a little during the hold."""
        tgt = target.point((0, 0, 0.32)) if isinstance(target, Exhibit) else tuple(target)
        a, b = self.at(start), self.at(end)
        self.stops.append(dict(t0=a, t1=max(b, a + 0.2), tgt=Vector(tgt), dist=dist, yaw=yaw, pitch=pitch, push=push, drift=drift))

    def _pose(self, s, tau):
        return (s["tgt"], s["dist"] * (1 - s["push"] * tau), s["yaw"] + s["drift"] * (tau - 0.5), s["pitch"])

    def camera_at(self, t):
        """(camera position, target position) at a time."""
        st = self.stops
        if t <= st[0]["t1"]:
            pose = self._pose(st[0], max(0.0, min(1.0, (t - st[0]["t0"]) / (st[0]["t1"] - st[0]["t0"]))))
        else:
            i = max(i for i, s in enumerate(st) if s["t1"] < t); a = st[i]
            if i + 1 >= len(st): pose = self._pose(a, 1.0)
            else:
                b = st[i + 1]
                if t >= b["t0"]: pose = self._pose(b, min(1.0, (t - b["t0"]) / (b["t1"] - b["t0"])))
                else:
                    u = (t - a["t1"]) / (b["t0"] - a["t1"]); e = smooth(u); p, q = self._pose(a, 1.0), self._pose(b, 0.0)
                    far = max(0.0, abs(q[0].x - p[0].x) - 7.0); arc = math.sin(math.pi * e)          # a long trip lifts and pulls back
                    pose = (p[0].lerp(q[0], e), _lerp(p[1], q[1], e) + arc * min(7.0, far * 0.3), _lerp(p[2], q[2], e), _lerp(p[3], q[3], e) + arc * min(9.0, far * 0.4))
        tgt, dist, yaw, pitch = pose; y = math.radians(yaw); p = math.radians(pitch)
        return tgt + Vector((-math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p))) * dist, tgt

    def _bake_camera(self):
        if not self.stops: raise ValueError("a timeline needs at least one camera stop: tl.stop(...)")
        self.stops.sort(key=lambda s: s["t0"])
        for a, b in zip(self.stops, self.stops[1:]):                 # leave the camera time to travel
            a["t1"] = max(a["t0"] + 0.2, min(a["t1"], b["t0"] - 0.6)); b["t0"] = max(b["t0"], a["t1"] + 0.5); b["t1"] = max(b["t1"], b["t0"] + 0.2)
        cd = bpy.data.cameras.new("Cam_Rail"); cd.lens = self.lens; cd.clip_end = 900
        cam = link(bpy.data.objects.new("Cam_Rail", cd)); self.scene.camera = cam; last = F(self.story.END); prev = None
        for f in range(1, last + 1):
            pos, tgt = self.camera_at((f - 1) / self.story.fps)
            e = (tgt - pos).to_track_quat('-Z', 'Y').to_euler('XYZ', prev) if prev else (tgt - pos).to_track_quat('-Z', 'Y').to_euler()
            prev = e; cam.location = pos; cam.rotation_euler = e; cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
        # a marker where each leg of the one move begins: previs and the subtitles treat each as a shot
        for i, s in enumerate(self.stops):
            mk = self.scene.timeline_markers.new(f"Stop_{i + 1:02d}", frame=1 if i == 0 else F(self.stops[i - 1]["t1"])); mk.camera = cam
        return cam

    # ---- reveals

    def _apply_reveals(self):
        rnd = random.Random(5)
        for ex in self.exhibits:
            if not ex.shows: continue
            things = list(ex.root.children_recursive); shows = sorted(ex.shows)
            own = {o for o in things if _hidden_at_first(o)}             # these arrive on their own word (scale_up): left to it
            if shows[0][2]:
                for o in things:
                    if o not in own: _show(o, 1, False)
            rest = tuple(ex.root.location)
            for t, dur, arriving, column in shows:
                a, b = F(t), F(t + dur)
                for o in things:
                    if arriving and o in own: continue
                    if arriving: _show(o, max(2, a), True)
                    else: _show(o, b, False)
                low = (rest[0], rest[1], rest[2] - 0.55); small = 0.82
                for sec, pos, s in ((t, low, small), (t + dur, rest, 1.0)) if arriving else ((t, rest, 1.0), (t + dur, low, small)):
                    loc(ex.root, sec, pos); scl(ex.root, sec, s)
                if column: self._column(ex, t, dur, rnd)

    def _column(self, ex, t, dur, rnd):
        w, d, _ = ex.plinth; r = min(w, d * 1.35) * 0.5; name = f"{ex.key}_Column_{F(t)}"
        m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); fall = nt.nodes.new("ShaderNodeMapRange")
        fall.inputs["From Min"].default_value = 0.0; fall.inputs["From Max"].default_value = 2.6; fall.inputs["To Min"].default_value = 1.0; fall.inputs["To Max"].default_value = 0.0
        amount = nt.nodes.new("ShaderNodeMath"); amount.operation = 'MULTIPLY'
        clear = nt.nodes.new("ShaderNodeBsdfTransparent"); lit = nt.nodes.new("ShaderNodeEmission"); lit.inputs["Color"].default_value = (*rgb(ex.color), 1); lit.inputs["Strength"].default_value = 1.6
        mix = nt.nodes.new("ShaderNodeMixShader"); out = nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(tc.outputs["Object"], sp.inputs[0]); nt.links.new(sp.outputs[2], fall.inputs["Value"]); nt.links.new(fall.outputs["Result"], amount.inputs[0])
        nt.links.new(amount.outputs[0], mix.inputs["Fac"]); nt.links.new(clear.outputs[0], mix.inputs[1]); nt.links.new(lit.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs["Surface"])
        m.surface_render_method = 'BLENDED'
        for sec, v in ((t - 0.35, 0.0), (t + 0.1, 0.42), (t + dur * 0.8, 0.34), (t + dur + 0.5, 0.0)):
            amount.inputs[1].default_value = v; amount.inputs[1].keyframe_insert("default_value", frame=max(1, F(sec)))
        bm = bmesh.new(); res = bmesh.ops.create_cone(bm, cap_ends=False, segments=64, radius1=r, radius2=r, depth=2.6, matrix=Matrix.Translation((0, 0, 1.3)))
        col = obj(name, bm, m, parent=ex.base); _no_shadow(col)
        bm = bmesh.new()
        for _ in range(46):
            a = rnd.uniform(0, 2 * math.pi); k = rnd.uniform(0.55, 1.02) * r; z = rnd.uniform(0, 1.9); L = rnd.uniform(0.08, 0.35)
            add_box(bm, (k * math.cos(a) - 0.006, k * math.cos(a) + 0.006), (k * math.sin(a) - 0.006, k * math.sin(a) + 0.006), (z, z + L))
        streaks = obj(name + "_Streaks", bm, glow(f"Streak_{ex.color}", ex.color, 3.0), parent=ex.base); _no_shadow(streaks)
        loc(streaks, t - 0.2, (0, 0, -0.7)); loc(streaks, t + dur + 0.4, (0, 0, 1.4))
        for o in (col, streaks):
            _show(o, 1, False); _show(o, max(2, F(t - 0.25)), True); _show(o, F(t + dur + 0.45), False)

    # ---- rulers

    def _rulers(self):
        ex = sorted(self.exhibits, key=lambda e: e.x)
        if not ex: return
        for i, e in enumerate(ex):
            x0 = (ex[i - 1].x + e.x) / 2 if i else e.x - 6.0; x1 = (e.x + ex[i + 1].x) / 2 if i + 1 < len(ex) else e.x + 6.0
            led = glow(f"Ruler_{e.color}", e.color, 1.7); bm = bmesh.new()
            for y in (-1.95, 1.7): add_box(bm, (x0 + 0.04, x1 - 0.04), (y - 0.018, y + 0.018), (0.004, 0.016))
            k = math.ceil(x0 * 2) / 2
            while k < x1:                                            # ruler ticks
                add_box(bm, (k - 0.008, k + 0.008), (-1.93, -1.82 if abs(k % 2) < 0.1 else -1.87), (0.004, 0.012)); k += 0.5
            _no_shadow(obj(f"Ruler_{e.key}", bm, led))

    # ---- labels

    def label(self, title, anchor, on, off, at=(0.18, 0.16), sub=None, color=None):
        """A plate with a thin leader line to a part. anchor: an object (or marker) in the scene, or a world (x, y, z). on/off: when it
        fades in (use tl.word) and out. at: where the plate sits from the part, as fractions of the frame (right, up); it is kept inside the frame."""
        if not isinstance(anchor, bpy.types.Object): anchor = empty("Label_Anchor", tuple(anchor))
        color = color or self._color_near(anchor)
        self.labels.append(dict(title=title, sub=sub or "", anchor=anchor.name, on=self.at(on), off=self.at(off), at=list(at), color=color, big=False))

    def stat(self, title, on, off, at=(0.0, 0.32), sub=None, color="#ffffff"):
        """A large plate fixed in the frame, for a figure worth stopping on. at: its place from the frame's centre (right, up)."""
        self.labels.append(dict(title=title, sub=sub or "", anchor="", on=self.at(on), off=self.at(off), at=list(at), color=color, big=True))

    def _color_near(self, anchor):
        o = anchor
        while o:
            for e in self.exhibits:
                if o == e.root or o == e.base: return e.color
            o = o.parent
        return "#ffffff"

    def build(self):
        """Lay the rulers, reveals, the camera and the labels. Call once, at the end of scene.py."""
        self._rulers(); self._apply_reveals(); self._bake_camera()
        sc = self.scene; w, h = self.story.cfg.get("resolution", [1920, 1080])
        sc.render.resolution_x = w; sc.render.resolution_y = h
        for lb in self.labels: lb["f0"] = max(1, F(lb.pop("on"))); lb["f1"] = max(lb["f0"] + 12, F(lb.pop("off")))
        sc[DATA] = json.dumps({"labels": self.labels, "last": F(self.story.END), "subtitles": bool(self.story.cfg.get("subtitles"))})
        lay_labels(sc)


# ---------------------------------------------------------------- label layout

def _plate_mat(name, color, alpha, keys):
    """A see-through flat colour whose opacity fades in and out: keys is [(frame, 0..1)]."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    clear = nt.nodes.new("ShaderNodeBsdfTransparent"); lit = nt.nodes.new("ShaderNodeEmission"); lit.inputs["Color"].default_value = (*rgb(color), 1)
    mix = nt.nodes.new("ShaderNodeMixShader"); out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(clear.outputs[0], mix.inputs[1]); nt.links.new(lit.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    for f, v in keys:
        mix.inputs["Fac"].default_value = v * alpha; mix.inputs["Fac"].keyframe_insert("default_value", frame=f)
    return m


def _rounded(name, w, h, r, m, parent, z):
    pts = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + k * 15)), cy + r * math.sin(math.radians(a0 + k * 15))) for k in range(7)]
    bm = bmesh.new(); bm.faces.new([bm.verts.new((x, y, 0)) for x, y in pts])
    o = obj(name, bm, m, parent=parent); o.location = (0, 0, z)
    return o


def lay_labels(scene):
    """Place every label in front of the camera, frame by frame, from where its part appears in the picture. Safe to run again
    after the picture's shape changes (an export for a phone): the old plates are removed and laid out afresh."""
    data = json.loads(scene[DATA]); cam = scene.camera
    for o in [o for o in scene.collection.all_objects if o.name.startswith("TL_")]: bpy.data.objects.remove(o, do_unlink=True)
    if kit._st.scene is not scene: kit.use(scene, scene.render.fps)
    rx, ry = scene.render.resolution_x, scene.render.resolution_y; D = LABEL_DIST
    span = cam.data.sensor_width / cam.data.lens * D
    W, H = (span, span * ry / rx) if rx >= ry else (span * rx / ry, span)
    unit = min(H, W * 1.15)                                      # text is sized from the height, or the width on a tall picture
    floor_v = -0.27 if data["subtitles"] else -0.5 + MARGIN
    for k, lb in enumerate(data["labels"]):
        f0, f1 = lb["f0"], min(lb["f1"], data["last"] + 1); fade = max(3, min(8, (f1 - f0) // 3)); big = lb["big"]
        keys = [(f0, 0.0), (f0 + fade, 1.0), (f1 - fade, 1.0), (f1, 0.0)]
        white = _plate_mat(f"TL_Ink_{k}", "#ffffff", 1.0, keys); dim = _plate_mat(f"TL_Sub_{k}", "#c3d0dc", 1.0, keys)
        dark = _plate_mat(f"TL_Plate_{k}", "#10151c", 0.92, keys); tint = _plate_mat(f"TL_Tint_{k}", lb["color"], 1.0, keys)
        root = empty(f"TL_{k:02d}", parent=cam)
        size = unit * (0.052 if big else 0.031); small = unit * (0.028 if big else 0.023); pad = size * 0.55
        title = text(f"TL_{k:02d}_Title", lb["title"], size, white, parent=root, upright=False, bold=0.016)
        sub = text(f"TL_{k:02d}_Text", lb["sub"], small, dim, parent=root, upright=False, bold=0.006) if lb["sub"] else None
        bpy.context.view_layer.update()

        def measure(o, s):
            wide = o.dimensions.x
            return wide if wide > 0 else max(len(t) for t in o.data.body.split("\n")) * s * 0.55
        tw = measure(title, size); sw = measure(sub, small) if sub else 0
        lines = lb["title"].count("\n") + 1; th = size * (0.95 + 1.0 * (lines - 1)); sh = (small * (0.95 + 1.15 * lb["sub"].count("\n"))) if sub else 0
        gap = size * 0.34 if sub else 0
        pw = max(tw, sw) + pad * 2; ph = th + gap + sh + pad * 1.5
        shrink = min(1.0, W * (1 - 2 * MARGIN) / pw); root.scale = (shrink, shrink, 1)
        title.location = (0, ph / 2 - pad * 0.75 - th / 2, 0.0006)
        if sub: sub.location = (0, -ph / 2 + pad * 0.75 + sh / 2, 0.0006)
        plate = _rounded(f"TL_{k:02d}_Back", pw, ph, size * 0.35, dark, root, 0.0)
        stripe = _rounded(f"TL_{k:02d}_Stripe", pw * 0.86, size * 0.09, size * 0.04, tint, root, 0.0004); stripe.location = (0, -ph / 2 + size * 0.09, 0.0004)
        parts = [title, plate, stripe] + ([sub] if sub else [])
        lead = dot = None; anchor = scene.collection.all_objects.get(lb["anchor"]) if lb["anchor"] else None
        if anchor:
            bm = bmesh.new(); add_box(bm, (0, 1), (-0.5, 0.5), (-0.0001, 0)); lead = obj(f"TL_{k:02d}_Lead", bm, white, parent=cam)
            dot = _rounded(f"TL_{k:02d}_Dot", unit * 0.014, unit * 0.014, unit * 0.0069, tint, cam, -D)
            parts += [lead, dot]
        for o in parts:
            _no_shadow(o)
            _show(o, 1, False); _show(o, max(2, f0), True); _show(o, f1, False)
        hw, hh = pw * shrink / W / 2, ph * shrink / H / 2
        for f in range(f0, f1 + 1):
            u, v = lb["at"]; au = av = None
            if anchor:
                scene.frame_set(f)
                p = cam.matrix_world.inverted() @ anchor.matrix_world.translation
                if p.z < -0.05:
                    au = p.x / -p.z * D / W; av = p.y / -p.z * D / H; u, v = au + u, av + v
            u = max(-0.5 + MARGIN + hw, min(0.5 - MARGIN - hw, u)); v = max(floor_v + hh, min(0.5 - MARGIN - hh, v))
            rise = (1 - smooth((f - f0) / (fade + 4))) * 0.018
            root.location = (u * W, (v - rise) * H, -D); root.keyframe_insert("location", frame=f)
            if anchor:
                if au is None or abs(au) > 0.55 or abs(av) > 0.55:
                    lead.scale = (0, 0, 1); dot.scale = (0, 0, 1)
                else:
                    ax, ay = au * W, av * H; cx, cy = u * W, (v - rise) * H
                    # the line ends on the plate's edge nearest the part
                    ex = max(cx - pw * shrink * 0.42, min(cx + pw * shrink * 0.42, ax)); ey = cy - ph * shrink / 2 if ay < cy else cy + ph * shrink / 2
                    if abs(ay - cy) < ph * shrink / 2: ex = cx - pw * shrink / 2 if ax < cx else cx + pw * shrink / 2; ey = cy
                    lead.location = (ax, ay, -D - 0.0002); lead.rotation_euler = (0, 0, math.atan2(ey - ay, ex - ax)); lead.scale = (math.hypot(ex - ax, ey - ay), unit * 0.0022, 1)
                    dot.location = (ax, ay, -D); dot.scale = (1, 1, 1)
                for o in (lead,):
                    o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.keyframe_insert("scale", frame=f)
                dot.keyframe_insert("location", frame=f); dot.keyframe_insert("scale", frame=f)
    scene.frame_set(1)
