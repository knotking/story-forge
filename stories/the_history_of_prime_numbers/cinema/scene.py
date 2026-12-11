"""The shots of The History of Prime Numbers, built in Blender (Cycles). Run by make.py:

    blender -b --factory-startup -P scene.py -- <shot> <width> <height> still <folder> [seconds ...]
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> anim  <folder>

Every time comes from build/cinema/timing.json (written by `make.py voice`): L(i) is the second line i of the
shot starts, D(i) its length, W(i, f) a point a fraction f of the way through it. One palette for the series:
a dark teal room, off-white type, amber for the primes. Camera looks along +Y, Z is up, type stands near y = 0.
"""
import bpy, bmesh, sys, os, json, math, random
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, RW, RH, MODE, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3], argv[4]; REST = argv[5:]
HERE = os.path.dirname(os.path.abspath(__file__)); BUILD = os.path.join(os.path.dirname(HERE), "build", "cinema")
TIM = json.load(open(os.path.join(BUILD, "timing.json"))); CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SH = next(s for s in TIM["shots"] if s["id"] == SHOT); FPS = TIM["fps"]; NF = SH["frames"]; END = NF / FPS
L = lambda i: SH["lines"][i]["t"]
D = lambda i: SH["lines"][i]["d"]
W = lambda i, f: L(i) + D(i) * f
fr = lambda sec: sec * FPS + 1
S = bpy.context.scene
WHITE = (0.86, 0.9, 0.92, 1); AMBER = (1.0, 0.5, 0.1, 1); TEAL = (0.2, 0.55, 0.62, 1)
F = "/usr/share/fonts/truetype/"
FONTS = {"serif": F + "noto/NotoSerif-Regular.ttf", "bold": F + "lato/Lato-Bold.ttf", "black": F + "lato/Lato-Black.ttf", "med": F + "lato/Lato-Medium.ttf",
         "light": F + "lato/Lato-Regular.ttf", "mono": F + "dejavu/DejaVuSansMono-Bold.ttf", "dv": F + "dejavu/DejaVuSans-Bold.ttf"}
_fonts = {}; TEXTS = []
PRIMES = [n for n in range(2, 600) if all(n % d for d in range(2, int(n ** 0.5) + 1))]


# ---------------------------------------------------------------- the kit
def setup():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    S.frame_start, S.frame_end = 1, NF; r.image_settings.file_format = "PNG"; r.use_persistent_data = True
    try:
        cp = bpy.context.preferences.addons["cycles"].preferences; cp.compute_device_type = "OPTIX"; cp.get_devices()
        for d in cp.devices: d.use = d.type == "OPTIX"
        S.cycles.device = "GPU"
    except Exception as e: print("no GPU:", e)
    c = S.cycles; c.samples = 56; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.04; c.use_denoising = True
    try: c.denoiser = "OPENIMAGEDENOISE"; c.denoising_use_gpu = True
    except Exception as e: print("denoiser:", e)
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 4; c.volume_bounces = 0; c.transparent_max_bounces = 16
    c.sample_clamp_indirect = 4.0; c.caustics_reflective = False; c.caustics_refractive = False
    try: S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    except Exception as e: print("view:", e)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (0.004, 0.009, 0.013, 1)


def K(o, path, sec, val):
    """Set a value and keyframe it at a second. path is a property name or '["custom"]'."""
    if path.startswith("["): o[path[2:-2]] = val
    else: setattr(o, path, val)
    o.keyframe_insert(path, frame=fr(sec))


def fade(o, t, a1=1.0, dur=0.45, a0=None):
    K(o, '["a"]', t, o["a"] if a0 is None else a0); K(o, '["a"]', t + dur, a1)


def heat(o, t, v=1.0, dur=0.35):
    K(o, '["hot"]', t, o["hot"]); K(o, '["hot"]', t + dur, v)


def pop(o, t, s=1.0):
    """Arrive with a slight overshoot."""
    for dt, k in ((0, 0.001), (0.27, 1.08), (0.43, 1.0)): K(o, "scale", t + dt, (s * k,) * 3)


def glow(name, c0, s0, c1=AMBER, s1=5.0):
    """Light-emitting ink. Per object: 'a' fades it in and out, 'hot' moves it from its own colour to the accent."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; lk = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader")
    aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    hh = N("ShaderNodeAttribute"); hh.attribute_type = "OBJECT"; hh.attribute_name = "hot"
    cm = N("ShaderNodeMix"); cm.data_type = "RGBA"; cm.inputs[6].default_value = c0; cm.inputs[7].default_value = c1
    sm = N("ShaderNodeMix"); sm.data_type = "FLOAT"; sm.inputs[2].default_value = s0; sm.inputs[3].default_value = s1
    lk(hh.outputs["Fac"], cm.inputs[0]); lk(hh.outputs["Fac"], sm.inputs[0]); lk(cm.outputs[2], em.inputs["Color"]); lk(sm.outputs[0], em.inputs["Strength"])
    lk(aa.outputs["Fac"], mx.inputs[0]); lk(tr.outputs[0], mx.inputs[1]); lk(em.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
    return m


def pbr(name, col, rough=0.5, metal=0.0, scale=6.0, bump=0.25):
    """A surface with broken-up roughness and a little bump, so it does not read as plastic."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 8.0
    mr = N("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * 0.6; mr.inputs["To Max"].default_value = min(1.0, rough * 1.5)
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(nz.outputs["Fac"], mr.inputs["Value"]); lk(mr.outputs["Result"], b.inputs["Roughness"])
    lk(nz.outputs["Fac"], bp.inputs["Height"]); lk(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def obj(name, mesh_fn, loc, mat, scale=(1, 1, 1), rot=(0, 0, 0), bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); mesh_fn(bm); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); o.location = loc; o.scale = scale; o.rotation_euler = [math.radians(a) for a in rot]
    o.data.materials.append(mat); o["a"] = 1.0; o["hot"] = 0.0
    if bevel:
        md = o.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 3
        for p in me.polygons: p.use_smooth = True
    return o


def box(name, loc, size, mat, bevel=0.0, rot=(0, 0, 0)):
    return obj(name, lambda bm: bmesh.ops.create_cube(bm, size=1.0), loc, mat, scale=size, rot=rot, bevel=bevel)


def text(body, loc, size=0.3, font="bold", mat=None, ax="CENTER", ay="BOTTOM_BASELINE", space=1.0, a=1.0, hot=0.0, parent=None, check=True, ext=0.0):
    """Type as a real object standing upright, facing the camera side (-Y)."""
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space; cu.extrude = ext
    if font not in _fonts: _fonts[font] = bpy.data.fonts.load(FONTS[font])
    cu.font = _fonts[font]; o = bpy.data.objects.new("T_" + body[:14], cu); S.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0); cu.materials.append(mat or INK)
    if not parent: o.location.y -= 0.004 * (len(bpy.data.curves) % 60)   # never two pieces of type in one plane: coplanar faces eat each other
    o["a"] = float(a); o["hot"] = float(hot); o.visible_shadow = False
    if parent: o.parent = parent
    if check: TEXTS.append(o)
    return o


def row(parts, cx, z, size, y=0.0, gap=0.3, a=0.0):
    """A line of type made of pieces so each can arrive or light up alone. A piece is "text" or (text, {options}): sup, font, hot, mat, gap."""
    made = []; x = 0.0
    for p in parts:
        body, o = (p, {}) if isinstance(p, str) else p; sup = o.get("sup"); sz = size * (0.58 if sup else 1.0)
        if made: x += o.get("gap", gap * size * (0.25 if sup else 1.0))
        t = text(body, (x, y, z + (size * 0.42 if sup else 0)), sz, o.get("font", "black"), o.get("mat"), ax="LEFT", a=a, hot=o.get("hot", 0))
        bpy.context.view_layer.update(); x += t.dimensions.x; made.append(t)
    for t in made: t.location.x += cx - x / 2
    return made


def line(pts, r, mat, a=1.0, hot=0.0):
    """A thin tube through points; draw it on by keying data.bevel_factor_end."""
    cu = bpy.data.curves.new("l", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    cu.bevel_depth = r; cu.bevel_resolution = 2; cu.use_fill_caps = True; o = bpy.data.objects.new("L", cu); S.collection.objects.link(o)
    cu.materials.append(mat); o["a"] = float(a); o["hot"] = float(hot); o.visible_shadow = False
    return o


def draw_on(l, t0, t1):
    K(l.data, "bevel_factor_end", t0, 0.0); K(l.data, "bevel_factor_end", t1, 1.0)


def plate(big, small, t, x=-3.35, z=0.62, hot_big=True):
    """The dated label every shot carries, lower left: a bold line with a lighter line under it."""
    b = box("bar", (x + 0.03, -0.013 * len([o for o in bpy.data.objects if o.name.startswith("bar")]), z + 0.2), (0.06, 0.02, 0.62), INK); b["hot"] = 1.0; b["a"] = 0.0
    o1 = text(big, (x + 0.2, 0, z), 0.34, "black", ax="LEFT", a=0, hot=1.0 if hot_big else 0.0, space=1.08)
    o2 = text(small, (x + 0.2, 0, z - 0.32), 0.21, "light", ax="LEFT", a=0)
    for i, o in enumerate((b, o1, o2)): fade(o, t + 0.12 * i)
    return [b, o1, o2]


def room(pool=1.0, haze=0.005, dust=170, seed=1):
    """What every shot stands in: a dark glossy floor, a pool of light far behind, thin haze, dust in the air, a key, a rim and a fill."""
    box("floor", (0, 20, -0.05), (160, 160, 0.1), pbr("floor", (0.012, 0.016, 0.02), rough=0.2, scale=1.3, bump=0.03))
    m = bpy.data.materials.new("pool"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; lk = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); gr = N("ShaderNodeTexGradient")
    gr.gradient_type = "SPHERICAL"; mp.inputs["Location"].default_value = (-1, -1, 0); mp.inputs["Scale"].default_value = (2, 2, 2)
    pw = N("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 1.8; ml = N("ShaderNodeMath"); ml.operation = "MULTIPLY"; ml.inputs[1].default_value = 1.6 * pool
    em.inputs["Color"].default_value = (0.05, 0.3, 0.42, 1)
    lk(tc.outputs["Generated"], mp.inputs["Vector"]); lk(mp.outputs[0], gr.inputs[0]); lk(gr.outputs["Fac"], pw.inputs[0]); lk(pw.outputs[0], ml.inputs[0])
    lk(ml.outputs[0], em.inputs["Strength"]); lk(em.outputs[0], out.inputs["Surface"])
    p = obj("pool", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5), (0, 46, 4), m, scale=(90, 40, 1), rot=(90, 0, 0)); p.visible_shadow = False
    if haze:
        hm = bpy.data.materials.new("haze"); hm.use_nodes = True; nt = hm.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial"); v = nt.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = haze
        v.inputs["Color"].default_value = (0.75, 0.9, 1.0, 1); nt.links.new(v.outputs[0], out.inputs["Volume"])
        box("haze", (0, 18, 5), (70, 70, 10), hm)
    if dust:
        rnd = random.Random(seed)
        def motes(bm):
            for _ in range(dust):
                c = Vector((rnd.uniform(-8, 8), rnd.uniform(-6.5, 16), rnd.uniform(0.2, 5)))
                bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.004, 0.010), matrix=__import__("mathutils").Matrix.Translation(c))
        d = obj("dust", motes, (0, 0, 0), glow("dust", (1.0, 0.85, 0.6, 1), 0.9)); d.visible_shadow = False
        K(d, "location", 0, (0, 0, 0)); K(d, "location", END, (0.35, 0, 0.3))
    light("key", "AREA", (-6, -7, 8), (0, 0, 1), 900, (1.0, 0.9, 0.78), size=5)
    light("rim", "SPOT", (9, 9, 9), (0, 0, 1), 4000, (0.55, 0.85, 1.0), spot=70)
    light("fill", "AREA", (5, -8, 3), (0, 0, 1.5), 120, (0.6, 0.8, 1.0), size=8)


def light(name, kind, loc, aim, watts, col, size=1.0, spot=45):
    d = bpy.data.lights.new(name, kind); d.energy = watts; d.color = col
    if kind == "AREA": d.size = size
    if kind == "SPOT": d.spot_size = math.radians(spot); d.spot_blend = 0.6; d.shadow_soft_size = 0.3
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def camera(p0, p1, aim0, aim1=None, lens=50, fstop=1.8, focus=None):
    """The one move of the shot: an eased drift from p0 to p1, always looking at the aim point, focused on y = 0 where the type stands."""
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; c = bpy.data.objects.new("cam", cd); S.collection.objects.link(c); S.camera = c
    e = bpy.data.objects.new("aim", None); S.collection.objects.link(e)
    K(c, "location", 0, p0); K(c, "location", END, p1); K(e, "location", 0, aim0); K(e, "location", END, aim1 or aim0)
    tk = c.constraints.new("TRACK_TO"); tk.target = e; tk.track_axis = "TRACK_NEGATIVE_Z"; tk.up_axis = "UP_Y"
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    K(cd.dof, "focus_distance", 0, focus or abs(p0[1])); K(cd.dof, "focus_distance", END, (focus or abs(p0[1])) - (abs(p0[1]) - abs(p1[1])))
    return c


def finish():
    """Bloom on the bright type and a gentle vignette, in the compositor."""
    try:
        t = bpy.data.node_groups.new("finish", "CompositorNodeTree"); N = t.nodes.new; lk = t.links.new
        t.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = N("CompositorNodeRLayers"); gl = N("CompositorNodeGlare"); out = N("NodeGroupOutput")
        gl.inputs["Type"].default_value = "Bloom"; gl.inputs["Threshold"].default_value = 1.6; gl.inputs["Strength"].default_value = 0.45; gl.inputs["Size"].default_value = 0.45
        co = N("CompositorNodeImageCoordinates"); sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = (0.5, 0.5, 0)
        ln = N("ShaderNodeVectorMath"); ln.operation = "LENGTH"; mr = N("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value = 0.34; mr.inputs["From Max"].default_value = 0.78; mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = 0.62
        mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (0, 0, 0, 1)
        lk(rl.outputs["Image"], gl.inputs["Image"]); lk(rl.outputs["Image"], co.inputs[0]); lk(co.outputs["Normalized"], sub.inputs[0]); lk(sub.outputs[0], ln.inputs[0])
        lk(ln.outputs["Value"], mr.inputs["Value"]); lk(mr.outputs[0], mx.inputs[0]); lk(gl.outputs["Image"], mx.inputs[6]); lk(mx.outputs[2], out.inputs[0])
        S.compositing_node_group = t
    except Exception as e:
        print("FINISH FAILED:", repr(e))


def in_frame():
    """Every piece of type that is showing must be inside the frame at the start, the middle and the end, and wherever it first shows."""
    bad = []
    for f in sorted({1, NF // 4, NF // 2, 3 * NF // 4, NF}):
        S.frame_set(f); bpy.context.view_layer.update()
        for o in TEXTS:
            if o["a"] < 0.06 or o.scale[0] < 0.05: continue
            for c in o.bound_box:
                x, y, z = world_to_camera_view(S, S.camera, o.matrix_world @ Vector(c))
                if not (0.03 < x < 0.97 and 0.035 < y < 0.965 and z > 0): bad.append((o.name, f, round(x, 2), round(y, 2))); break
    print("IN FRAME:", bad or "all type inside the frame")


def clear_of_type(x, y, z, hw=3.15, z0=0.3, z1=3.35):
    """True when a point behind the type would show through the middle of the frame, where the words are."""
    k = 12.0 / (12.0 + y); return abs(x * k) < hw and z0 < 2.1 + (z - 2.1) * k < z1


def field(n=110, seed=3, lit=0.1, y0=3.0, y1=18.0, avoid=None):
    """Numbers hanging in the dark at many depths; the primes among them can be lit. Returns {n: object}."""
    rnd = random.Random(seed); out = {}; spots = []
    for k in range(1, n + 1):
        y = rnd.uniform(y0, y1); g = (12.0 + y) / 12.0
        for _ in range(200):
            x, z = rnd.uniform(-4.9, 4.9) * g, 2.1 + rnd.uniform(-1.7, 2.9) * g
            if z < 0.4: continue
            if (not avoid or not avoid(x, y, z)) and all((x - q[0]) ** 2 + (z - q[2]) ** 2 + ((y - q[1]) * 0.3) ** 2 > 0.9 for q in spots): break
        spots.append((x, y, z))
        out[k] = text(str(k), (x, y, z), 0.5, "med", a=lit, check=False)
    return out


def pedestals(n, start, step, t_on=None, dt=0.18, a=1.0, size=0.62):
    """Stone blocks receding into the haze, a prime glowing over each. Returns the numerals."""
    stone = pbr("stone", (0.3, 0.31, 0.32), rough=0.7, scale=9, bump=0.6); out = []
    for i in range(n):
        p = Vector(start) + Vector(step) * i
        box("ped", (p.x, p.y, 0.5), (0.72, 0.72, 1.0), stone, bevel=0.03)
        t = text(str(PRIMES[i]), (p.x, p.y - 0.05, 1.2), size, "black", a=a if t_on is None else 0.0, hot=1.0, check=False); out.append(t)
        if t_on is not None: fade(t, t_on + dt * i, a, 0.3)
    return out


# ---------------------------------------------------------------- the shots
def shot_title():
    room(pool=1.1)
    nums = field(120, avoid=clear_of_type)
    first = [2, 3, 5, 7, 11]; lead = []
    for i, p in enumerate(first):                                   # the five that are spoken: a row in front, lit on their words
        t = text(str(p), (-3.0 + 1.5 * i, 0.6, 3.42), 0.62, "black", a=0, hot=1.0); lead.append(t)
        tt = W(0, i / 5.0); fade(t, tt, 1.0, 0.18); pop(t, tt)
        K(nums[p], '["a"]', 0, 0.0)
    rnd = random.Random(8)
    for p in PRIMES:
        if p <= 120 and p not in first:
            tt = L(1) + rnd.uniform(0.0, 1.6); heat(nums[p], tt, 1.0, 0.3); fade(nums[p], tt, 0.85, 0.3)
    a = text("THE HISTORY OF", (0, 0, 2.62), 0.27, "bold", space=1.9, a=0)
    b = text("PRIME NUMBERS", (0, 0, 1.62), 1.0, "serif", a=0)
    bar = box("rule", (0, 0, 1.3), (2.4, 0.01, 0.012), INK); bar["a"] = 0.0; bar["hot"] = 1.0
    hook = text(CFG["hook"], (0, 0, 0.86), 0.25, "light", a=0, space=1.04)
    t0 = L(1) - 0.35
    fade(a, t0); fade(b, t0 + 0.2, 1.0, 0.7); fade(bar, t0 + 0.6); fade(hook, t0 + 0.8)
    for o in lead: fade(o, t0 - 0.1, 0.0, 0.5)                      # the row gives way to the title; the same numbers stay lit behind
    for p in first: K(nums[p], '["hot"]', 0, 1.0); fade(nums[p], t0, 0.85, 0.5, a0=0.0)
    eq = row(["60", "=", ("2", {"hot": 1}), "×", ("2", {"hot": 1}), "×", ("3", {"hot": 1}), "×", ("5", {"hot": 1})], 0, 0.8, 0.34)
    fade(hook, L(2) - 0.3, 0.0, 0.3)
    for i, o in enumerate(eq): fade(o, L(2) + 0.14 * i, 1.0, 0.25); fade(o, L(3) - 0.5, 0.0, 0.3)
    fade(hook, L(3) - 0.15, 1.0, 0.5)
    camera((0.7, -12.6, 2.15), (-0.35, -11.0, 2.05), (0, 0, 2.1))


def shot_euclid():
    room(pool=0.9, haze=0.016)
    pedestals(60, (2.5, 0.2, 0), (-0.55, 3.1, 0), t_on=L(0) - 0.3, dt=0.085, size=0.8)
    q = text("There are infinitely many primes.", (-3.4, 0, 3.3), 0.42, "serif", ax="LEFT", a=0); fade(q, W(0, 0.55), 1.0, 0.6)
    q2 = text("However far you count, there is always another.", (-3.4, 0, 2.9), 0.22, "light", ax="LEFT", a=0); fade(q2, L(1) + 0.2)
    plate("EUCLID", "The Elements", L(0) + 0.2)
    camera((-0.5, -12.0, 1.9), (-0.9, -10.7, 2.05), (0.1, 3, 1.8), fstop=4.0)


def shot_sieve():
    room(pool=0.8)
    slate = pbr("slate", (0.035, 0.045, 0.055), rough=0.55, scale=14, bump=0.5); pitch = 0.37; x0, z0 = -0.35, 3.82; tiles = {}
    for n in range(1, 101):
        r, c = divmod(n - 1, 10); b = box("tile", (x0 + c * pitch, 0, z0 - r * pitch), (0.33, 0.07, 0.33), slate, bevel=0.012)
        t = text(str(n), (0, -0.55, -0.24), 0.62, "bold", parent=b, check=False)   # local to the tile, which is scaled
        t.scale = (1 / 0.33 * 0.33, 1, 1); t.rotation_euler = (math.pi / 2, 0, 0); tiles[n] = (b, t)
    gone = {1}; b, t = tiles[1]; fade(t, L(1) - 0.5, 0.1, 0.4); K(b, "location", L(1) - 0.5, tuple(b.location)); K(b, "location", L(1) - 0.1, (b.location.x, 0.45, b.location.z))
    words = [(2, 0.36), (3, 0.56), (5, 0.74), (7, 0.93)]; notes = []
    for i, (p, f) in enumerate(words):
        tt = W(1, f) - 0.25; k = 0
        for n in range(2 * p, 101, p):
            if n in gone: continue
            gone.add(n); b, t = tiles[n]; ts = tt + 0.014 * k; k += 1
            fade(t, ts, 0.1, 0.35); K(b, "location", ts, tuple(b.location)); K(b, "location", ts + 0.4, (b.location.x, 0.45, b.location.z))
        nt = text(f"multiples of {p}", (-3.15, 0, 3.3 - 0.36 * i), 0.24, "med", ax="LEFT", a=0); fade(nt, tt, 1.0, 0.25); notes.append(nt)
        if i: fade(notes[i - 1], tt, 0.3, 0.25)
    left = [n for n in range(1, 101) if n not in gone]; print("SIEVE left standing:", len(left), left); assert len(left) == 25 and left == [p for p in PRIMES if p < 100]
    for k, n in enumerate(left): heat(tiles[n][1], L(2) + 0.03 * k, 1.0, 0.3)
    for nt in notes: fade(nt, L(2) - 0.2, 0.0, 0.3)
    big = text("25", (-3.2, 0, 2.55), 1.05, "serif", ax="LEFT", a=0, hot=1.0); fade(big, W(2, 0.3), 1.0, 0.35)
    sub = text("primes below 100", (-3.15, 0, 2.15), 0.25, "med", ax="LEFT", a=0); fade(sub, W(2, 0.3) + 0.2)
    plate("c. 230 BC", "The sieve of Eratosthenes", L(0) + 0.3)
    camera((-1.0, -12.4, 2.3), (0.2, -11.0, 2.15), (0.0, 0, 2.12), fstop=4.0)


def shot_fermat():
    room(pool=1.0); nums = field(70, seed=11, lit=0.08, y0=6, y1=20, avoid=clear_of_type)
    a = text("1,800 YEARS", (0, 0, 2.05), 0.95, "serif", a=0); b = text("almost nothing happened", (0, 0, 1.45), 0.27, "light", a=0, space=1.1)
    fade(a, L(0) + 0.3, 1.0, 0.7); fade(b, W(0, 0.55)); fade(a, L(1) - 0.45, 0.0, 0.35); fade(b, L(1) - 0.45, 0.0, 0.35)
    plate("c. 1600", "Fermat's little theorem", L(1) + 0.3)
    A = row(["3", ("5", {"sup": 1}), "=", "243"], 0, 3.0, 0.7)
    B = row(["243", "=", "48 × 5", "+", ("3", {})], 0, 1.95, 0.7)
    for i, o in enumerate(A): fade(o, W(2, 0.02) + 0.12 * i, 1.0, 0.25)
    for i, o in enumerate(B[:4]): fade(o, W(2, 0.44) + 0.12 * i, 1.0, 0.25)
    last = B[4]; tl = W(2, 0.74); fade(last, tl, 1.0, 0.15); K(last, '["hot"]', 0, 1.0)
    rem = text("the remainder", (last.location.x + 0.2, 0, 1.55), 0.2, "med", a=0); fade(rem, tl + 0.3)
    heat(A[0], tl + 0.2, 1.0)                                       # the 3 we started with, and the 3 that comes back
    C = row([("a", {"font": "dv"}), ("n", {"sup": 1, "font": "dv"}), ("≡  a   (mod n)", {"font": "dv"}), ("for every prime n", {"font": "light", "gap": 0.4})], 0.5, 1.02, 0.3)
    for i, o in enumerate(C): fade(o, L(3) + 0.1 + 0.1 * i, 1.0, 0.3)
    camera((0.8, -12.6, 2.2), (-0.3, -11.2, 2.05), (0, 0, 2.05))


def shot_gauss():
    room(pool=0.9)
    ox, oz, wx, hz = -2.55, 1.3, 5.6, 2.5; X = lambda n: ox + wx * n / 100.0; Z = lambda v: oz + hz * v / 26.0
    count = lambda n: sum(1 for p in PRIMES if p <= n)
    grid = glow("grid", TEAL, 0.5)
    for v in range(0, 26, 5):
        line([(X(0), 0.03, Z(v)), (X(100), 0.03, Z(v))], 0.004 if v else 0.009, grid, a=0.7 if v else 1.0)
        if v: text(str(v), (X(0) - 0.12, 0, Z(v) - 0.06), 0.16, "med", ax="RIGHT", a=0.7)
    line([(X(0), 0.03, Z(0)), (X(0), 0.03, Z(26))], 0.009, grid)
    for n in range(0, 101, 20): text(str(n), (X(n), 0, oz - 0.26), 0.16, "med", a=0.7)
    text("n", (X(100) + 0.2, 0, oz - 0.27), 0.2, "serif", a=0.8)
    pts = [(X(1), 0, Z(0))]; c = 0
    for n in range(2, 101):
        k = count(n)
        if k != c: pts += [(X(n), 0, Z(c)), (X(n), 0, Z(k))]; c = k
    pts.append((X(100), 0, Z(c))); stair = line(pts, 0.016, INK)
    curve = line([(X(n / 4), -0.02, Z((n / 4) / math.log(n / 4))) for n in range(8, 401)], 0.016, INK, hot=1.0)
    print("GAUSS count below 100:", count(100), " n/ln n at 100:", round(100 / math.log(100), 2), " stair top z", round(Z(count(100)), 3), " curve end z", round(Z(100 / math.log(100)), 3))
    draw_on(stair, W(1, 0.02), W(1, 0.45)); draw_on(curve, W(1, 0.52), W(1, 0.97))
    K(stair.data, "bevel_factor_end", 0, 0.0); K(curve.data, "bevel_factor_end", 0, 0.0)
    la = text("primes below n", (X(74), 0, Z(25) + 0.2), 0.22, "med", ax="RIGHT", a=0); fade(la, W(1, 0.3))
    lb = text("n / log n", (X(97), 0, Z(15.6)), 0.26, "serif", ax="RIGHT", a=0, hot=1.0); fade(lb, W(1, 0.7))
    end = text("25", (X(100) + 0.12, 0, Z(25) - 0.07), 0.22, "black", ax="LEFT", a=0); fade(end, W(1, 0.45))
    p1 = plate("c. 1800", "Gauss and Legendre", L(0) + 0.3, z=0.5)
    for o in p1: fade(o, L(2) - 0.4, 0.0, 0.3)
    plate("1896", "Proved by Hadamard and de la Vallée Poussin", L(2) + 0.1, z=0.5)
    camera((1.0, -13.4, 2.2), (0.2, -12.3, 2.1), (0.15, 0, 2.08), lens=55, fstop=4.0)


def shot_riemann():
    room(pool=1.0, haze=0.014)
    grid = glow("grid", TEAL, 0.5)
    for i in range(-9, 10): line([(i * 1.2 + 0.6, -3, 0.012), (i * 1.2 + 0.6, 60, 0.012)], 0.006, grid, a=0.55)
    for j in range(0, 30): line([(-14, -2 + j * 2.0, 0.012), (14, -2 + j * 2.0, 0.012)], 0.006, grid, a=0.55)
    cl = line([(0.6, -4, 0.03), (0.6, 70, 0.03)], 0.022, INK); draw_on(cl, W(1, 0.5), W(1, 0.95)); K(cl.data, "bevel_factor_end", 0, 0.0)
    heights = [14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92, 43.33, 48.01, 49.77, 52.97, 56.45, 59.35, 60.83, 65.11]   # see research.md: spacing only
    dotm = glow("dot", AMBER, 9.0)
    for k, h in enumerate(heights):
        y = (h - 14.13) * 0.62 + 0.3
        d = obj("zero", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=0.11), (0.6, y, 0.13), dotm); d["a"] = 0.0
        p = box("pillar", (0.6, y, 1.0), (0.014, 0.014, 2.0), dotm); p["a"] = 0.0
        tt = W(1, 0.12) + 0.16 * k; fade(d, tt, 1.0, 0.2); pop(d, tt); fade(p, tt + 0.1, 0.35, 0.4)
    z0 = text("zeros of the zeta function", (1.45, 0.3, 0.5), 0.2, "med", ax="LEFT", a=0); fade(z0, W(1, 0.3))
    ld = line([(1.38, 0.3, 0.55), (0.78, 0.3, 0.2)], 0.005, INK, a=0.0); fade(ld, W(1, 0.3))
    h1 = text("THE RIEMANN HYPOTHESIS", (-2.95, 0, 3.5), 0.2, "bold", ax="LEFT", a=0, space=1.5); fade(h1, W(1, 0.55))
    h2 = text("Unproved.", (-2.97, 0, 2.86), 0.62, "serif", ax="LEFT", a=0); fade(h2, L(2) + 0.1, 1.0, 0.4)
    m1 = text("$1,000,000", (3.25, 0, 2.92), 0.56, "serif", ax="RIGHT", a=0, hot=1.0); fade(m1, L(3) + 0.25, 1.0, 0.4)
    m2 = text("PRIZE, STILL UNCLAIMED", (3.25, 0, 3.5), 0.2, "bold", ax="RIGHT", a=0, space=1.5); fade(m2, L(3) + 0.5)
    plate("RIEMANN", "The zeta function", L(0) + 0.2, x=-3.0)
    camera((-1.1, -12.2, 2.75), (-0.7, -10.9, 2.5), (0.35, 0, 1.95), fstop=5.6)


def shot_crypto():
    room(pool=0.9)
    digits = str(2 ** 127 - 1); assert len(digits) == 39; print("CRYPTO digits:", digits, len(digits))
    box("card", (0, 0.12, 2.82), (6.5, 0.08, 2.1), pbr("card", (0.016, 0.028, 0.036), rough=0.32, scale=3, bump=0.05), bevel=0.03)
    edge = glow("edge", TEAL, 1.6)
    for z in (1.79, 3.85): line([(-3.22, 0.05, z), (3.22, 0.05, z)], 0.007, edge)
    for r in range(3):
        t = text(digits[r * 13:(r + 1) * 13], (0, 0, 3.02 - r * 0.5), 0.46, "mono", a=0, space=1.12); fade(t, W(1, 0.02) + 0.3 * r, 1.0, 0.3)
    cap = text("A 39-DIGIT PRIME", (0, 0, 3.55), 0.17, "bold", a=0, hot=1.0, space=1.6); fade(cap, W(1, 0.75))
    brass = pbr("brass", (0.72, 0.5, 0.2), rough=0.3, metal=1.0, scale=30, bump=0.15); steel = pbr("steel", (0.6, 0.62, 0.65), rough=0.22, metal=1.0, scale=40, bump=0.1)
    px, py = 2.75, 0.3
    box("lock", (px, py, 0.5), (1.15, 0.46, 1.0), brass, bevel=0.07)
    R = 0.33; arch = [(-R, 0, -0.75)] + [(-R * math.cos(math.pi * i / 28), 0, R * math.sin(math.pi * i / 28)) for i in range(29)] + [(R, 0, -0.75)]
    sk = line(arch, 0.075, steel); sk.data.bevel_resolution = 6; sk.visible_shadow = True; sk.location = (px, py, 1.5)
    tl = W(1, 0.6); K(sk, "location", 0, (px, py, 1.5)); K(sk, "location", tl, (px, py, 1.5)); K(sk, "location", tl + 0.2, (px, py, 1.13)); K(sk, "location", tl + 0.32, (px, py, 1.17))
    ring = obj("key", lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=0.1, radius2=0.1, depth=0.02), (px, py - 0.235, 0.5), glow("keyglow", TEAL, 0.6, AMBER, 9.0), rot=(90, 0, 0))
    heat(ring, tl + 0.2, 1.0, 0.25)
    p1 = plate("1976", "Public-key cryptography: Diffie and Hellman, then RSA", L(0) + 0.3)
    q = row([("Is it prime?", {"font": "serif", "hot": 1}), ("How fast can you tell?", {"font": "serif", "gap": 0.5})], -0.75, 1.3, 0.36)
    fade(q[0], L(2) + 0.2, 1.0, 0.4); fade(q[1], W(2, 0.45), 1.0, 0.4)
    camera((-0.9, -12.6, 2.35), (0.25, -11.3, 2.2), (0.05, 0, 2.15), fstop=4.0)


def shot_aks():
    room(pool=1.1)
    nums = field(120, seed=5, avoid=lambda x, y, z: clear_of_type(x, y, z, z1=3.95))
    for p in PRIMES:
        if p <= 120: K(nums[p], '["hot"]', 0, 1.0); K(nums[p], '["a"]', 0, 0.6)
    y = text("2002", (0, 0, 3.52), 0.3, "black", a=0, hot=1.0, space=1.7); fade(y, L(0) + 0.15)
    t = text("PRIMES is in P", (0, 0, 2.5), 0.92, "serif", a=0); fade(t, W(0, 0.45), 1.0, 0.7)
    bar = box("rule", (0, 0, 2.2), (2.4, 0.01, 0.012), INK); bar["a"] = 0.0; bar["hot"] = 1.0; fade(bar, W(0, 0.45) + 0.4)
    who = text("Agrawal  ·  Kayal  ·  Saxena", (0, 0, 1.78), 0.3, "med", a=0, space=1.05); fade(who, L(1) + 0.1)
    for cx, label, tt in ((-2.45, "Fast", W(1, 0.78)), (0.0, "No unproved guess", L(2) + 0.45), (2.4, "Never wrong", L(3) + 0.6)):
        ps = row([("✓", {"font": "dv", "hot": 1}), (label, {"font": "bold"})], cx, 0.92, 0.25, gap=0.45)
        for o in ps: fade(o, tt, 1.0, 0.2); pop(o, tt)
    camera((-0.7, -12.6, 2.15), (0.35, -11.0, 2.05), (0, 0, 2.1))


def shot_open():
    room(pool=1.0, haze=0.016)
    pedestals(60, (4.4, 3.0, 0), (-0.78, 2.6, 0), a=0.5)
    top = text("THE HUNT IS NOT OVER", (0, 0, 3.62), 0.2, "bold", a=0, space=1.9, hot=1.0); fade(top, L(0) + 0.1)
    g = [text("GOLDBACH, 1742", (-3.3, 0, 3.05), 0.18, "bold", ax="LEFT", a=0, hot=1.0, space=1.5),
         text("Is every even number", (-3.3, 0, 2.62), 0.33, "serif", ax="LEFT", a=0), text("the sum of two primes?", (-3.3, 0, 2.2), 0.33, "serif", ax="LEFT", a=0)]
    w = [text("TWIN PRIMES", (3.3, 0, 3.05), 0.18, "bold", ax="RIGHT", a=0, hot=1.0, space=1.5),
         text("11 and 13, 17 and 19 ...", (3.3, 0, 2.62), 0.33, "serif", ax="RIGHT", a=0), text("Do they go on forever?", (3.3, 0, 2.2), 0.33, "serif", ax="RIGHT", a=0)]
    for i, o in enumerate(g): fade(o, L(1) + 0.15 * i)
    for i, o in enumerate(w): fade(o, L(2) + 0.15 * i)
    for o in g + w: fade(o, L(3) - 0.2, 0.3, 0.4)
    nk = text("Nobody knows.", (-0.5, -0.4, 1.1), 0.74, "serif", a=0, hot=1.0); fade(nk, W(3, 0.5), 1.0, 0.5)
    endt = text("THE HISTORY OF PRIME NUMBERS", (-0.5, -0.4, 0.6), 0.17, "bold", a=0, space=1.9); fade(endt, W(3, 0.5) + 0.7)
    camera((0.6, -12.4, 2.2), (-0.2, -11.0, 2.05), (0, 0, 2.05))


# ---------------------------------------------------------------- run
setup()
INK = glow("ink", WHITE, 1.7)
globals()["shot_" + SHOT]()
finish(); in_frame()
os.makedirs(OUT, exist_ok=True)
if MODE == "still":
    os.makedirs(os.path.join(BUILD, "blend"), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BUILD, "blend", SHOT + ".blend"))
    for sec in ([float(x) for x in REST] or [END - CFG["tail"] - 0.1]):
        S.frame_set(int(round(fr(sec)))); S.render.filepath = os.path.join(OUT, f"{SHOT}_{sec:05.2f}.png"); bpy.ops.render.render(write_still=True)
        print("STILL", S.render.filepath)
else:
    for f in range(1, int(os.environ.get("CINEMA_MAX", NF)) + 1):
        p = os.path.join(OUT, f"f_{f:04d}.png")
        if os.path.exists(p): continue
        S.frame_set(f); S.render.filepath = p; bpy.ops.render.render(write_still=True)
