"""dockit: the kit of a Realistic documentary (.claude/skills/realistic-documentary). Runs inside headless Blender 5 (Cycles).

A story's scene.py starts with `from dockit import *`, defines one `shot_<id>()` per shot of shots.json and ends with `run(globals())`:

    blender -b --factory-startup -P scene.py -- <shot> <width> <height> still <folder> [seconds ...]
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> anim  <folder>
    blender -b --factory-startup -P scene.py -- <shot> <width> <height> time  <folder> <frames>

Time: L(i) is the second line i of the shot starts, D(i) its length, W(i, f) a point a fraction f through it, END the shot's length.
Space: metres, Z up, the sea surface is z = 0, the camera usually looks along +Y.

  setup(samples, blur)            Cycles on the GPU, denoiser, bounces, AgX (run() calls it)
  underwater(...)                 the sea from inside: a volume of water, sun through a moving pattern (shafts, dapples), the surface from below, marine snow
  open_sea(...)                   the sea from above: sky with a low sun, a moving ocean surface out to the horizon
  whale(kind, length)             a blue, humpback or sperm whale grown from profile curves; swim(o, ...) beats its tail; place(o, sec, xyz, heading, pitch, roll)
  diver(), hull(), krill(), snow(), blow(), rings()      things for scale and story
  camera(p0, p1, aim0, aim1, ...) one slow move with a little hand-held sway, focused on a distance or an object
  title(), lower_third(), figure(), credit(), caption()  quiet type on its own flat layer over the picture: never blurred by the lens, never hazed
  bar(p0, p1, label)              a measured line standing in the scene (a scale bar)
  finish()                        bloom, a trace of lens fringe, vignette, grain, the type layer (run() calls it)
  in_frame()                      prints `IN FRAME:` with any type that leaves the frame (run() calls it)

Added for the_autumn_slide (interiors and data as objects; see the end of this file): trading_floor(), ticker(), screen_wall(), desk_set(),
city_window(), dark_room(), wire(), draw_on(), dot(), grow(), calendar_strip(), closes(), day_x(), wtext(), boxes(), principled(), glow(),
night(), stat(), panel(), notice(), fit().

What makes it read as filmed: one sun, water that eats light with distance, the subject backlit or side-lit and never floodlit,
things near the lens out of focus, a camera that is never perfectly still, and nothing shown closer than its model can bear.
"""
import bpy, bmesh, sys, os, json, math, random, time
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
SHOT, RW, RH, MODE, OUT = argv[0], int(argv[1]), int(argv[2]), argv[3], argv[4]; REST = argv[5:]
HERE = os.path.dirname(os.path.abspath(__file__)); STORY = os.path.dirname(HERE); BUILD = os.path.join(STORY, "build", "doc")
TIM = json.load(open(os.path.join(BUILD, "timing.json"))); CFG = json.load(open(os.path.join(HERE, "shots.json"), encoding="utf-8"))
SH = next(s for s in TIM["shots"] if s["id"] == SHOT); FPS = TIM["fps"]; NF = SH["frames"]; END = NF / FPS
L = lambda i: SH["lines"][i]["t"]
D = lambda i: SH["lines"][i]["d"]
W = lambda i, f: L(i) + D(i) * f
fr = lambda sec: sec * FPS + 1
S = bpy.context.scene
WHITE = (0.93, 0.95, 0.96, 1); SAND = (0.98, 0.80, 0.50, 1)
_F = "/usr/share/fonts/truetype/"
FONTS = {"display": _F + "noto/NotoSerifDisplay-Regular.ttf", "serif": _F + "noto/NotoSerif-Regular.ttf", "black": _F + "lato/Lato-Black.ttf",
         "bold": _F + "lato/Lato-Bold.ttf", "med": _F + "lato/Lato-Medium.ttf", "light": _F + "lato/Lato-Regular.ttf", "thin": _F + "lato/Lato-Light.ttf"}
_fonts = {}; TEXTS = []; WORLD_TEXTS = []; OV = None; LOOK = {"exposure": 0.0, "bloom": 0.25, "grain": 0.06, "vignette": 0.45, "fringe": 0.006, "saturation": 1.0, "type": 3.0}


# ---------------------------------------------------------------- basics
def setup(samples=40, blur=False):
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    r = S.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    S.frame_start, S.frame_end = 1, NF; r.image_settings.file_format = "PNG"; r.use_persistent_data = True
    _gpu(S)
    c = S.cycles; c.samples = samples; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.05; c.use_denoising = True
    try: c.denoiser = "OPENIMAGEDENOISE"; c.denoising_use_gpu = True
    except Exception as e: print("denoiser:", e)
    c.max_bounces = 6; c.diffuse_bounces = 2; c.glossy_bounces = 3; c.transmission_bounces = 6; c.volume_bounces = 0; c.transparent_max_bounces = 8
    c.sample_clamp_indirect = 3.0; c.sample_clamp_direct = 0.0; c.caustics_reflective = False; c.caustics_refractive = False
    r.use_motion_blur = bool(blur); r.motion_blur_shutter = 0.5
    try: S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    except Exception as e: print("view:", e)
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True


def _gpu(sc):
    try:
        cp = bpy.context.preferences.addons["cycles"].preferences; cp.compute_device_type = "OPTIX"; cp.get_devices()
        for d in cp.devices: d.use = d.type == "OPTIX"
        sc.cycles.device = "GPU"
    except Exception as e: print("no GPU:", e)


def K(o, path, sec, val):
    """Set a value and keyframe it at a second. path is a property name or '["custom"]'."""
    if path.startswith("["): o[path[2:-2]] = val
    else: setattr(o, path, val)
    o.keyframe_insert(path, frame=fr(sec))


def fade(o, t, a1=1.0, dur=0.6, a0=None):
    K(o, '["a"]', t, o["a"] if a0 is None else a0); K(o, '["a"]', t + dur, a1)


def show(o, t0, t1, a=1.0, dur=0.7):
    """Fade something in at t0 and out again by t1."""
    K(o, '["a"]', 0, 0.0); fade(o, t0, a, dur, 0.0); fade(o, t1 - dur, 0.0, dur, a)


def link(o, coll=None):
    (coll or S.collection).objects.link(o); return o


def mesh_obj(name, fn, mat=None, loc=(0, 0, 0), smooth=True, coll=None):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); fn(bm); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me), coll); o.location = loc; o["a"] = 1.0
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o


def light(name, kind, loc, aim, power, col=(1, 1, 1), size=1.0, spot=45, angle=1.0):
    d = bpy.data.lights.new(name, kind); d.energy = power; d.color = col
    if kind == "AREA": d.size = size
    if kind == "SPOT": d.spot_size = math.radians(spot); d.spot_blend = 0.7; d.shadow_soft_size = size
    if kind == "SUN": d.angle = math.radians(angle)
    o = link(bpy.data.objects.new(name, d)); o.location = loc
    o.rotation_euler = (Vector(aim) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def _nodes(m):
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); return nt, nt.nodes.new, nt.links.new


def emit(name, col=WHITE, strength=1.0):
    """Light-emitting ink; the object's 'a' fades it in and out."""
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m)
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tr = N("ShaderNodeBsdfTransparent"); mx = N("ShaderNodeMixShader")
    aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    em.inputs["Color"].default_value = col; em.inputs["Strength"].default_value = strength
    lk(aa.outputs["Fac"], mx.inputs[0]); lk(tr.outputs[0], mx.inputs[1]); lk(em.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
    return m


def matte(name, col, rough=0.6, spec=0.3):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col[:3], 1); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec
    return m


# ---------------------------------------------------------------- the sea from inside
def underwater(sun_el=64, sun_az=200, sun=5.0, sky=0.6, density=0.032, colour=(0.05, 0.30, 0.52), absorb=(0.04, 0.40, 0.80), shafts=1.0, cell=4.5, speed=1.0,
               surface=True, waves=0.6, anisotropy=0.55, floor=-600):
    """Open water seen from inside it. The sun stands sun_el degrees up toward compass sun_az (0 = +Y, in front of the camera: backlight).
    density sets how far you can see (0.03: shapes are gone by about 70 m; 0.06: by 35 m). shafts 0 gives even light, 1 strong shafts and dapples.
    Returns {"sun", "bg" (the sky's Background node), "water", "surface", "gobo"}; sink(h, ...) dims the light over time, as if going deeper. Deeper and darker: lower `sun` and `sky`, raise density a little, surface=False."""
    w = S.world; nt, N, lk = _nodes(w)
    out = N("ShaderNodeOutputWorld"); bg = N("ShaderNodeBackground"); sk = N("ShaderNodeTexSky")
    try: sk.sky_type = "MULTIPLE_SCATTERING"
    except Exception: pass
    try: sk.sun_disc = False; sk.sun_elevation = math.radians(sun_el); sk.sun_rotation = math.radians(sun_az)
    except Exception as e: print("sky:", e)
    bg.inputs["Strength"].default_value = 0.35 * sky; lk(sk.outputs[0], bg.inputs["Color"]); lk(bg.outputs[0], out.inputs["Surface"])
    h = {"bg": bg}
    # the water: one big homogeneous volume. Scattering gives the blue fog and the shafts, absorption takes the red out with distance
    m = bpy.data.materials.new("water"); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); v = N("ShaderNodeVolumePrincipled")
    v.inputs["Color"].default_value = (*colour, 1); v.inputs["Density"].default_value = density; v.inputs["Anisotropy"].default_value = anisotropy
    v.inputs["Absorption Color"].default_value = (*absorb, 1); lk(v.outputs[0], out.inputs["Volume"])
    def slab(bm): bmesh.ops.create_cube(bm, size=1.0)
    wv = mesh_obj("water", slab, m, loc=(0, 0, floor / 2 + 0.4), smooth=False); wv.scale = (1400, 1400, -floor + 0.8); wv.visible_shadow = False; h["water"] = wv
    # the sun, and above the surface a sheet that only shadow rays meet: its moving holes make the shafts and the dapples on backs
    a, e = math.radians(sun_az), math.radians(sun_el); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)))
    h["sun"] = light("sun", "SUN", d * 100, (0, 0, 0), sun, (1.0, 0.96, 0.88), angle=1.2)
    if shafts > 0:
        g = bpy.data.materials.new("gobo"); nt, N, lk = _nodes(g); out = N("ShaderNodeOutputMaterial"); tr = N("ShaderNodeBsdfTransparent")
        tc = N("ShaderNodeTexCoord"); big = N("ShaderNodeTexNoise"); big.noise_dimensions = "4D"; big.inputs["Scale"].default_value = 1.0 / (cell * 2.2); big.inputs["Detail"].default_value = 1.0
        vo = N("ShaderNodeTexVoronoi"); vo.voronoi_dimensions = "4D"; vo.feature = "DISTANCE_TO_EDGE"; vo.inputs["Scale"].default_value = 1.0 / (cell * 0.42)
        tm = N("ShaderNodeValue"); tm.label = "time"; h["gobo_time"] = tm
        r1 = N("ShaderNodeMapRange"); r1.interpolation_type = "SMOOTHSTEP"; r1.inputs["From Min"].default_value = 0.42; r1.inputs["From Max"].default_value = 0.62
        r2 = N("ShaderNodeMapRange"); r2.inputs["From Min"].default_value = 0.0; r2.inputs["From Max"].default_value = 0.35; r2.inputs["To Min"].default_value = 1.7; r2.inputs["To Max"].default_value = 0.35
        mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; mixv = N("ShaderNodeMapRange"); mixv.inputs["To Min"].default_value = 1.0 - shafts * 0.92; mixv.inputs["To Max"].default_value = 1.0 + shafts * 1.4
        lk(tc.outputs["Object"], big.inputs["Vector"]); lk(tc.outputs["Object"], vo.inputs["Vector"]); lk(tm.outputs[0], big.inputs["W"]); lk(tm.outputs[0], vo.inputs["W"])
        lk(big.outputs[0], r1.inputs["Value"]); lk(vo.outputs["Distance"], r2.inputs["Value"]); lk(r1.outputs[0], mu.inputs[0]); lk(r2.outputs[0], mu.inputs[1])
        lk(mu.outputs[0], mixv.inputs["Value"]); lk(mixv.outputs[0], tr.inputs["Color"]); lk(tr.outputs[0], out.inputs["Surface"])
        tm.outputs[0].default_value = 0.0; tm.outputs[0].keyframe_insert("default_value", frame=1)
        tm.outputs[0].default_value = END * 0.16 * speed; tm.outputs[0].keyframe_insert("default_value", frame=NF)
        _linear(nt)
        gp = mesh_obj("gobo", lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=700), g, loc=(0, 0, 3.0), smooth=False)
        gp.visible_camera = gp.visible_diffuse = gp.visible_glossy = gp.visible_transmission = gp.visible_volume_scatter = False; h["gobo"] = gp
    if surface:
        # the surface from below: water-to-air glass that lets shadow rays straight through. Looking up you get the bright window of sky, around it the mirror of the deep
        sm = bpy.data.materials.new("surface"); nt, N, lk = _nodes(sm); out = N("ShaderNodeOutputMaterial"); gl = N("ShaderNodeBsdfGlass"); tr = N("ShaderNodeBsdfTransparent")
        mx = N("ShaderNodeMixShader"); lp = N("ShaderNodeLightPath"); gl.inputs["IOR"].default_value = 1.33; gl.inputs["Roughness"].default_value = 0.02
        lk(lp.outputs["Is Shadow Ray"], mx.inputs[0]); lk(gl.outputs[0], mx.inputs[1]); lk(tr.outputs[0], mx.inputs[2]); lk(mx.outputs[0], out.inputs["Surface"])
        h["surface"] = _ocean("surface", sm, waves=waves, size=160, repeat=5, res=10, flip=True)
    return h


def sink(h, t0, t1, to=0.15):
    """Dim the sun and the sky of underwater() from second t0 to t1 down to a fraction of what they were: the shot goes deeper."""
    sun = h["sun"].data; e = sun.energy; st = h["bg"].inputs["Strength"]; v = st.default_value
    for t, k in ((t0, 1.0), (t1, to)):
        sun.energy = e * k; sun.keyframe_insert("energy", frame=fr(t)); st.default_value = v * k; st.keyframe_insert("default_value", frame=fr(t))


def _linear(idblock):
    """Make an id's keyframes run straight (Blender eases them by default). Works with Blender 5's layered actions."""
    try:
        act = idblock.animation_data.action
        for layer in act.layers:
            for strip in layer.strips:
                for slot in act.slots:
                    cb = strip.channelbag(slot)
                    for fc in (cb.fcurves if cb else []):
                        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    except Exception as e: print("linear:", e)


linear = _linear


def _ocean(name, mat, waves=1.0, size=200, repeat=3, res=12, flip=False, wind=6.0, chop=1.0, seed=1):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(name, me)); me.materials.append(mat); o["a"] = 1.0
    md = o.modifiers.new("ocean", "OCEAN"); md.geometry_mode = "GENERATE"; md.spatial_size = int(size); md.size = 1.0; md.repeat_x = md.repeat_y = repeat
    md.resolution = res; md.wave_scale = waves; md.choppiness = chop; md.wind_velocity = wind; md.wave_scale_min = 0.02; md.random_seed = seed; md.use_normals = False
    md.time = 0.0; md.keyframe_insert("time", frame=1); md.time = END; md.keyframe_insert("time", frame=NF); _linear(o)
    o.location = (-size * repeat / 2, -size * repeat / 2, 0)
    for p in me.polygons: p.use_smooth = True
    sm = o.modifiers.new("smooth", "NODES") if False else None
    o.visible_shadow = not flip
    try: bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shade_smooth(); o.select_set(False)
    except Exception as e: print("shade:", e)
    return o


def snow(n=1600, box=((-14, -4, -22), (14, 45, -1)), size=(0.003, 0.009), seed=2, drift=(0.25, 0.0, -0.12), glow=0.0, col=(0.45, 0.55, 0.6)):
    """Marine snow: specks hanging in the water through a box, drifting slowly. Near the lens they go to soft discs, in a shaft they sparkle."""
    rnd = random.Random(seed); (x0, y0, z0), (x1, y1, z1) = box
    def fn(bm):
        for _ in range(n):
            c = Vector((rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(z0, z1))); r = rnd.uniform(*size) * (1 + 2 * (rnd.random() ** 6))
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r, matrix=Matrix.Translation(c))
    m = bpy.data.materials.new("snow"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = 0.9; b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = glow
    o = mesh_obj("snow", fn, m, smooth=False); o.visible_shadow = False
    K(o, "location", 0, (0, 0, 0)); K(o, "location", END, tuple(v * END for v in drift)); _linear(o)
    return o


# ---------------------------------------------------------------- the sea from above
def open_sea(sun_el=4.0, sun_az=0.0, strength=0.05, waves=0.5, wind=6.0, air=1.0, dust=2.5, ozone=1.0, sun_size=1.1, sun_power=0.15, chop=1.2, colour=(0.004, 0.022, 0.035)):
    """The open ocean under a low sun (sun_az 0 = straight ahead of a camera looking along +Y, so the water glitters toward the lens).
    Returns {"sea", "far", "sky"}. Keep the camera 1.5 to 6 m up; long lenses hide the repeat of the waves."""
    w = S.world; nt, N, lk = _nodes(w); out = N("ShaderNodeOutputWorld"); bg = N("ShaderNodeBackground"); sk = N("ShaderNodeTexSky")
    try: sk.sky_type = "MULTIPLE_SCATTERING"
    except Exception: pass
    try:
        sk.sun_disc = True; sk.sun_elevation = math.radians(sun_el); sk.sun_rotation = math.radians(sun_az); sk.sun_size = math.radians(sun_size)
        sk.sun_intensity = sun_power; sk.air_density = air; sk.aerosol_density = dust; sk.ozone_density = ozone
    except Exception as e: print("sky:", e)
    bg.inputs["Strength"].default_value = strength; lk(sk.outputs[0], bg.inputs["Color"]); lk(bg.outputs[0], out.inputs["Surface"])
    m = bpy.data.materials.new("sea"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*colour, 1); b.inputs["Roughness"].default_value = 0.035; b.inputs["IOR"].default_value = 1.33
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 3.0
    tm = N("ShaderNodeValue"); bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.05
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(tm.outputs[0], nz.inputs["W"]); lk(nz.outputs[0], bp.inputs["Height"]); lk(bp.outputs[0], b.inputs["Normal"])
    tm.outputs[0].default_value = 0.0; tm.outputs[0].keyframe_insert("default_value", frame=1); tm.outputs[0].default_value = END * 0.5; tm.outputs[0].keyframe_insert("default_value", frame=NF); _linear(nt)
    sea = _ocean("sea", m, waves=waves, size=70, repeat=9, res=16, wind=wind, chop=chop)
    def ring(bm):                                                       # flat water from the edge of the waves to the horizon
        bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=60000)
    far = mesh_obj("far", ring, m, loc=(0, 0, -0.35), smooth=False)
    return {"sea": sea, "far": far, "sky": sk, "bg": bg}


def blow(loc, t, height=9.0, lean=(0.6, 0.0), life=3.6, density=1.2, col=(1.0, 0.95, 0.9), glow=1.0, glow_col=(1.0, 0.8, 0.55)):
    """A whale's breath: a column of mist that shoots up at second t, drifts down wind and thins away. Backlight it.
    glow is the light the mist holds itself: raise it until the blow just reads against the sky, no further."""
    m = bpy.data.materials.new("blow"); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); v = N("ShaderNodeVolumePrincipled")
    tc = N("ShaderNodeTexCoord"); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.6; nz.inputs["Detail"].default_value = 4.0
    gr = N("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"; mp = N("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, -1); mp.inputs["Scale"].default_value = (2, 2, 2)
    r1 = N("ShaderNodeMapRange"); r1.inputs["From Min"].default_value = 0.38; r1.inputs["From Max"].default_value = 0.7
    mu = N("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu2 = N("ShaderNodeMath"); mu2.operation = "MULTIPLY"; aa = N("ShaderNodeAttribute"); aa.attribute_type = "OBJECT"; aa.attribute_name = "a"
    mu3 = N("ShaderNodeMath"); mu3.operation = "MULTIPLY"; mu3.inputs[1].default_value = density
    lk(tc.outputs["Object"], nz.inputs["Vector"]); lk(nz.outputs[0], r1.inputs["Value"]); lk(tc.outputs["Generated"], mp.inputs["Vector"]); lk(mp.outputs[0], gr.inputs[0])
    lk(r1.outputs[0], mu.inputs[0]); lk(gr.outputs["Fac"], mu.inputs[1]); lk(mu.outputs[0], mu2.inputs[0]); lk(aa.outputs["Fac"], mu2.inputs[1]); lk(mu2.outputs[0], mu3.inputs[0])
    mu4 = N("ShaderNodeMath"); mu4.operation = "MULTIPLY"; mu4.inputs[1].default_value = glow; lk(mu2.outputs[0], mu4.inputs[0]); lk(mu4.outputs[0], v.inputs["Emission Strength"])
    v.inputs["Emission Color"].default_value = (*glow_col, 1)                # mist against a bright sky only shows if it holds a little light of its own
    lk(mu3.outputs[0], v.inputs["Density"]); v.inputs["Color"].default_value = (*col, 1); v.inputs["Anisotropy"].default_value = 0.7; lk(v.outputs[0], out.inputs["Volume"])
    o = mesh_obj("blow", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0), m, loc=loc); o.visible_shadow = False
    x, y, z = loc; w0 = height * 0.07
    K(o, "scale", 0, (0.01, 0.01, 0.01)); K(o, '["a"]', 0, 0.0)
    K(o, "scale", t, (w0, w0, 0.2)); K(o, "location", t, (x, y, z)); K(o, '["a"]', t, 0.0)
    K(o, '["a"]', t + 0.12, 1.0)
    K(o, "scale", t + 0.55, (height * 0.13, height * 0.13, height * 0.52)); K(o, "location", t + 0.55, (x + lean[0] * 0.3, y + lean[1] * 0.3, z + height * 0.48))
    K(o, '["a"]', t + 0.9, 0.85)
    K(o, "scale", t + life, (height * 0.34, height * 0.34, height * 0.62)); K(o, "location", t + life, (x + lean[0] * life, y + lean[1] * life, z + height * 0.5)); K(o, '["a"]', t + life, 0.0)
    return o


# ---------------------------------------------------------------- animals and things
def _cr(pts, s):
    """Catmull-Rom through rows of (s, a, b, ...): the values at s."""
    n = len(pts); i = max(1, min(n - 1, next((k for k in range(1, n) if pts[k][0] >= s), n - 1)))
    p0, p1, p2, p3 = pts[max(0, i - 2)], pts[i - 1], pts[i], pts[min(n - 1, i + 1)]
    t = 0.0 if p2[0] == p1[0] else (s - p1[0]) / (p2[0] - p1[0]); out = []
    for k in range(1, len(p1)):
        a, b, c, d = p0[k], p1[k], p2[k], p3[k]
        v = 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3)
        out.append(min(max(v, min(b, c) - 0.15 * abs(c - b)), max(b, c) + 0.15 * abs(c - b)))
    return out


# rows of (s along the body from snout 0 to tail 1, back height, belly depth, half width), all as fractions of the length
WHALES = {
    "blue": dict(length=27.0, body=[(0, .003, .008, .012), (.02, .012, .030, .040), (.07, .022, .058, .062), (.14, .034, .078, .072), (.20, .046, .086, .076), (.30, .056, .086, .076),
                                    (.42, .060, .076, .070), (.55, .058, .058, .058), (.68, .050, .040, .042), (.80, .038, .026, .024), (.90, .026, .018, .012), (.97, .017, .013, .008), (1.0, .010, .010, .012)],
                 flipper=dict(at=.27, length=.13, chord=.036, sweep=.55, down=.45), fluke=dict(span=.125, chord=.085, sweep=.55), dorsal=dict(at=.76, height=.014, chord=.035),
                 top=(0.115, 0.17, 0.21), belly=(0.30, 0.38, 0.42), mottle=0.55, grooves=1.0, power=2.4),
    "humpback": dict(length=14.0, body=[(0, .006, .008, .014), (.04, .030, .046, .050), (.12, .050, .092, .086), (.22, .070, .126, .106), (.35, .090, .130, .110), (.50, .094, .104, .094),
                                        (.65, .078, .070, .064), (.80, .052, .040, .031), (.92, .030, .024, .014), (1.0, .013, .013, .015)],
                     flipper=dict(at=.29, length=.30, chord=.060, sweep=.30, down=.35), fluke=dict(span=.165, chord=.105, sweep=.50), dorsal=dict(at=.66, height=.026, chord=.060),
                     top=(0.035, 0.04, 0.05), belly=(0.55, 0.57, 0.58), flipper_col=(0.22, 0.24, 0.25), mottle=0.3, grooves=1.0, power=2.2),
    "sperm": dict(length=16.0, body=[(0, .040, .034, .030), (.012, .082, .066, .060), (.05, .104, .084, .074), (.15, .114, .090, .080), (.30, .118, .100, .086), (.42, .114, .104, .090),
                                     (.55, .100, .090, .080), (.70, .074, .060, .050), (.85, .044, .034, .021), (.95, .025, .020, .012), (1.0, .013, .013, .015)],
                  flipper=dict(at=.33, length=.085, chord=.050, sweep=.35, down=.5), fluke=dict(span=.14, chord=.10, sweep=.35), dorsal=dict(at=.66, height=.022, chord=.085),
                  top=(0.07, 0.07, 0.075), belly=(0.16, 0.16, 0.165), mottle=0.4, grooves=0.0, power=3.2),
}


def _fin(bm, root, span, chord_dir, normal, length, chord, sweep, thick=0.10, n=10, m=12, tip=0.12, bend=0.0, mark=None):
    """A fin, flipper or fluke blade: elliptical sections along a swept, tapering span. Its root is left open inside the body."""
    span, chord_dir, normal = Vector(span).normalized(), Vector(chord_dir).normalized(), Vector(normal).normalized(); rings = []
    for i in range(n + 1):
        t = i / n; c = chord * (0.72 + 0.5 * math.sin(math.pi * min(1.0, t * 1.15) * 0.9)) * (1 - t ** 3 * (1 - tip)) * (1.0 - 0.25 * t)
        ctr = Vector(root) + span * (length * t) - chord_dir * (sweep * length * t ** 1.5) + normal * (bend * length * t * t)
        rings.append([bm.verts.new(ctr + chord_dir * (c / 2 * math.cos(2 * math.pi * k / m)) + normal * (thick * c / 2 * math.sin(2 * math.pi * k / m) * (1 - 0.5 * t))) for k in range(m)])
        if mark:
            for v in rings[-1]: v[mark[0]] = mark[1]
    for a, b in zip(rings, rings[1:]):
        for k in range(m): bm.faces.new((a[k], a[(k + 1) % m], b[(k + 1) % m], b[k]))
    bm.faces.new(rings[-1])


def skin(name, top, belly, mottle=0.5, grooves=1.0, wet=0.5, scale=1.0, flipper=None):
    """Whale skin: dark back shading to a pale belly, blotches, fine scratches in the gloss, long throat grooves by bump."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes.new; lk = nt.links.new
    b = next(x for x in nt.nodes if x.type == "BSDF_PRINCIPLED"); tc = N("ShaderNodeTexCoord"); sx = N("ShaderNodeSeparateXYZ"); lk(tc.outputs["Generated"], sx.inputs[0])
    cs = N("ShaderNodeMapRange"); cs.interpolation_type = "SMOOTHSTEP"; cs.inputs["From Min"].default_value = 0.30; cs.inputs["From Max"].default_value = 0.56; lk(sx.outputs["Z"], cs.inputs["Value"])
    base0 = N("ShaderNodeMix"); base0.data_type = "RGBA"; base0.inputs[6].default_value = (*belly, 1); base0.inputs[7].default_value = (*top, 1); lk(cs.outputs[0], base0.inputs[0])
    fa = N("ShaderNodeAttribute"); fa.attribute_name = "fin"; f1 = N("ShaderNodeMapRange"); f1.inputs["From Max"].default_value = 1.0; lk(fa.outputs["Fac"], f1.inputs["Value"])     # any fin
    f2 = N("ShaderNodeMapRange"); f2.inputs["From Min"].default_value = 1.0; f2.inputs["From Max"].default_value = 2.0; lk(fa.outputs["Fac"], f2.inputs["Value"])                    # the flippers
    bf = N("ShaderNodeMix"); bf.data_type = "RGBA"; bf.inputs[7].default_value = (*top, 1); lk(f1.outputs[0], bf.inputs[0]); lk(base0.outputs[2], bf.inputs[6])
    base = N("ShaderNodeMix"); base.data_type = "RGBA"; base.inputs[7].default_value = (*(flipper or top), 1); lk(f2.outputs[0], base.inputs[0]); lk(bf.outputs[2], base.inputs[6])
    mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (14 * scale, 4 * scale, 4 * scale); lk(tc.outputs["Generated"], mp.inputs[0])
    n1 = N("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = 3.0; n1.inputs["Detail"].default_value = 6.0; n1.inputs["Roughness"].default_value = 0.65; lk(mp.outputs[0], n1.inputs["Vector"])
    r1 = N("ShaderNodeMapRange"); r1.inputs["From Min"].default_value = 0.35; r1.inputs["From Max"].default_value = 0.7; r1.inputs["To Min"].default_value = 1.0 - 0.45 * mottle; r1.inputs["To Max"].default_value = 1.0 + 0.9 * mottle
    lk(n1.outputs[0], r1.inputs["Value"]); mul = N("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    lk(base.outputs[2], mul.inputs[6]); lk(r1.outputs[0], mul.inputs[7]); lk(mul.outputs[2], b.inputs["Base Color"])
    n2 = N("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 40.0; n2.inputs["Detail"].default_value = 4.0; lk(mp.outputs[0], n2.inputs["Vector"])
    rr = N("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = wet * 0.7; rr.inputs["To Max"].default_value = min(1.0, wet * 1.9); lk(n2.outputs[0], rr.inputs["Value"]); lk(rr.outputs[0], b.inputs["Roughness"])
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.02; lk(n2.outputs[0], bp.inputs["Height"])
    if grooves:
        wv = N("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Y"; wv.inputs["Scale"].default_value = 26.0; wv.inputs["Distortion"].default_value = 0.4; lk(tc.outputs["Generated"], wv.inputs["Vector"])
        gm = N("ShaderNodeMapRange"); gm.interpolation_type = "SMOOTHSTEP"; gm.inputs["From Min"].default_value = 0.46; gm.inputs["From Max"].default_value = 0.34; lk(sx.outputs["Z"], gm.inputs["Value"])
        gx = N("ShaderNodeMapRange"); gx.interpolation_type = "SMOOTHSTEP"; gx.inputs["From Min"].default_value = 0.42; gx.inputs["From Max"].default_value = 0.52; lk(sx.outputs["X"], gx.inputs["Value"])
        g1 = N("ShaderNodeMath"); g1.operation = "MULTIPLY"; lk(gm.outputs[0], g1.inputs[0]); lk(gx.outputs[0], g1.inputs[1])
        g0 = N("ShaderNodeMath"); g0.operation = "SUBTRACT"; g0.use_clamp = True; g0.inputs[0].default_value = 1.0; lk(f1.outputs[0], g0.inputs[1])
        g3 = N("ShaderNodeMath"); g3.operation = "MULTIPLY"; lk(g1.outputs[0], g3.inputs[0]); lk(g0.outputs[0], g3.inputs[1])
        g2 = N("ShaderNodeMath"); g2.operation = "MULTIPLY"; lk(g3.outputs[0], g2.inputs[0]); lk(wv.outputs["Fac"], g2.inputs[1])
        b2 = N("ShaderNodeBump"); b2.inputs["Strength"].default_value = 0.9 * grooves; b2.inputs["Distance"].default_value = 0.06; lk(g2.outputs[0], b2.inputs["Height"]); lk(bp.outputs[0], b2.inputs["Normal"]); bp = b2
    lk(bp.outputs[0], b.inputs["Normal"]); b.inputs["Specular IOR Level"].default_value = 0.3
    return m


def whale(kind="blue", length=None, name=None, mat=None, tint=1.0, detail=1):
    """A whale grown from profile curves: +X is forward, its middle at the origin. kind: blue, humpback, sperm (WHALES holds the shapes; add your own).
    Built to be seen as a shape in the water: side on, from below or against the light, not in close-up. swim() beats the tail.
    tint darkens the skin (0.4 for a silhouette); detail 0 skips the smoothing for whales far away (faster frames)."""
    sp = WHALES[kind]; Lg = float(length or sp["length"]); body = sp["body"]; NS, NR = 84, 32
    def fn(bm):
        rings = []; fl = bm.verts.layers.float.new("fin")                  # 0 on the body, 1 on flukes and dorsal, 2 on flippers: the skin reads it
        for i in range(NS):
            s = 0.5 - 0.5 * math.cos(math.pi * i / (NS - 1)); s = 0.004 + s * 0.996; top, bot, wd = _cr(body, s); x = Lg * (0.5 - s); ring = []
            for k in range(NR):
                a = 2 * math.pi * k / NR; ca, sa = math.cos(a), math.sin(a); p = 2.0 / sp["power"]
                y = wd * Lg * math.copysign(abs(ca) ** p, ca); z = (top if sa > 0 else bot) * Lg * math.copysign(abs(sa) ** p, sa)
                if kind == "sperm" and sa < 0: y *= 1.0 - 0.45 * abs(sa) * max(0.0, 1 - s / 0.3)          # a narrow underslung jaw
                ring.append(bm.verts.new((x, y, z)))
            rings.append(ring)
        for a, b in zip(rings, rings[1:]):
            for k in range(NR): bm.faces.new((a[k], a[(k + 1) % NR], b[(k + 1) % NR], b[k]))
        nose = bm.verts.new((Lg * 0.5 + body[0][3] * Lg * 0.35, 0, (body[0][1] - body[0][2]) * Lg * 0.5))
        for k in range(NR): bm.faces.new((nose, rings[0][(k + 1) % NR], rings[0][k]))
        bm.faces.new(rings[-1])
        f = sp["fluke"]; xt = Lg * (0.5 - 0.985)
        for sgn in (1, -1): _fin(bm, (xt, 0, 0), (-0.12, sgn, 0), (1, 0, 0), (0, 0, 1), f["span"] * Lg, f["chord"] * Lg, f["sweep"], thick=0.11, tip=0.08, mark=(fl, 1.0))
        p = sp["flipper"]; top, bot, wd = _cr(body, p["at"]); xf = Lg * (0.5 - p["at"])
        for sgn in (1, -1):
            _fin(bm, (xf, sgn * wd * Lg * 0.62, -bot * Lg * 0.55), (-0.30, sgn * 0.85, -p["down"]), (1, 0, 0.12), (0, sgn * 0.45, 1), p["length"] * Lg, p["chord"] * Lg, p["sweep"], thick=0.16, tip=0.2,
                 bend=-0.08 if kind == "humpback" else 0.0, mark=(fl, 2.0))
        dd = sp["dorsal"]; top, bot, wd = _cr(body, dd["at"])
        _fin(bm, (Lg * (0.5 - dd["at"]), 0, top * Lg * 0.9), (-0.55, 0, 1), (1, 0, 0), (0, 1, 0), dd["height"] * Lg * 1.6, dd["chord"] * Lg, 0.8, thick=0.22, n=6, tip=0.15, mark=(fl, 1.0))
    o = mesh_obj(name or kind, fn, mat or skin(kind + "_skin", tuple(c * tint for c in sp["top"]), tuple(c * tint for c in sp["belly"]), sp["mottle"], sp["grooves"], flipper=tuple(c * tint for c in sp["flipper_col"]) if sp.get("flipper_col") else None))
    sd = o.modifiers.new("sub", "SUBSURF"); sd.levels = detail; sd.render_levels = detail
    o.shape_key_add(name="Basis"); k1 = o.shape_key_add(name="beat"); k2 = o.shape_key_add(name="wave"); k1.slider_min = k2.slider_min = -1.0
    for v in o.data.vertices:
        s = 0.5 - v.co.x / Lg; u = min(max((s - 0.30) / 0.70, 0.0), 1.3)
        for kb, dz, sl in ((k1, 0.085 * Lg * u ** 2.2, 0.085 * 2.2 * u ** 1.2 / 0.70), (k2, 0.045 * Lg * math.sin(math.pi * min(u, 1.15)) * u, 0.045 * (math.pi * math.cos(math.pi * min(u, 1.15)) * u + math.sin(math.pi * min(u, 1.15))) / 0.70)):
            kb.data[v.index].co = (v.co.x + v.co.z * sl, v.co.y, v.co.z + dz)
    o["length"] = Lg
    return o


def swim(o, t0=0.0, t1=None, period=5.0, amp=0.6, phase=0.0):
    """Beat the tail from t0 to t1: one up-and-down every `period` seconds. A big whale cruising is slow: 4 to 7 s. amp 1 is a hard push."""
    t1 = END if t1 is None else t1; kb = o.data.shape_keys.key_blocks; t = t0
    while t <= t1 + 0.2:
        a = 2 * math.pi * (t / period) + phase
        kb["beat"].value = amp * math.sin(a); kb["beat"].keyframe_insert("value", frame=fr(t)); kb["wave"].value = amp * 0.6 * math.cos(a); kb["wave"].keyframe_insert("value", frame=fr(t)); t += period / 10.0


def place(o, sec, loc, heading=0.0, pitch=0.0, roll=0.0):
    """Key where a thing is and which way it points: heading 0 swims along +X, 90 along +Y (away from the camera); pitch up is positive."""
    o.rotation_mode = "XYZ"; K(o, "location", sec, loc); K(o, "rotation_euler", sec, (math.radians(roll), math.radians(-pitch), math.radians(heading)))


def glide(o, p0, p1, heading=None, pitch=0.0, roll=0.0, t0=0.0, t1=None):
    """A straight, steady passage from p0 to p1 over the shot (heading taken from the path when not given)."""
    t1 = END if t1 is None else t1; d = Vector(p1) - Vector(p0)
    hd = math.degrees(math.atan2(d.y, d.x)) if heading is None else heading
    if pitch is None: pitch = math.degrees(math.atan2(d.z, math.hypot(d.x, d.y)))
    place(o, t0, p0, hd, pitch, roll); place(o, t1, p1, hd, pitch, roll); _linear(o)


def diver(name="diver"):
    """A scuba diver about 1.8 m long, swimming along +X: for scale, far away. Never show it close."""
    def fn(bm):
        def blob(c, r, s):
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0, matrix=Matrix.Translation(c) @ Matrix.Diagonal((*[r * k for k in s], 1)))
        blob((0.55, 0, 0.02), 0.115, (1, 1, 1)); blob((0.18, 0, 0), 0.17, (1.9, 1.0, 0.75)); blob((0.12, 0, 0.17), 0.1, (2.6, 0.9, 0.9))      # head, trunk, tank
        for sy in (0.09, -0.09):
            blob((-0.42, sy, 0.0), 0.075, (4.2, 1, 1)); blob((-0.98, sy, -0.03), 0.06, (3.6, 1.7, 0.35))                                         # leg, fin
            blob((0.5, sy * 2.4, -0.1), 0.05, (3.6, 1, 1))                                                                                        # arm
    return mesh_obj(name, fn, matte("neoprene", (0.02, 0.02, 0.022), 0.55))


def bubbles(loc, n=40, rise=6.0, spread=0.5, seed=3):
    """A loose column of bubbles climbing from a point over the shot."""
    rnd = random.Random(seed)
    def fn(bm):
        for _ in range(n):
            c = Vector((rnd.gauss(0, spread * 0.4), rnd.gauss(0, spread * 0.4), rnd.uniform(0, rise))); c.x += c.z * 0.06
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=rnd.uniform(0.015, 0.05), matrix=Matrix.Translation(c))
    m = bpy.data.materials.new("bubble"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (0.9, 0.97, 1, 1); b.inputs["Roughness"].default_value = 0.1; b.inputs["Emission Color"].default_value = (0.7, 0.9, 1, 1); b.inputs["Emission Strength"].default_value = 0.3
    o = mesh_obj("bubbles", fn, m, loc=loc); o.visible_shadow = False; return o


def hull(length=58.0, beam=9.5, draft=4.5, name="hull"):
    """A ship's hull sitting in the surface, for looking up at from below: a dark shape in the bright window."""
    def fn(bm):
        NS, NR = 40, 16; rings = []
        for i in range(NS):
            s = i / (NS - 1); x = length * (s - 0.5)
            w = beam / 2 * ((0.5 + 0.5 * math.sin(math.pi / 2 * s / 0.3)) if s < 0.3 else 1.0 if s < 0.58 else max(0.03, math.cos(math.pi / 2 * (s - 0.58) / 0.42)) ** 0.75)
            dr = draft * (0.6 + 0.4 * min(1.0, s / 0.25)) * (1.0 if s < 0.8 else 0.55 + 0.45 * (1 - s) / 0.2); ring = []
            for k in range(NR):
                a = math.pi * k / (NR - 1); ring.append(bm.verts.new((x, w * math.copysign(abs(math.cos(a)) ** 0.6, math.cos(a)), -dr * math.sin(a) ** 0.55)))
            top = [bm.verts.new((x, w * 1.03, 2.5)), bm.verts.new((x, -w * 1.03, 2.5))]; rings.append([top[0]] + ring + [top[1]])
        n = len(rings[0])
        for a, b in zip(rings, rings[1:]):
            for k in range(n): bm.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
        bm.faces.new(rings[0]); bm.faces.new(rings[-1])
    return mesh_obj(name, fn, matte("hull", (0.035, 0.02, 0.016), 0.7))


def krill(n=3500, centre=(0, 8, -6), radius=(5, 4, 2.2), size=0.05, seed=5, col=(1.0, 0.42, 0.26)):
    """A swarm of krill: thousands of small pale-orange bodies in a loose cloud that drifts and turns a little."""
    rnd = random.Random(seed)
    def fn(bm):
        for _ in range(n):
            g = Vector((rnd.gauss(0, 0.45), rnd.gauss(0, 0.45), rnd.gauss(0, 0.45))); c = Vector((g.x * radius[0], g.y * radius[1], g.z * radius[2]))
            rot = Matrix.Rotation(rnd.uniform(-0.7, 0.7), 4, "Y") @ Matrix.Rotation(rnd.uniform(-0.6, 0.6) + 0.3, 4, "Z"); k = size * rnd.uniform(0.7, 1.2)
            bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0, matrix=Matrix.Translation(c) @ rot @ Matrix.Diagonal((k * 0.5, k * 0.11, k * 0.13, 1)))
    m = bpy.data.materials.new("krill"); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = 0.35; b.inputs["Subsurface Weight"].default_value = 0.0
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = 0.08
    o = mesh_obj("krill", fn, m, loc=centre, smooth=False); o.visible_shadow = False
    K(o, "rotation_euler", 0, (0, 0, 0)); K(o, "rotation_euler", END, (0.05, 0.03, 0.22)); K(o, "location", 0, centre); K(o, "location", END, (centre[0] + 0.8, centre[1], centre[2] + 0.3)); _linear(o)
    return o


def rings(centre, t0, t1, n=5, reach=30.0, every=1.1, toward=None, col=(0.75, 0.95, 1.0, 1), strength=0.9, width=0.012, a=0.4):
    """Sound made visible: thin rings that grow out from a point and fade, one every `every` seconds. They face the camera (or `toward`)."""
    m = emit("ring", col, strength); out = []; t = t0; i = 0
    while t < t1 and i < 40:
        def fn(bm): bmesh.ops.create_circle(bm, cap_ends=False, segments=128, radius=1.0)
        me = bpy.data.meshes.new("ring"); bm = bmesh.new(); r = bmesh.ops.create_circle(bm, cap_ends=False, segments=160, radius=1.0)
        e = bmesh.ops.extrude_edge_only(bm, edges=bm.edges[:]); vs = [v for v in e["geom"] if isinstance(v, bmesh.types.BMVert)]
        for v in vs: v.co *= 1.0 + width
        bm.to_mesh(me); bm.free(); o = link(bpy.data.objects.new("ring", me)); me.materials.append(m); o["a"] = 0.0; o.location = centre; o.visible_shadow = False
        tk = o.constraints.new("TRACK_TO"); tk.target = toward or S.camera; tk.track_axis = "TRACK_Z"; tk.up_axis = "UP_Y"
        life = reach / (reach / (every * n))                                                   # each ring lives n beats
        K(o, "scale", t, (0.3, 0.3, 0.3)); K(o, "scale", t + life, (reach, reach, reach)); K(o, '["a"]', 0, 0.0); K(o, '["a"]', t, 0.0); K(o, '["a"]', t + 0.25, a); K(o, '["a"]', t + life, 0.0)
        _linear(o); out.append(o); t += every; i += 1
    return out


# ---------------------------------------------------------------- the camera
def camera(p0, p1, aim0, aim1=None, lens=35, fstop=2.8, focus=None, shake=0.03, ease=False, clip=(0.1, 100000)):
    """The one move of the shot: a steady drift from p0 to p1 looking at a point that may drift too, with a slow hand-held sway (shake, in metres
    at the camera; 0 for a tripod). focus: an object to hold sharp, a distance in metres, or None for the aim point."""
    cd = bpy.data.cameras.new("cam"); cd.lens = lens; cd.clip_start, cd.clip_end = clip; cd.sensor_width = 36
    c = link(bpy.data.objects.new("cam", cd)); S.camera = c; e = link(bpy.data.objects.new("aim", None)); aim1 = aim1 or aim0
    rnd = random.Random(hash(SHOT) % 1000); ph = [rnd.uniform(0, 6.28) for _ in range(12)]; step = 6
    def sway(t, k, amp): return amp * (0.6 * math.sin(t * 0.9 + ph[k]) + 0.3 * math.sin(t * 2.3 + ph[k + 3]) + 0.1 * math.sin(t * 5.1 + ph[k + 6]))
    for f in list(range(1, NF + 1, step)) + [NF]:
        t = (f - 1) / FPS; u = t / END; u = u * u * (3 - 2 * u) if ease else u
        c.location = Vector(p0).lerp(Vector(p1), u) + Vector((sway(t, 0, shake), sway(t, 1, shake * 0.5), sway(t, 2, shake))); c.keyframe_insert("location", frame=f)
        dist = (Vector(aim0) - Vector(p0)).length * 0.012
        e.location = Vector(aim0).lerp(Vector(aim1), u) + Vector((sway(t * 1.3, 3, shake * dist * 8), 0, sway(t * 1.1, 4, shake * dist * 8))); e.keyframe_insert("location", frame=f)
    tk = c.constraints.new("TRACK_TO"); tk.target = e; tk.track_axis = "TRACK_NEGATIVE_Z"; tk.up_axis = "UP_Y"
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    if focus is None: cd.dof.focus_object = e
    elif isinstance(focus, (int, float)): cd.dof.focus_distance = float(focus)
    else: cd.dof.focus_object = focus
    return c


# ---------------------------------------------------------------- type: a flat layer over the picture
def _overlay():
    """A second scene, 16 x 9 units seen straight on, holding the type. finish() lays it over the picture after the lens effects."""
    global OV
    if OV: return OV
    OV = bpy.data.scenes.new("type"); r = OV.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage = RW, RH, 100; r.fps = FPS
    r.film_transparent = True; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
    try: OV.view_settings.view_transform = "Standard"
    except Exception as e: print("type view:", e)
    OV.frame_start, OV.frame_end = 1, NF; _gpu(OV); c = OV.cycles; c.samples = 12; c.use_adaptive_sampling = False; c.use_denoising = False; c.max_bounces = 0
    c.transparent_max_bounces = 4; c.pixel_filter_type = "BLACKMAN_HARRIS"
    w = bpy.data.worlds.new("typeworld"); OV.world = w; w.use_nodes = True; next(n for n in w.node_tree.nodes if n.type == "BACKGROUND").inputs[1].default_value = 0.0
    cd = bpy.data.cameras.new("typecam"); cd.type = "ORTHO"; cd.ortho_scale = 16.0; co = bpy.data.objects.new("typecam", cd); OV.collection.objects.link(co); co.location = (0, 0, 10); OV.camera = co
    OV["ink"] = {}
    return OV


def _ink(col):
    key = "ink_%.2f_%.2f_%.2f" % tuple(col[:3]); m = bpy.data.materials.get(key)
    return m or _named(emit(key, col, 1.0), key)


def _named(m, name):
    m.name = name; return m


def _font(font):
    if font not in _fonts:
        try: _fonts[font] = bpy.data.fonts.load(FONTS[font])
        except Exception: _fonts[font] = None                              # not on this computer: Blender's own font
    return _fonts[font]


def text(body, x, y, size=0.3, font="med", col=WHITE, ax="LEFT", ay="BOTTOM_BASELINE", space=1.0, a=0.0, check=True):
    """Type on the flat layer. The frame is 16 wide and 9 high with (0, 0) in the middle; keep inside x ±7.4, y ±4.1. size is the cap height, roughly."""
    if font in ("display", "serif"): body = body.replace("\u2212", "\u2013")      # the Noto serifs have no minus sign (an empty box): an en dash stands in
    ov = _overlay(); cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space
    f = _font(font)
    if f: cu.font = f
    o = bpy.data.objects.new("T_" + body[:18], cu); ov.collection.objects.link(o); o.location = (x, y, 0.002 * (len(TEXTS) % 200)); cu.materials.append(_ink(col)); o["a"] = float(a)
    if check: TEXTS.append(o)
    return o


def rule(x, y, w, h=0.012, col=WHITE, a=0.0):
    """A thin line or bar on the flat layer, from (x, y) to the right and up."""
    ov = _overlay(); me = bpy.data.meshes.new("rule"); bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("rule", me); ov.collection.objects.link(o); o.scale = (w, h, 1); o.location = (x + w / 2, y + h / 2, 0.5); me.materials.append(_ink(col)); o["a"] = float(a); return o


def scrim(t0, t1, a=0.5, dur=0.8):
    """Dim the whole picture under the type between two times (a title over a bright sky needs it)."""
    o = rule(-9, -5, 18, 10, (0, 0, 0, 1)); o.location.z = -1.0; show(o, t0, t1, a, dur); return o


def title(big, small=None, hook=None, t0=0.4, t1=None, y=0.75, size=1.5, dim=0.45):
    """The opening card: the title big across the frame, a subtitle under a thin rule, the hook below. On by half a second in, gone by t1.
    dim darkens the picture under it (0 to leave it alone)."""
    t1 = END if t1 is None else t1; out = []
    if dim: scrim(t0 - 0.3, t1 + 0.3, dim)
    a = text(big.upper(), 0, y, size, "display", ax="CENTER", space=1.08); out.append(a)
    bpy.context.view_layer.update(); OV.view_layers[0].update(); wd = a.dimensions.x
    if wd > 14.2: a.scale = (14.2 / wd,) * 3
    out.append(rule(-1.6, y - 0.42, 3.2, 0.014, SAND))
    if small: out.append(fit(text(small.upper(), 0, y - 1.0, 0.36 * size / 1.5 + 0.08, "bold", ax="CENTER", space=1.55), 13.6))
    if hook: out.append(fit(text(hook, 0, y - 2.1 * (0.6 + 0.4 * size / 1.5), 0.47, "serif", col=SAND, ax="CENTER"), 13.6))
    for i, o in enumerate(out): show(o, t0 + 0.18 * i, t1 - 0.1 * (len(out) - i), dur=0.8)
    return out


def lower_third(name, sub=None, t0=0.5, t1=None, x=-7.0, y=-3.35, col=SAND):
    """A name plate, lower left: a small accent bar, the name in spaced capitals, a lighter line under it."""
    t1 = END - 0.5 if t1 is None else t1
    out = [rule(x, y - 0.42 if sub else y - 0.06, 0.05, 0.86 if sub else 0.42, col), text(name.upper(), x + 0.24, y, 0.36, "bold", space=1.35)]
    if sub: out.append(text(sub, x + 0.24, y - 0.36, 0.25, "light"))
    for i, o in enumerate(out): show(o, t0 + 0.1 * i, t1, dur=0.5)
    return out


def figure(value, caption, source=None, t0=0.5, t1=None, x=7.0, y=-2.5, ax="RIGHT", col=SAND, size=0.95):
    """A sourced number: the figure large, what it counts under it, and the source small beneath. Only for figures that are in research.md."""
    t1 = END - 0.5 if t1 is None else t1
    out = [text(value, x, y, size, "display", col=col, ax=ax), text(caption, x, y - 0.42, 0.27, "med", ax=ax)]
    if source: out.append(text(source, x, y - 0.74, 0.17, "light", col=(0.72, 0.76, 0.78, 1), ax=ax))
    for i, o in enumerate(out): show(o, t0 + 0.12 * i, t1, dur=0.5)
    return out


def caption(body, t0, t1, x=0, y=-3.5, size=0.3, font="light", ax="CENTER", col=WHITE):
    o = text(body, x, y, size, font, col=col, ax=ax); show(o, t0, t1, dur=0.5); return o


def credit(lines, t0, t1=None, y=-2.9, size=0.22):
    """Small credit lines at the foot of the last shot (models and their licences, where the figures come from)."""
    t1 = END if t1 is None else t1; out = []
    for i, ln in enumerate(lines):
        o = text(ln, 0, y - i * size * 1.75, size, "light", col=(0.8, 0.83, 0.85, 1), ax="CENTER"); K(o, '["a"]', 0, 0.0); fade(o, t0 + 0.15 * i, 1.0, 0.6, 0.0); out.append(o)
    return out


def bar(p0, p1, label, t0, t1, tick=0.6, thick=0.05, size=1.2, col=WHITE, strength=1.6, up=(0, 0, 1), parent=None):
    """A measured line standing in the scene from p0 to p1, with end ticks and a label over its middle: a scale bar. Its length is real, so only
    use it with a figure from research.md, and stand it at the same distance from the camera as the thing it measures."""
    m = emit("bar", col, strength); p0, p1 = Vector(p0), Vector(p1); d = p1 - p0; upv = Vector(up); out = []
    def seg(a, b):
        cu = bpy.data.curves.new("bar", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(1); sp.points[0].co = (*a, 1); sp.points[1].co = (*b, 1)
        cu.bevel_depth = thick; cu.bevel_resolution = 2; cu.use_fill_caps = True; o = link(bpy.data.objects.new("bar", cu)); cu.materials.append(m); o["a"] = 0.0; o.visible_shadow = False; out.append(o)
    seg(p0, p1); seg(p0 - upv * tick, p0 + upv * tick); seg(p1 - upv * tick, p1 + upv * tick)
    cu = bpy.data.curves.new("barlabel", "FONT"); cu.body = label; cu.size = size; cu.align_x = "CENTER"; f = _font("bold")
    if f: cu.font = f
    o = link(bpy.data.objects.new("T_" + label, cu)); cu.materials.append(m); o["a"] = 0.0; o.visible_shadow = False; o.location = (p0 + p1) / 2 + upv * (tick + size * 0.35)
    o.rotation_euler = (math.pi / 2, 0, math.atan2(d.y, d.x)); out.append(o); WORLD_TEXTS.append(o)
    for i, x in enumerate(out):
        show(x, t0 + 0.08 * i, t1, dur=0.5)
        if parent: x.parent = parent                                     # p0 and p1 are then in the parent's own space: the bar rides with it
    return out


# ---------------------------------------------------------------- finish, check, run
def finish():
    """In the compositor: soft bloom on what is bright, a trace of colour fringe, a vignette, fine grain that changes every frame, then the type layer on top."""
    S.view_settings.exposure = LOOK["exposure"]
    try:
        t = bpy.data.node_groups.new("finish", "CompositorNodeTree"); N = t.nodes.new; lk = t.links.new
        t.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        rl = N("CompositorNodeRLayers"); rl.scene = S; out = N("NodeGroupOutput"); img = rl.outputs["Image"]
        if LOOK["bloom"]:
            gl = N("CompositorNodeGlare"); gl.inputs["Type"].default_value = "Bloom"; gl.inputs["Threshold"].default_value = 1.2; gl.inputs["Strength"].default_value = LOOK["bloom"]; gl.inputs["Size"].default_value = 0.6
            lk(img, gl.inputs["Image"]); img = gl.outputs["Image"]
        if LOOK["fringe"]:
            ld = N("CompositorNodeLensdist"); ld.inputs["Dispersion"].default_value = LOOK["fringe"]; ld.inputs["Distortion"].default_value = 0.0; lk(img, ld.inputs["Image"]); img = ld.outputs["Image"]
        if LOOK["saturation"] != 1.0:
            hs = N("CompositorNodeHueSat"); hs.inputs["Saturation"].default_value = LOOK["saturation"]; lk(img, hs.inputs["Image"]); img = hs.outputs["Image"]
        co = N("CompositorNodeImageCoordinates"); lk(rl.outputs["Image"], co.inputs[0])
        if LOOK["vignette"]:
            sub = N("ShaderNodeVectorMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = (0.5, 0.5, 0); ln = N("ShaderNodeVectorMath"); ln.operation = "LENGTH"
            mr = N("ShaderNodeMapRange"); mr.interpolation_type = "SMOOTHSTEP"; mr.inputs["From Min"].default_value = 0.30; mr.inputs["From Max"].default_value = 0.85; mr.inputs["To Max"].default_value = LOOK["vignette"]
            mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (0, 0, 0, 1)
            lk(co.outputs["Normalized"], sub.inputs[0]); lk(sub.outputs[0], ln.inputs[0]); lk(ln.outputs["Value"], mr.inputs["Value"]); lk(mr.outputs[0], mx.inputs[0]); lk(img, mx.inputs[6]); img = mx.outputs[2]
        if LOOK["grain"]:
            wn = N("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "4D"; st = N("CompositorNodeSceneTime"); lk(co.outputs["Pixel"], wn.inputs["Vector"]); lk(st.outputs["Frame"], wn.inputs["W"])
            g1 = N("ShaderNodeMapRange"); g1.inputs["To Min"].default_value = 1.0 - LOOK["grain"]; g1.inputs["To Max"].default_value = 1.0 + LOOK["grain"]; lk(wn.outputs["Value"], g1.inputs["Value"])
            gm = N("ShaderNodeMix"); gm.data_type = "RGBA"; gm.blend_type = "MULTIPLY"; gm.inputs[0].default_value = 1.0; lk(img, gm.inputs[6]); lk(g1.outputs[0], gm.inputs[7]); img = gm.outputs[2]
        if OV:
            # the type layer is rendered to a picture only when it changes (see _type_layer): a second scene in the compositor costs a second a frame
            tl = N("CompositorNodeImage"); tl.image = bpy.data.images.new("type_layer", RW, RH, alpha=True); tl.image.generated_color = (0, 0, 0, 0); _ov["node"] = tl
            bl = N("CompositorNodeBlur"); bl.inputs["Size"].default_value = (RH / 70.0, RH / 70.0); lk(tl.outputs["Alpha"], bl.inputs["Image"])        # a soft shade behind the type so it reads on bright water
            sh = N("ShaderNodeMath"); sh.operation = "MULTIPLY"; sh.inputs[1].default_value = 0.4; lk(bl.outputs[0], sh.inputs[0])
            dk = N("ShaderNodeMix"); dk.data_type = "RGBA"; dk.inputs[7].default_value = (0, 0, 0, 1); lk(sh.outputs[0], dk.inputs[0]); lk(img, dk.inputs[6])
            br = N("ShaderNodeMix"); br.data_type = "RGBA"; br.blend_type = "MULTIPLY"; br.inputs[0].default_value = 1.0; br.inputs[7].default_value = (LOOK["type"],) * 3 + (1,); lk(tl.outputs["Image"], br.inputs[6])
            sa = N("CompositorNodeSetAlpha"); lk(br.outputs[2], sa.inputs["Image"]); lk(tl.outputs["Alpha"], sa.inputs["Alpha"])
            try: sa.inputs["Type"].default_value = "Replace Alpha"
            except Exception as e: print("set alpha:", e)
            ao = N("CompositorNodeAlphaOver"); lk(dk.outputs[2], ao.inputs["Background"]); lk(sa.outputs["Image"], ao.inputs["Foreground"]); img = ao.outputs["Image"]
        lk(img, out.inputs[0]); S.compositing_node_group = t
    except Exception as e:
        print("FINISH FAILED:", repr(e))


def in_frame():
    """Every piece of type that is showing must be inside the frame at the start, the middle and the end of the shot, and wherever it shows."""
    bad = []; seen = set()
    for f in sorted({1, NF // 8, NF // 4, 3 * NF // 8, NF // 2, 5 * NF // 8, 3 * NF // 4, 7 * NF // 8, NF}):
        S.frame_set(f)
        if OV: OV.frame_set(f)
        dgs = {S.name: bpy.context.evaluated_depsgraph_get()}
        if OV: dgs[OV.name] = OV.view_layers[0].depsgraph; dgs[OV.name].update()
        for o, sc in [(o, OV) for o in TEXTS] + [(o, S) for o in WORLD_TEXTS]:
            e = o.evaluated_get(dgs[sc.name])                       # the animated values live on the evaluated copy
            if e["a"] < 0.06: continue
            seen.add(o.name)
            for c in o.bound_box:
                x, y, z = world_to_camera_view(sc, sc.camera.evaluated_get(dgs[sc.name]), e.matrix_world @ Vector(c))
                if not (0.03 < x < 0.97 and 0.04 < y < 0.96 and z > 0): bad.append((o.name, f, round(x, 2), round(y, 2))); break
    print("IN FRAME:", bad or f"all type inside the frame ({len(seen)} pieces seen showing, of {len(TEXTS) + len(WORLD_TEXTS)})")


_ov = {"sig": None, "node": None}


def _type_layer(f):
    """Render the type scene to build/doc/type/<shot>.png when what it shows has changed since the last frame, and hand it to the compositor."""
    if not OV or not _ov["node"]: return
    OV.frame_set(f); dg = OV.view_layers[0].depsgraph; dg.update()
    sig = tuple(round(o.evaluated_get(dg)["a"], 3) for o in OV.objects if "a" in o.keys())
    if sig == _ov["sig"]: return
    _ov["sig"] = sig; p = os.path.join(BUILD, "type", f"{SHOT}_{RH}_{MODE}.png"); os.makedirs(os.path.dirname(p), exist_ok=True)
    OV.render.filepath = p; bpy.ops.render.render(write_still=True, scene=OV.name)
    img = _ov["node"].image
    if img.source != "FILE": img = bpy.data.images.load(p); img.alpha_mode = "STRAIGHT"; _ov["node"].image = img
    else: img.reload()


def _render(path):
    _type_layer(S.frame_current); S.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True, scene=S.name); return time.time() - t


def run(g, samples=24, blur=False):
    """Build the shot named on the command line from the function shot_<id> in g (pass globals()), check the type, then render what was asked for."""
    setup(int(os.environ.get("DOC_SAMPLES", samples)), blur); g["shot_" + os.environ.get("DOC_FN", SHOT)]()
    finish(); in_frame(); os.makedirs(OUT, exist_ok=True)
    if bpy.context.window: bpy.context.window.scene = S
    if MODE == "still":
        os.makedirs(os.path.join(BUILD, "blend"), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BUILD, "blend", SHOT + ".blend"))
        for sec in ([float(x) for x in REST] or [END / 2]):
            S.frame_set(int(round(fr(sec)))); p = os.path.join(OUT, f"{SHOT}_{sec:05.2f}.png"); dt = _render(p); print(f"STILL {p}  ({dt:.1f} s)")
    elif MODE == "time":
        n = int(REST[0]) if REST else 4; f0 = max(1, NF // 2 - n // 2); ts = []
        for f in range(f0, f0 + n): S.frame_set(f); ts.append(_render(os.path.join(OUT, f"t_{f:04d}.png")))
        spf = sum(ts[1:]) / max(1, len(ts) - 1); json.dump({"spf": round(spf, 3), "all": [round(x, 2) for x in ts], "size": [RW, RH]}, open(os.path.join(OUT, "time.json"), "w"))
        print("TIME", SHOT, [round(x, 2) for x in ts], "->", round(spf, 2), "s per frame")
    else:
        for f in range(1, NF + 1):
            p = os.path.join(OUT, f"f_{f:04d}.png")
            if os.path.exists(p): continue
            S.frame_set(f); _render(p)


# ================================================================ interiors and data objects (added for the_autumn_slide)
# night(), principled(), glow(), boxes(), wtext(), trading_floor(), ticker(), screen_wall(), desk_set(), city_window(), dark_room(), wire(),
# draw_on(), dot(), day_x(), closes(), calendar_strip(), fit(), notice(), stat(). Everything here is built in code: no library assets.
import csv, datetime

DATA = os.path.join(STORY, "data", "closes.csv")
AMBER = (1.0, 0.62, 0.18, 1); RED = (1.0, 0.16, 0.10, 1); GREEN = (0.15, 0.9, 0.35, 1); COOL = (0.75, 0.86, 1.0, 1); GREY = (0.72, 0.76, 0.78, 1)


def closes(col):
    """[(date, value)] for one column of data/closes.csv (the film's one table of daily closes), skipping days that market was shut."""
    out = []
    for r in csv.DictReader(open(DATA)):
        if r[col]: out.append((datetime.date.fromisoformat(r["date"]), float(r[col])))
    return out


def day_x(d, x0=0.0, k=0.11, first=datetime.date(2026, 10, 1)):
    """Where a calendar day stands along a chart or the calendar strip: k metres per calendar day from 1 October 2026."""
    return x0 + (d - first).days * k


def night(col=(0.004, 0.006, 0.012), strength=1.0):
    bg = next(n for n in S.world.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (*col[:3], 1); bg.inputs[1].default_value = strength


def principled(name, col, rough=0.5, metal=0.0, spec=0.5, emit_col=None, emit_strength=0.0, trans=0.0, ior=1.45, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col[:3], 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Specular IOR Level"].default_value = spec; b.inputs["Transmission Weight"].default_value = trans; b.inputs["IOR"].default_value = ior
    b.inputs["Coat Weight"].default_value = coat
    if emit_col: b.inputs["Emission Color"].default_value = (*emit_col[:3], 1); b.inputs["Emission Strength"].default_value = emit_strength
    return m


def glow(name, col, strength=1.0):
    """Plain light-emitting surface (no fade): practical lights, LEDs, screens that stay on."""
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*col[:3], 1); em.inputs["Strength"].default_value = strength; lk(em.outputs[0], out.inputs["Surface"]); return m


def _cube(bm, c, s, rz=0.0):
    bmesh.ops.create_cube(bm, size=1.0, matrix=Matrix.Translation(c) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Diagonal((s[0], s[1], s[2], 1.0)))


def boxes(name, items, mat, smooth=False):
    """Many boxes as one object: items are (centre, size) or (centre, size, turn about Z in radians)."""
    def fn(bm):
        for it in items: _cube(bm, it[0], it[1], it[2] if len(it) > 2 else 0.0)
    return mesh_obj(name, fn, mat, smooth=smooth)


def wtext(body, loc, size=0.2, mat=None, font="bold", ax="LEFT", ay="BOTTOM_BASELINE", rot=(90, 0, 0), space=1.0, check=False, a=1.0, name=None):
    """Type standing in the scene (it is lit, focused and reflected like any object). rot in degrees; (90, 0, 0) faces the camera side (-Y)."""
    cu = bpy.data.curves.new("wt", "FONT"); cu.body = body; cu.size = size; cu.align_x = ax; cu.align_y = ay; cu.space_character = space
    f = _font(font)
    if f: cu.font = f
    o = link(bpy.data.objects.new(name or ("T_" + body[:18]), cu)); o.location = loc; o.rotation_euler = tuple(math.radians(v) for v in rot); o["a"] = float(a); o.visible_shadow = False
    if mat: cu.materials.append(mat)
    if check: WORLD_TEXTS.append(o)
    return o


def fit(o, width):
    """Shrink a piece of flat-layer type so it is no wider than `width` units."""
    bpy.context.view_layer.update()
    if OV: OV.view_layers[0].update()
    wd = o.dimensions.x
    if wd > width: o.scale = (width / wd,) * 3
    return o


def notice(t0=0.6, t1=None, y=-4.0, body=None):
    """The small standing line that says what this film is not."""
    o = text((body or CFG.get("notice", "")).upper(), 0, y, 0.19, "bold", col=GREY, ax="CENTER", space=1.5); show(o, t0, END + 2 if t1 is None else t1, dur=0.6); return o


_panels = []


def panel(x, y, w, h, t0, t1, a=0.72):
    """A dark plate under a block of type, from (x, y) to the right and up, for when the picture behind is busy or bright."""
    o = rule(x, y, w, h, (0, 0, 0, 1)); _panels.append(o); o.location.z = -0.5 - 0.02 * len(_panels); show(o, t0, t1, a, 0.5); return o       # never two in one plane


def stat(rows, t0, t1, x=-7.0, y=-2.2, source=None, size=0.42, step=0.62, col=SAND):
    """A short table on the flat layer: rows of (label, value, note). Each row can carry its own start time as a 4th item."""
    out = []
    for i, r in enumerate(rows):
        ts = r[3] if len(r) > 3 else t0 + 0.25 * i; yy = y - i * step
        a = text(r[0].upper(), x, yy, 0.21, "bold", space=1.3); b = text(r[1], x + 4.3, yy, size, "display", col=col, ax="RIGHT")
        out += [a, b]; show(a, ts, t1, dur=0.5); show(b, ts + 0.1, t1, dur=0.5)
        if len(r) > 2 and r[2]: c = text(r[2], x + 4.55, yy, 0.21, "light", col=GREY); out.append(c); show(c, ts + 0.2, t1, dur=0.5)
    if source:
        s = text(source, x, y - len(rows) * step + 0.18, 0.16, "light", col=GREY); show(s, t0 + 0.3, t1, dur=0.5); out.append(s)
    return out


def _screen_mat(name, c0=GREEN, c1=RED, strength=3.0, rows=14.0, seed=0.0):
    """A screen that emits a colour between c0 and c1 by the object's 'r' (0 to 1), with rows of lighter and darker cells so it does not blur to a flat card."""
    m = bpy.data.materials.new(name); nt, N, lk = _nodes(m); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission")
    at = N("ShaderNodeAttribute"); at.attribute_type = "OBJECT"; at.attribute_name = "r"
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = c0; mx.inputs[7].default_value = c1; lk(at.outputs["Fac"], mx.inputs[0])
    tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (3.0, rows, 1.0); mp.inputs["Location"].default_value = (seed, seed * 0.7, 0)
    lk(tc.outputs["Object"], mp.inputs["Vector"]); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.0; nz.inputs["Detail"].default_value = 3.0; lk(mp.outputs[0], nz.inputs["Vector"])
    mr = N("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.38; mr.inputs["From Max"].default_value = 0.62; mr.inputs["To Min"].default_value = 0.12; mr.inputs["To Max"].default_value = 1.0
    lk(nz.outputs["Fac"], mr.inputs["Value"]); k = N("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = strength; lk(mr.outputs[0], k.inputs[0])
    lk(mx.outputs[2], em.inputs["Color"]); lk(k.outputs[0], em.inputs["Strength"]); lk(em.outputs[0], out.inputs["Surface"]); return m


def _plane(name, mat, loc, size, rot=(0, 0, 0)):
    """A flat card: size (w, h) in its own X and Y, turned by rot (degrees)."""
    def fn(bm): bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    o = mesh_obj(name, fn, mat, loc, smooth=False); o.scale = (size[0], size[1], 1); o.rotation_euler = tuple(math.radians(v) for v in rot); return o


# ---------------------------------------------------------------- an empty trading floor at night
def trading_floor(lit=(-1, 9), rows=(4.0, 40.0), window=0.9, lit_strength=5.0, fill=1.0):
    """A long room of benches running away from the camera (along +Y) either side of an aisle at x = 0: desks, a spine of monitors facing both
    ways, keyboards, chairs pushed in. Every screen is dark except one (lit = (bench index, y): bench -1 is the first on the left, facing the
    aisle). The far wall is glass with the last blue of the evening in it; that and the one screen are all the light there is.
    Returns {"lit": the lit screen, "glow": its light}."""
    night((0.0, 0.0, 0.0), 0.0)
    carpet = principled("carpet", (0.030, 0.034, 0.042), 0.55, spec=0.4); desk = principled("desk", (0.16, 0.16, 0.165), 0.32, spec=0.5)
    plastic = principled("plastic", (0.012, 0.012, 0.014), 0.38, spec=0.5); glass = principled("screen", (0.004, 0.004, 0.006), 0.07, spec=1.0, coat=1.0)
    fabric = principled("chair", (0.02, 0.022, 0.028), 0.8); wall = principled("wall", (0.07, 0.075, 0.085), 0.6); steel = principled("steel", (0.25, 0.26, 0.27), 0.3, metal=1.0)
    y0, y1 = rows; ymid = (y0 + y1) / 2; W = 13.0; H = 3.1
    boxes("floor", [((0, ymid, -0.05), (2 * W, y1 - y0 + 30, 0.1))], carpet)
    boxes("ceiling", [((0, ymid, H + 0.05), (2 * W, y1 - y0 + 30, 0.1))], principled("ceil", (0.05, 0.05, 0.055), 0.8))
    boxes("walls", [((-W, ymid, H / 2), (0.2, y1 - y0 + 30, H)), ((W, ymid, H / 2), (0.2, y1 - y0 + 30, H))], wall)
    # ceiling: a grid of dark light panels and beams, so the perspective reads
    boxes("beams", [((0, y, H - 0.06), (2 * W, 0.12, 0.12)) for y in range(int(y0) - 2, int(y1) + 8, 3)] + [((x, ymid, H - 0.06), (0.12, y1 - y0 + 30, 0.12)) for x in (-9, -6, -3, 3, 6, 9)], plastic)
    boxes("panels", [((x, y + 1.5, H - 0.01), (1.2, 0.3, 0.02)) for y in range(int(y0) - 2, int(y1) + 6, 3) for x in (-7.5, -4.5, -1.5, 1.5, 4.5, 7.5)], principled("panel", (0.20, 0.21, 0.22), 0.4))
    # far wall of glass: evening sky behind mullions
    yw = y1 + 6.0
    sky = bpy.data.materials.new("evening"); nt, N, lk = _nodes(sky); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord"); sx = N("ShaderNodeSeparateXYZ")
    cr = N("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (0.30, 0.16, 0.10, 1); cr.color_ramp.elements[1].position = 0.55; cr.color_ramp.elements[1].color = (0.03, 0.07, 0.20, 1)
    lk(tc.outputs["Generated"], sx.inputs[0]); lk(sx.outputs["Y"], cr.inputs[0]); lk(cr.outputs[0], em.inputs["Color"]); em.inputs["Strength"].default_value = window; lk(em.outputs[0], out.inputs["Surface"])
    _plane("windowsky", sky, (0, yw + 0.3, H / 2), (2 * W, H), (90, 0, 0))
    boxes("mullions", [((x, yw, H / 2), (0.09, 0.12, H)) for x in [i * 1.6 - W for i in range(int(2 * W / 1.6) + 1)]] + [((0, yw, 0.45), (2 * W, 0.14, 0.9)), ((0, yw, H - 0.2), (2 * W, 0.14, 0.4))], plastic)
    # far skyline seen through the glass: a few dark towers with lit windows, far out of focus
    rnd = random.Random(11)
    tws = [(rnd.uniform(-W, W), rnd.uniform(0.5, 1.6), rnd.uniform(1.2, 2.5)) for _ in range(18)]
    boxes("far_towers", [((x, yw + 0.2, 0.9 + h / 2 - 0.4), (wd, 0.02, h)) for x, wd, h in tws], principled("tower_far", (0.004, 0.005, 0.008), 0.6))
    boxes("far_lights", [((x + rnd.uniform(-wd, wd) * 0.42, yw + 0.17, rnd.uniform(0.95, 0.5 + h * 0.95)), (0.03, 0.01, 0.022)) for x, wd, h in tws for _ in range(int(5 * wd))], glow("far_light", (1.0, 0.75, 0.45), 0.5 * window))
    # benches
    desks, mons, scrs, keys, chairs, legs, leds = [], [], [], [], [], [], []
    bench_x = [-11.2, -8.0, -4.8, -1.9, 1.9, 4.8, 8.0, 11.2]; rnd = random.Random(4); lit_scr = None; lit_x = bench_x[3 + lit[0] + 1] if lit[0] < 0 else bench_x[4 + lit[0]]
    pitch = 0.64; ny = int((y1 - y0) / pitch)
    for bx in bench_x:
        desks.append(((bx, ymid, 0.72), (1.56, y1 - y0, 0.04))); desks.append(((bx, ymid, 0.36), (0.06, y1 - y0, 0.72)))
        for j in range(0, ny, 4): legs.append(((bx - 0.7, y0 + j * pitch, 0.36), (0.05, 0.05, 0.72))); legs.append(((bx + 0.7, y0 + j * pitch, 0.36), (0.05, 0.05, 0.72)))
        for j in range(ny):
            y = y0 + (j + 0.5) * pitch
            for side in (-1, 1):
                tilt = rnd.uniform(-0.10, 0.10); x = bx + side * 0.10; zc = 1.06 + rnd.uniform(-0.012, 0.012)
                mons.append(((x, y, zc), (0.035, 0.60, 0.37), tilt)); mons.append(((bx + side * 0.05, y, 0.84), (0.05, 0.07, 0.24)))
                is_lit = abs(bx - lit_x) < 0.01 and side == (1 if bx < 0 else -1) and abs(y - lit[1]) < pitch / 2
                if is_lit: lit_scr = ((x + side * 0.0185, y, zc), (0.002, 0.565, 0.335), tilt)
                else: scrs.append(((x + side * 0.0185, y, zc), (0.002, 0.565, 0.335), tilt))
                if rnd.random() < 0.35: leds.append(((x + side * 0.019, y + 0.27 * math.cos(tilt), zc - 0.178), (0.003, 0.008, 0.004), tilt))
                if j % 3 == 1:
                    keys.append(((bx + side * 0.46, y + rnd.uniform(-0.05, 0.05), 0.75), (0.15, 0.44, 0.018), rnd.uniform(-0.06, 0.06)))
                    cx = bx + side * (0.98 + rnd.uniform(0, 0.12)); cy = y + rnd.uniform(-0.12, 0.12); ang = rnd.uniform(-0.5, 0.5)
                    chairs.append(((cx, cy, 0.47), (0.48, 0.48, 0.07), ang)); chairs.append(((cx + side * 0.23 * math.cos(ang), cy + side * 0.23 * math.sin(ang), 0.80), (0.06, 0.44, 0.56), ang))
                    legs.append(((cx, cy, 0.23), (0.05, 0.05, 0.44))); legs.append(((cx, cy, 0.03), (0.5, 0.05, 0.03), ang)); legs.append(((cx, cy, 0.03), (0.05, 0.5, 0.03), ang))
    boxes("desks", desks, desk); boxes("monitors", mons, plastic); boxes("screens", scrs, glass); boxes("keys", keys, plastic); boxes("chairs", chairs, fabric); boxes("legs", legs, steel)
    boxes("leds", leds, glow("led", (1.0, 0.55, 0.12), 6.0))
    # the one screen left on
    c, s, tilt = lit_scr; side = 1 if lit_x < 0 else -1
    on = bpy.data.materials.new("screen_on"); nt, N, lk = _nodes(on); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord")
    mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 2.2, 60.0); lk(tc.outputs["Object"], mp.inputs["Vector"]); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 1.0; lk(mp.outputs[0], nz.inputs["Vector"])
    mr = N("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.5; mr.inputs["From Max"].default_value = 0.58; mr.inputs["To Min"].default_value = 0.10; mr.inputs["To Max"].default_value = 1.0; lk(nz.outputs["Fac"], mr.inputs["Value"])
    k = N("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = lit_strength; lk(mr.outputs[0], k.inputs[0])
    em.inputs["Color"].default_value = (0.30, 0.52, 1.0, 1); lk(k.outputs[0], em.inputs["Strength"]); lk(em.outputs[0], out.inputs["Surface"])
    scr = mesh_obj("lit_screen", lambda bm: _cube(bm, (0, 0, 0), s), on, c, smooth=False); scr.rotation_euler = (0, 0, tilt)
    lg = light("screen_glow", "AREA", (c[0] + side * 0.06, c[1], c[2]), (c[0] + side * 2, c[1], c[2] - 0.3), 9.0, (0.45, 0.65, 1.0), 0.5)
    # the faintest cool fill from the window end, so the blacks are not empty
    light("fill", "AREA", (0, yw - 1.0, 2.2), (0, ymid, 0.8), 900.0 * fill * window, (0.35, 0.5, 1.0), 12.0)
    light("exit", "POINT", (-W + 0.6, y0 + 14, 2.5), (0, 0, 0), 6.0, (0.2, 1.0, 0.4))
    return {"lit": scr, "glow": lg, "at": c, "far": yw}


# ---------------------------------------------------------------- a ticker: a band of light along a wall
def ticker(items, speed=0.55, y=3.0, z=2.1, length=30.0, size=0.22, col=AMBER, strength=7.0, start=0.0):
    """A dark corridor with a band of LED type running along its back wall (the wall faces -Y, at y). items are plain strings; they travel
    from right to left at `speed` metres a second, `start` metres already in at second 0. Returns the moving parent."""
    night((0, 0, 0), 0.0)
    boxes("floor", [((0, y - 5, -0.05), (length + 20, 12, 0.1))], principled("stone", (0.02, 0.02, 0.024), 0.16, spec=0.6, coat=0.6))
    boxes("wall", [((0, y + 0.1, 2.5), (length + 20, 0.2, 5))], principled("wall", (0.09, 0.092, 0.10), 0.35))
    boxes("joints", [((x, y - 0.005, 2.5), (0.012, 0.02, 5)) for x in range(-20, 21, 2)], principled("joint", (0.01, 0.01, 0.01), 0.5))
    boxes("band", [((0, y - 0.03, z), (length + 20, 0.06, size * 2.3))], principled("band", (0.004, 0.004, 0.005), 0.25, spec=0.6))
    boxes("trim", [((0, y - 0.05, z + size * 1.2), (length + 20, 0.08, 0.02)), ((0, y - 0.05, z - size * 1.2), (length + 20, 0.08, 0.02))], principled("trim", (0.2, 0.2, 0.21), 0.3, metal=1.0))
    led = bpy.data.materials.new("led_type"); nt, N, lk = _nodes(led); out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); tc = N("ShaderNodeTexCoord"); sp = N("ShaderNodeSeparateXYZ")
    lk(tc.outputs["Object"], sp.inputs[0]); n = 1.0 / (size / 9.0); prod = None                                # nine LED rows to the cap height
    for ax in ("X", "Y"):
        a = N("ShaderNodeMath"); a.operation = "MULTIPLY"; a.inputs[1].default_value = n; lk(sp.outputs[ax], a.inputs[0]); b = N("ShaderNodeMath"); b.operation = "FRACT"; lk(a.outputs[0], b.inputs[0])
        c = N("ShaderNodeMath"); c.operation = "SUBTRACT"; c.inputs[1].default_value = 0.5; lk(b.outputs[0], c.inputs[0]); d = N("ShaderNodeMath"); d.operation = "ABSOLUTE"; lk(c.outputs[0], d.inputs[0])
        e = N("ShaderNodeMath"); e.operation = "LESS_THAN"; e.inputs[1].default_value = 0.36; lk(d.outputs[0], e.inputs[0])
        if prod is None: prod = e
        else: p = N("ShaderNodeMath"); p.operation = "MULTIPLY"; lk(prod.outputs[0], p.inputs[0]); lk(e.outputs[0], p.inputs[1]); prod = p
    k = N("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = strength; lk(prod.outputs[0], k.inputs[0])
    em.inputs["Color"].default_value = col; lk(k.outputs[0], em.inputs["Strength"]); lk(em.outputs[0], out.inputs["Surface"])
    par = link(bpy.data.objects.new("ticker", None)); x = 0.0
    for body in items:
        o = wtext(body, (x, y - 0.065, z - size * 0.5), size, led, "black", space=1.12); o.parent = par
        bpy.context.view_layer.update(); x += o.dimensions.x + size * 5.0
    par["len"] = x; K(par, "location", 0, (-start, 0, 0)); K(par, "location", END, (-start - speed * END, 0, 0)); _linear(par)
    for lx in (-6, 4, 14):
        light("band_glow", "AREA", (lx, y - 0.4, z), (lx, y - 3, 0), 150.0, col[:3], 9.0); light("band_up", "AREA", (lx, y - 0.5, z + 0.3), (lx, y, z + 2.5), 50.0, col[:3], 9.0)
    return par


# ---------------------------------------------------------------- a wall of screens, for seeing out of focus
def screen_wall(t0, t1, y=11.0, cols=11, rows=5, w=1.25, h=0.72, gap=0.10, strength=3.2, order="sweep"):
    """A dark control room whose far wall is a grid of screens, all green at first, each turning red at its own moment between t0 and t1.
    It is made to be seen out of focus, behind something near and sharp. Returns the list of screens."""
    night((0, 0, 0), 0.0); rnd = random.Random(8); out = []
    boxes("floor", [((0, y / 2, -0.05), (40, y + 20, 0.1))], principled("floor", (0.015, 0.016, 0.02), 0.2, spec=0.6, coat=0.5))
    boxes("backwall", [((0, y + 0.2, 3), (40, 0.2, 8))], principled("wall", (0.01, 0.01, 0.012), 0.5))
    for i in range(cols):
        for j in range(rows):
            x = (i - (cols - 1) / 2) * (w + gap); z = 0.9 + j * (h + gap) + h / 2
            o = _plane("scr", _screen_mat(f"scr{i}_{j}", strength=strength * rnd.uniform(0.7, 1.15), rows=rnd.choice((9.0, 14.0, 20.0)), seed=rnd.uniform(0, 50)), (x, y, z), (w, h), (90, 0, 0))
            u = (i / (cols - 1)) * 0.55 + rnd.random() * 0.45 if order == "sweep" else rnd.random(); tt = t0 + u * (t1 - t0)
            K(o, '["r"]', 0, 0.0); K(o, '["r"]', tt, 0.0); K(o, '["r"]', tt + 0.5, 1.0); out.append(o)
    return out


# ---------------------------------------------------------------- a desk: a newspaper, a cooling cup, a phone face down
def desk_set(paper, lamp=260.0, cool=14.0):
    """A desk top seen close under one warm lamp. paper = {"masthead", "date", "headline" (a list of lines), "deck", "edition"}: every word of the
    headline and deck must be a verified fact from research.md; the masthead is invented for the film. Returns {"paper", "cup", "phone", "headline"}."""
    night((0.01, 0.014, 0.03), 0.25)
    wood = bpy.data.materials.new("wood"); wood.use_nodes = True; b = next(n for n in wood.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); nt = wood.node_tree; N = nt.nodes.new; lk = nt.links.new
    tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.2, 14.0, 1.0); lk(tc.outputs["Object"], mp.inputs["Vector"]); nz = N("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 8.0
    lk(mp.outputs[0], nz.inputs["Vector"]); cr = N("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.35; cr.color_ramp.elements[0].color = (0.055, 0.028, 0.014, 1); cr.color_ramp.elements[1].position = 0.7; cr.color_ramp.elements[1].color = (0.16, 0.085, 0.04, 1)
    lk(nz.outputs["Fac"], cr.inputs[0]); lk(cr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.28; b.inputs["Coat Weight"].default_value = 0.3
    bp = N("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08; lk(nz.outputs["Fac"], bp.inputs["Height"]); lk(bp.outputs[0], b.inputs["Normal"])
    boxes("desktop", [((0, 0.4, -0.02), (3.0, 1.8, 0.04))], wood)
    # the newspaper: a folded broadsheet, a little askew, its lower half off the near edge of the frame
    newsprint = principled("newsprint", (0.62, 0.60, 0.54), 0.85, spec=0.1); ink = principled("ink", (0.02, 0.02, 0.022), 0.8, spec=0.1); greyink = principled("greyink", (0.16, 0.16, 0.16), 0.85, spec=0.1)
    par = link(bpy.data.objects.new("paper", None)); pw, ph = 0.56, 0.40
    def sheet(bm):
        bmesh.ops.create_grid(bm, x_segments=24, y_segments=16, size=0.5)
        for v in bm.verts: v.co.x *= pw; v.co.y *= ph; v.co.z = 0.004 + 0.0025 * math.sin(v.co.x * 9.0) * math.cos(v.co.y * 7.0) + 0.002 * math.exp(-((v.co.x) ** 2) * 900)   # a slight wave and a centre fold
    sh = mesh_obj("sheet", sheet, newsprint); sh.parent = par
    und = boxes("under_pages", [((0.004, -0.004, 0.0015), (pw, ph, 0.003))], newsprint); und.parent = par
    def flat(body, x, y, size, font="display", ax="LEFT", mat=ink, space=1.0):
        o = wtext(body, (x, y, 0.0085), size, mat, font, ax, rot=(0, 0, 0), space=space); o.parent = par; return o
    flat(paper["masthead"], 0, ph / 2 - 0.052, 0.040, "display", "CENTER")
    flat(paper["date"], -pw / 2 + 0.02, ph / 2 - 0.070, 0.0075, "med", "LEFT", greyink); flat(paper.get("edition", ""), pw / 2 - 0.02, ph / 2 - 0.070, 0.0075, "med", "RIGHT", greyink)
    rules = [((0, ph / 2 - 0.060, 0.0082), (pw - 0.04, 0.0012, 0.0004)), ((0, ph / 2 - 0.075, 0.0082), (pw - 0.04, 0.0006, 0.0004))]
    yy = ph / 2 - 0.118; heads = []
    for ln in paper["headline"]: heads.append(flat(ln, -pw / 2 + 0.02, yy, 0.034, "black")); yy -= 0.042
    flat(paper["deck"], -pw / 2 + 0.02, yy + 0.012, 0.0125, "serif", mat=ink); yy -= 0.012
    rnd = random.Random(3); greek = []; cw = (pw - 0.04 - 3 * 0.012) / 4
    for c in range(4):
        x = -pw / 2 + 0.02 + c * (cw + 0.012); y = yy
        while y > -ph / 2 + 0.015:
            wd = cw * (rnd.uniform(0.55, 0.8) if rnd.random() < 0.12 else 1.0); greek.append(((x + wd / 2, y, 0.0082), (wd, 0.0022, 0.0004))); y -= 0.0052
            if rnd.random() < 0.06: y -= 0.006
    g = boxes("columns", greek + rules, greyink); g.parent = par
    par.location = (-0.10, 0.10, 0.0); par.rotation_euler = (0, 0, math.radians(-7))
    # the cup: half drunk, no steam
    china = principled("china", (0.78, 0.77, 0.74), 0.18, spec=0.6, coat=0.5); coffee = principled("coffee", (0.03, 0.014, 0.006), 0.04, spec=0.6)
    def cupf(bm):
        prof = [(0.0, 0.0), (0.030, 0.0), (0.034, 0.004), (0.041, 0.080), (0.0425, 0.084), (0.0395, 0.082), (0.033, 0.012), (0.0, 0.010)]
        for k in range(len(prof) - 1):
            (r0, z0), (r1, z1) = prof[k], prof[k + 1]; n = 40
            for a in range(n):
                a0 = 2 * math.pi * a / n; a1 = 2 * math.pi * (a + 1) / n
                vs = [bm.verts.new((r0 * math.cos(a0), r0 * math.sin(a0), z0)), bm.verts.new((r0 * math.cos(a1), r0 * math.sin(a1), z0)), bm.verts.new((r1 * math.cos(a1), r1 * math.sin(a1), z1)), bm.verts.new((r1 * math.cos(a0), r1 * math.sin(a0), z1))]
                if r0 == 0: bm.faces.new((vs[0], vs[2], vs[3]))
                elif r1 == 0: bm.faces.new((vs[0], vs[1], vs[2]))
                else: bm.faces.new(vs)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    cx, cy = 0.27, 0.36; cup = mesh_obj("cup", cupf, china, (cx, cy, 0.012))
    def handle(bm):
        n = 18; m = 8
        for i in range(n):
            for j in range(m):
                def p(i, j):
                    a = -math.pi / 2 + math.pi * i / (n - 1); b = 2 * math.pi * j / m; R = 0.024; r = 0.0045
                    return ((0.040 + (R + r * math.cos(b)) * math.cos(a)), r * math.sin(b), 0.045 + (R + r * math.cos(b)) * math.sin(a))
                if i < n - 1: bm.faces.new([bm.verts.new(p(i, j)), bm.verts.new(p(i + 1, j)), bm.verts.new(p(i + 1, (j + 1) % m)), bm.verts.new(p(i, (j + 1) % m))])
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    hd = mesh_obj("handle", handle, china, (cx, cy, 0.012)); hd.rotation_euler = (0, 0, math.radians(35))
    def disc(bm): bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=0.0385)
    mesh_obj("coffee", disc, coffee, (cx, cy, 0.012 + 0.050), smooth=False)
    def saucer(bm): bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=0.050, radius2=0.075, depth=0.012)
    mesh_obj("saucer", saucer, china, (cx, cy, 0.006))
    # the phone, face down: a dark slab with a camera bump
    body = principled("phone", (0.02, 0.022, 0.026), 0.22, spec=0.6, coat=0.6); lens = principled("lens", (0.0, 0.0, 0.0), 0.03, spec=1.0, coat=1.0)
    def slab(bm):
        _cube(bm, (0, 0, 0), (0.072, 0.150, 0.0085)); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 0.004], offset=0.011, segments=6, affect="EDGES")
    ph_o = mesh_obj("phone", slab, body, (0.33, 0.13, 0.0045)); ph_o.rotation_euler = (0, 0, math.radians(18))
    def bump(bm):
        _cube(bm, (-0.016, 0.050, 0.0052), (0.030, 0.034, 0.002))
        for dx, dy in ((-0.022, 0.057), (-0.010, 0.043)): bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.0055, radius2=0.0055, depth=0.0012, matrix=Matrix.Translation((dx, dy, 0.0066)))
    bp_o = mesh_obj("phone_cam", bump, lens, (0.33, 0.13, 0.0045), smooth=False); bp_o.rotation_euler = ph_o.rotation_euler
    # a pen, for scale
    pen = boxes("pen", [((0, 0, 0.005), (0.135, 0.009, 0.009))], principled("pen", (0.01, 0.01, 0.012), 0.25, spec=0.6)); pen.location = (-0.42, 0.33, 0); pen.rotation_euler = (0, 0, math.radians(64))
    # one warm lamp from the upper left, a cold window somewhere to the right
    light("lamp", "SPOT", (-0.75, 0.75, 0.62), (-0.08, 0.14, 0), lamp, (1.0, 0.74, 0.46), 0.06, spot=75)
    light("window", "AREA", (1.6, 0.2, 0.9), (0.2, 0.2, 0), cool, (0.45, 0.6, 1.0), 1.2)
    return {"paper": par, "cup": cup, "phone": ph_o, "headline": heads[0]}


# ---------------------------------------------------------------- glass towers at dusk, through a window with rain on it
def city_window(height=70.0, rain=1.0, lights=5.0, dusk=1.0, seed=5, n=110, lit=0.09):
    """The camera stands at a window high in a tower (the eye at about z = height + 1.5, looking along +Y). On the glass, half a metre away,
    drops and a few runs of rain; beyond it a city of glass towers with their windows coming on under the last of the light. Focus on the glass:
    the city then falls to soft discs of light, which is all it needs to be. dusk 1 is sunset afterglow, 0.25 nearly night. Returns {"glass"}."""
    w = S.world; nt = w.node_tree; N = nt.nodes.new; lk = nt.links.new; bg = next(x for x in nt.nodes if x.type == "BACKGROUND")
    tc = N("ShaderNodeTexCoord"); sp = N("ShaderNodeSeparateXYZ"); lk(tc.outputs["Generated"], sp.inputs[0]); cr = N("ShaderNodeValToRGB"); e = cr.color_ramp.elements
    e[0].position = 0.0; e[0].color = (0.55 * dusk, 0.22 * dusk, 0.08 * dusk, 1); e[1].position = 0.45; e[1].color = (0.012 * dusk + 0.002, 0.02 * dusk + 0.003, 0.06 * dusk + 0.008, 1)
    m = e.new(0.10); m.color = (0.16 * dusk, 0.10 * dusk, 0.14 * dusk + 0.004, 1)
    lk(sp.outputs["Z"], cr.inputs[0]); lk(cr.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.0
    # towers: one mesh; the windows are drawn by position in the world (floors 3.4 m apart, bays 1.7 m), each one lit or not by chance
    tw = bpy.data.materials.new("towers"); tw.use_nodes = True; b = next(x for x in tw.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); nt = tw.node_tree; N = nt.nodes.new; lk = nt.links.new
    b.inputs["Base Color"].default_value = (0.012, 0.016, 0.022, 1); b.inputs["Roughness"].default_value = 0.12; b.inputs["Specular IOR Level"].default_value = 1.0; b.inputs["Metallic"].default_value = 0.6
    geo = N("ShaderNodeNewGeometry"); sp = N("ShaderNodeSeparateXYZ"); lk(geo.outputs["Position"], sp.inputs[0])
    def mth(op, a, bval=None, b2=None):
        nd = N("ShaderNodeMath"); nd.operation = op
        if hasattr(a, "outputs"): lk(a.outputs[0], nd.inputs[0])
        elif isinstance(a, (int, float)): nd.inputs[0].default_value = a
        else: lk(a, nd.inputs[0])
        if bval is not None:
            if hasattr(bval, "outputs"): lk(bval.outputs[0], nd.inputs[1])
            elif isinstance(bval, (int, float)): nd.inputs[1].default_value = bval
            else: lk(bval, nd.inputs[1])
        return nd
    xy = mth("ADD", sp.outputs["X"], sp.outputs["Y"]); u = mth("MULTIPLY", xy, 1 / 1.7); v = mth("MULTIPLY", sp.outputs["Z"], 1 / 3.4)
    fu = mth("FRACT", u); fv = mth("FRACT", v); inu = mth("MULTIPLY", mth("GREATER_THAN", fu, 0.12), mth("LESS_THAN", fu, 0.88)); inv = mth("MULTIPLY", mth("GREATER_THAN", fv, 0.22), mth("LESS_THAN", fv, 0.80))
    cell = N("ShaderNodeCombineXYZ"); lk(mth("FLOOR", u).outputs[0], cell.inputs[0]); lk(mth("FLOOR", v).outputs[0], cell.inputs[1]); lk(mth("FLOOR", mth("MULTIPLY", sp.outputs["X"], 0.05)).outputs[0], cell.inputs[2])
    wn = N("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "3D"; lk(cell.outputs[0], wn.inputs["Vector"])
    on = mth("GREATER_THAN", wn.outputs["Value"], 1.0 - lit)
    nsep = N("ShaderNodeSeparateXYZ"); lk(geo.outputs["Normal"], nsep.inputs[0]); side = mth("LESS_THAN", mth("ABSOLUTE", nsep.outputs["Z"]), 0.5)   # walls only, not roofs
    mask = mth("MULTIPLY", mth("MULTIPLY", inu, inv), mth("MULTIPLY", on, side)); st = mth("MULTIPLY", mask, lights)
    warm = N("ShaderNodeMix"); warm.data_type = "RGBA"; warm.inputs[6].default_value = (1.0, 0.62, 0.30, 1); warm.inputs[7].default_value = (0.70, 0.85, 1.0, 1); lk(wn.outputs["Color"], warm.inputs[0])
    lk(warm.outputs[2], b.inputs["Emission Color"]); lk(st.outputs[0], b.inputs["Emission Strength"])
    rnd = random.Random(seed); items = []
    for i in range(n):
        d = rnd.uniform(130, 900); ang = rnd.uniform(-0.6, 0.6); x = d * math.sin(ang); y = d * math.cos(ang)
        wd = rnd.uniform(20, 46); dp = rnd.uniform(20, 46); ht = rnd.uniform(0.35, 1.0) * height * (1.0 + d / 900.0) * (1.5 if rnd.random() < 0.12 else 1.0)
        items.append(((x, y, ht / 2), (wd, dp, ht), rnd.uniform(0, 0.5)))
        if rnd.random() < 0.3: items.append(((x, y, ht + 4), (wd * 0.5, dp * 0.5, 8), 0))
    boxes("towers", items, tw)
    boxes("ground", [((0, 300, -0.5), (1600, 1400, 1.0))], principled("ground", (0.01, 0.01, 0.012), 0.5))
    # red lamps on a few roofs, street light far below
    boxes("beacons", [((it[0][0], it[0][1], it[1][2] + 0.8), (1.2, 1.2, 1.2)) for it in items[::7]], glow("beacon", (1.0, 0.08, 0.04), 6.0 * lights))
    rnd2 = random.Random(seed + 1)
    boxes("streets", [((rnd2.uniform(-400, 400), rnd2.uniform(100, 900), 1.0), (1.0, 1.0, 0.6)) for _ in range(260)], glow("street", (1.0, 0.6, 0.25), 8.0 * lights))
    # the window: a pane with rain on it, a frame in silhouette
    z0 = height; water = principled("water", (1, 1, 1), 0.0, trans=1.0, ior=1.33); rd = random.Random(seed + 2)
    def dropsf(bm):
        for _ in range(int(900 * rain)):
            r = 0.0016 + 0.0075 * rd.random() ** 2.5; x = rd.uniform(-0.75, 0.75); z = rd.uniform(-0.42, 0.42); run = rd.random() < 0.05
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0, matrix=Matrix.Translation((x, 0.0, z)) @ Matrix.Diagonal((r * rd.uniform(0.85, 1.1), r * 0.45, r * (rd.uniform(3.0, 9.0) if run else rd.uniform(0.95, 1.25)), 1.0)))
    glass = mesh_obj("drops", dropsf, water, (0.15, 0.56, z0 + 1.5)); glass.visible_shadow = False
    dark = principled("frame", (0.006, 0.006, 0.007), 0.4)
    boxes("frame", [((-0.62, 0.56, z0 + 1.5), (0.045, 0.06, 2.4)), ((1.05, 0.56, z0 + 1.5), (0.045, 0.06, 2.4)), ((0, 0.56, z0 + 1.02), (3.4, 0.07, 0.05)), ((0, 0.50, z0 + 0.98), (3.4, 0.22, 0.03))], dark)
    return {"glass": glass}


# ---------------------------------------------------------------- a dark room for the data: a wire, bars, a calendar
def dark_room(depth=14.0, width=40.0, floor=0.14, haze=0.0):
    """A black gallery: a polished dark floor that mirrors whatever glows, a back wall that barely takes light. Things stand at about y = 0."""
    night((0, 0, 0), 0.0)
    boxes("floor", [((0, 0, -0.05), (width, depth * 2, 0.1))], principled("gallery_floor", (0.012, 0.013, 0.016), floor, spec=0.7, coat=0.4))
    boxes("backwall", [((0, depth * 0.5, 4), (width, 0.2, 8.2))], principled("gallery_wall", (0.02, 0.021, 0.025), 0.6))


def wire(points, col=AMBER, strength=9.0, r=0.011, name="wire", light_power=0.0):
    """A glowing wire through the points (x, y, z)."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("POLY"); sp.points.add(len(points) - 1)
    for p, q in zip(sp.points, points): p.co = (*q, 1)
    cu.bevel_depth = r; cu.bevel_resolution = 3; cu.use_fill_caps = True; o = link(bpy.data.objects.new(name, cu)); cu.materials.append(glow(name, col, strength)); o["a"] = 1.0; o.visible_shadow = False
    return o


def draw_on(o, t0, t1):
    """Let a wire draw itself from its first point to its last between two times."""
    cu = o.data; cu.bevel_factor_end = 0.0; cu.keyframe_insert("bevel_factor_end", frame=fr(0)); cu.keyframe_insert("bevel_factor_end", frame=fr(t0))
    cu.bevel_factor_end = 1.0; cu.keyframe_insert("bevel_factor_end", frame=fr(t1)); _linear(cu)


def dot(loc, col=WHITE, strength=14.0, r=0.035, t0=None, dur=0.4):
    """A small glowing bead (a marked day on a wire). With t0 it swells into being at that second."""
    o = mesh_obj("dot", lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r), glow("dot", col, strength), loc); o.visible_shadow = False
    if t0 is not None: K(o, "scale", 0, (0.001,) * 3); K(o, "scale", max(0.0, t0), (0.001,) * 3); K(o, "scale", t0 + dur, (1, 1, 1))
    return o


def grow(o, t0, t1, z=True):
    """Let an object rise from the floor (scale in Z about its origin) between two times."""
    K(o, "scale", 0, (1, 1, 0.001)); K(o, "scale", max(0.0, t0), (1, 1, 0.001)); K(o, "scale", t1, (1, 1, 1))


def calendar_strip(first, last, marks, k=0.11, z=1.45, tile=0.092, y=0.0):
    """Every day from `first` to `last` as a small tile in a row on a dark wall, k metres a day (see day_x): weekdays faint, weekends fainter,
    month names above, the day of the month under each Monday; marks = {date: colour} are the days that glow. Returns {date: tile}."""
    night((0, 0, 0), 0.0)
    boxes("floor", [((4, y - 6, -0.05), (40, 14, 0.1))], principled("floor", (0.012, 0.013, 0.016), 0.16, spec=0.7, coat=0.4))
    boxes("wall", [((4, y + 0.12, 2.5), (40, 0.2, 5))], principled("wall", (0.022, 0.023, 0.027), 0.5))
    boxes("rail", [((4, y + 0.0, z - tile * 0.95), (40, 0.03, 0.006))], principled("rail", (0.3, 0.3, 0.31), 0.3, metal=1.0))
    wk = glow("weekday", (0.55, 0.62, 0.75), 0.22); we = glow("weekend", (0.3, 0.33, 0.4), 0.05); ink = glow("cal_ink", (0.7, 0.74, 0.8), 1.3); out = {}; d = first; wkd, wed = [], []
    while d <= last:
        x = day_x(d, 0.0, k, first)
        if d in marks:
            out[d] = mesh_obj("mark", lambda bm: _cube(bm, (0, 0, 0), (tile, 0.012, tile * 1.5)), glow("mark", marks[d], 9.0), (x, y - 0.012, z + tile * 0.25), smooth=False)
        elif d.weekday() >= 5: wed.append(((x, y, z), (tile, 0.01, tile)))
        else: wkd.append(((x, y, z), (tile, 0.01, tile)))
        if d.weekday() == 0 or d in marks: wtext(str(d.day), (x, y - 0.02, z - tile * 1.9), 0.05, ink, "bold", "CENTER")
        if d.day == 1 or d == first: wtext(d.strftime("%B").upper(), (x - tile / 2, y - 0.02, z + tile * 1.6), 0.085, ink, "bold", space=1.4)
        d += datetime.timedelta(days=1)
    boxes("weekdays", wkd, wk); boxes("weekends", wed, we)
    return out
