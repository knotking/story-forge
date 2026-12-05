"""Claymation: a stop-motion clay look for a film. A story asks for it with `"style": "clay"` in story.json.

`apply(scene, cfg)` is called by run.py after the story's scene.py has run and the film is finished (sound, subtitles, blinks),
so it reaches whatever is in the scene: sets, cast, props, library scenes. It does four things, and all of them are stored in
the .blend, so stills, the draft, the final render, previs and exports show the same film without any script running:

  materials   every surface becomes matte, waxy clay: no metal, high roughness, low specular, a little sheen,
              colours a little warmer and more saturated, and a lumpy thumbprint bump from one shared node group (CLAY_GROUP).
              Glass and other see-through materials are left alone; glowing ones (lamps, screens, eyes) keep their glow and get a
              gentler bump; materials painted from an image (a face from a photo) keep their colours. Light passing a little
              way into the clay (subsurface) is off by default because it adds about a fifth to the render time: `"sss": true`.
  boil        the bump changes a little with every shown picture, as clay does when it is re-posed: the noise is 4D and its W is
              a number on the scene ("sf_boil") keyed to the frame number and stepped like everything else.
  on twos     every animation curve gets a Stepped modifier, so a pose is held for two frames (12 pictures a second at 24 fps).
              The frame rate, the frame count and the sound are untouched: the film is as long as before and stays in sync.
              Keys and camera cuts are moved onto the frames that are shown (at most a frame or two, so a blink still closes).
              Burned-in subtitles are not stepped.
  table-top   softer shadows (wider sun, larger lamps), the picture a third of a stop darker with a little more contrast (matte clay
              washes out under bright set lights), and a shallow depth of field focused on each camera's target, opened just
              enough that the background goes soft while people a step in front of or behind the focus stay readable.

Settings, all optional, under `"clay"` in story.json: `"step"` (frames each pose is held, default 2; 1 turns stepping off),
`"boil"` (0 to 2, default 1; 0 is a still surface), `"bump"` (0 to 2, default 1), `"dof"` (true/false, default true),
`"blur"` (0 to 2, default 1: how soft the background gets), `"sss"` (true for subsurface light, slower). A film with burned-in subtitles gets no depth of field, because the
subtitles hang just in front of the lens and would blur.
"""
import bpy, colorsys, math

CLAY_GROUP = "SF_Clay_Bump"
BOIL = "sf_boil"                        # the scene's custom property that the bump reads as its fourth dimension
SKIP = ("CS_Subtitle",)                 # materials that are not part of the set


def settings(cfg):
    c = cfg.get("clay") if isinstance(cfg.get("clay"), dict) else {}
    num = lambda k, d, lo, hi: max(lo, min(hi, float(c.get(k, d)))) if isinstance(c.get(k, d), (int, float)) and not isinstance(c.get(k, d), bool) else d
    return {"step": int(num("step", 2, 1, 6)), "boil": num("boil", 1.0, 0.0, 2.0), "bump": num("bump", 1.0, 0.0, 2.0),
            "dof": c.get("dof", True) is not False, "blur": num("blur", 1.0, 0.0, 2.0), "sss": c.get("sss") is True}


def wanted(cfg):
    return cfg.get("style") == "clay"


def _fcurves(action):
    try:
        return list(action.fcurves)
    except Exception:
        out = []
        for l in action.layers:
            for s in l.strips:
                for cb in s.channelbags: out += list(cb.fcurves)
        return out


def _enum(owner, prop, value):
    """Set an enum only if this Blender has that value. Returns whether it was set."""
    try:
        if value in [i.identifier for i in owner.bl_rna.properties[prop].enum_items]:
            setattr(owner, prop, value); return True
    except Exception: pass
    return False


def _snap_keys(fc, step):
    """Move a curve's keys onto the frames that are shown (1, 1 + step, ...), so a held picture shows the pose that was keyed, not a
    blend of two: a blink closes fully, a mouth takes the shape the voice asked for. A key moves back to the start of its pair, or on
    to the next pair when the key before it already took that one; it never passes a neighbour, and moves less than `step` frames."""
    prev = None
    for kp in fc.keyframe_points:
        x = int(round(kp.co.x)); g = x - ((x - 1) % step)
        new = g if prev is None or prev < g else g + step if prev < g + step else x
        if prev is not None and new <= prev: new = x
        if new != x or kp.co.x != new:
            d = new - kp.co.x; kp.co.x += d; kp.handle_left.x += d; kp.handle_right.x += d
        prev = new
    fc.update()


def _step_action(action, step, snap=True):
    n = 0
    for fc in _fcurves(action):
        if any(m.type == 'STEPPED' for m in fc.modifiers): continue
        if snap: _snap_keys(fc, step)
        m = fc.modifiers.new('STEPPED'); m.frame_step = step; m.frame_offset = 1; n += 1      # frames 1-2 show frame 1, 3-4 show frame 3, ...
    return n


def clay_color(c, warm=1.0):
    """A colour as clay: a little more saturated, a little warmer, never quite black or white."""
    h, s, v = colorsys.rgb_to_hsv(*[max(0.0, min(1.0, x)) for x in c[:3]])
    s = min(1.0, s * 1.15 + (0.02 if s > 0.02 else 0.0)); v = 0.015 + v * 0.95
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return (min(1.0, r * (1 + 0.04 * warm)), g, b * (1 - 0.07 * warm))


def bump_group(st, scene=None):
    """The shared bump: big soft lumps and fine fingerprints in object space, part of it re-drawn at every shown picture."""
    ng = bpy.data.node_groups.get(CLAY_GROUP)
    if ng: bpy.data.node_groups.remove(ng)
    ng = bpy.data.node_groups.new(CLAY_GROUP, "ShaderNodeTree")
    ng.interface.new_socket(name="Strength", in_out='INPUT', socket_type='NodeSocketFloat').default_value = 1.0
    ng.interface.new_socket(name="Normal", in_out='OUTPUT', socket_type='NodeSocketVector')
    N, L = ng.nodes, ng.links
    gin = N.new("NodeGroupInput"); gout = N.new("NodeGroupOutput"); tc = N.new("ShaderNodeTexCoord")
    clock = N.new("ShaderNodeAttribute"); clock.label = "boil clock"             # reads the scene's "sf_boil" number (a uniform: changing it costs nothing)
    _enum(clock, "attribute_type", 'VIEW_LAYER'); clock.attribute_name = BOIL
    tick = next((o for o in clock.outputs if o.type == 'VALUE' and o.name != "Alpha"), clock.outputs[0])

    def noise(scale, detail, animated):
        t = N.new("ShaderNodeTexNoise")
        if animated: _enum(t, "noise_dimensions", '4D')
        t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = detail; t.inputs["Roughness"].default_value = 0.55
        L.new(tc.outputs["Object"], t.inputs["Vector"])
        if animated and "W" in t.inputs: L.new(tick, t.inputs["W"])
        return t.outputs[0]

    def math_(op, a, b):
        m = N.new("ShaderNodeMath"); _enum(m, "operation", op)
        for sock, v in ((m.inputs[0], a), (m.inputs[1], b)):
            if isinstance(v, (int, float)): sock.default_value = v
            else: L.new(v, sock)
        return m.outputs[0]

    boil = st["boil"]
    # three noises only, with few octaves: the bump is the dearest part of the look (a bump reads its height three times a sample)
    h = math_('MULTIPLY', noise(5.0, 0.0, False), 1.0)                                   # lumps that stay put: the shape of the model
    h = math_('ADD', h, math_('MULTIPLY', noise(8.0, 0.0, True), 0.32 * boil))           # lumps that move a little between pictures
    h = math_('ADD', h, math_('MULTIPLY', noise(50.0, 1.0, False), 0.2))                 # fingerprints
    b = N.new("ShaderNodeBump"); b.inputs["Distance"].default_value = 0.045
    L.new(h, b.inputs["Height"]); L.new(math_('MULTIPLY', gin.outputs["Strength"], 0.9 * st["bump"]), b.inputs["Strength"])
    L.new(b.outputs["Normal"], gout.inputs["Normal"])
    # the clock: the frame number times an odd constant, held like every other curve, so each shown picture has its own surface.
    # It is a number on the scene and not a value inside the node tree: an animated node makes Blender prepare every clay material
    # again at each frame, which cost a quarter of the render time.
    if scene is not None and st["boil"] > 0:
        old = [fc for fc in (_fcurves(scene.animation_data.action) if scene.animation_data and scene.animation_data.action else []) if fc.data_path == f'["{BOIL}"]']
        if not old:
            scene[BOIL] = 0.0; scene.keyframe_insert(f'["{BOIL}"]', frame=1)
            scene[BOIL] = 1000 * 1.37; scene.keyframe_insert(f'["{BOIL}"]', frame=1001)
            for fc in _fcurves(scene.animation_data.action):
                if fc.data_path != f'["{BOIL}"]': continue
                fc.extrapolation = 'LINEAR'
                for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'
                if not fc.modifiers:
                    m = fc.modifiers.new('STEPPED'); m.frame_step = max(1, st["step"]); m.frame_offset = 1
    return ng


def _see_through(m, sh):
    a = sh.inputs.get("Alpha"); t = sh.inputs.get("Transmission Weight")
    return (a is not None and (a.is_linked or a.default_value < 0.999)) or (t is not None and (t.is_linked or t.default_value > 0.01)) \
        or getattr(m, "surface_render_method", "") == 'BLENDED'


def _from_image(sock):
    seen = set(); todo = [l.from_node for l in sock.links]
    while todo:
        n = todo.pop()
        if n.name in seen: continue
        seen.add(n.name)
        if n.type == "TEX_IMAGE": return True
        todo += [l.from_node for i in n.inputs for l in i.links]
    return False


def clay_material(m, group, st=None):
    """Turn one material into clay. Returns what was done: "clay", "glow", "image", or None when it was left alone."""
    if not m or not m.node_tree or m.name.startswith(SKIP): return None
    nt = m.node_tree; N, L = nt.nodes, nt.links
    if any(n.type == "GROUP" and n.node_tree and n.node_tree.name.split(".")[0] == CLAY_GROUP for n in N):
        for n in N:
            if n.type == "GROUP" and n.node_tree and n.node_tree.name.split(".")[0] == CLAY_GROUP: n.node_tree = group      # built again in a live session
        return "clay"
    sh = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None)
    if sh is None or _see_through(m, sh): return None
    I = sh.inputs; st = st or settings({})
    es = I.get("Emission Strength"); glow = es is not None and (es.is_linked or es.default_value > 0.05)
    image = _from_image(I["Base Color"])

    def fix(name, value):
        s = I.get(name)
        if s is None: return
        for l in list(s.links): L.remove(l)
        s.default_value = value
    fix("Metallic", 0.0); fix("Roughness", 0.5 if glow else 0.8); fix("Specular IOR Level", 0.28); fix("Coat Weight", 0.0)
    fix("Sheen Weight", 0.0 if image else 0.15); fix("Sheen Roughness", 0.6)
    if not image and not glow:
        fix("Subsurface Weight", 0.1 if st["sss"] else 0.0); fix("Subsurface Scale", 0.04)
    base = I["Base Color"]
    if not image:
        if base.is_linked:                                   # a pattern (checks, bricks, wood grain, painted vertices): grade what comes out of it
            src = base.links[0].from_socket; hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 1.15
            warm = N.new("ShaderNodeMix"); ok = _enum(warm, "data_type", 'RGBA') and _enum(warm, "blend_type", 'MULTIPLY')
            L.new(src, hs.inputs["Color"])
            if ok:
                warm.inputs[0].default_value = 1.0; a, b_, res = [s for s in warm.inputs if s.type == 'RGBA'][:2] + [next(s for s in warm.outputs if s.type == 'RGBA')]
                b_.default_value = (1.0, 0.97, 0.91, 1.0); L.new(hs.outputs["Color"], a); L.new(res, base)
            else:
                N.remove(warm); L.new(hs.outputs["Color"], base)
        else:
            base.default_value = (*clay_color(base.default_value), base.default_value[3])
    nrm = I.get("Normal")
    if nrm is not None and not nrm.is_linked:                # a material with its own bump (cookie dough) keeps it
        g = N.new("ShaderNodeGroup"); g.node_tree = group; g.inputs["Strength"].default_value = 0.35 if (glow or image) else 1.0
        L.new(g.outputs["Normal"], nrm)
    return "glow" if glow else "image" if image else "clay"


def materials(objects, st, scene=None):
    """Clay for every material these objects wear. Returns how many were changed. With `scene`, the surface also boils."""
    group = bump_group(st, scene); seen = set(); n = 0
    for o in objects:
        if o.name.startswith("Sub_"): continue
        for sl in getattr(o, "material_slots", []):
            m = sl.material
            if m and m.name not in seen:
                seen.add(m.name); n += bool(clay_material(m, group, st))
    return n


def lighting(scene, st):
    """A miniature set on a table: soft shadows, and a shallow depth of field on every camera."""
    for o in scene.collection.all_objects:
        if o.type == 'LIGHT':
            d = o.data
            if d.type == 'SUN': d.angle = max(d.angle, math.radians(9))
            elif d.type in ('POINT', 'SPOT'): d.shadow_soft_size = max(d.shadow_soft_size, 0.45)
    vs = scene.view_settings                                  # a touch darker and richer, so matte clay does not wash out under bright set lights
    if scene.get("sf_clay_exposure") is None or abs(scene["sf_clay_exposure"] - vs.exposure) > 1e-4:      # not already done to this scene (a live rebuild)
        vs.exposure -= 0.3; scene["sf_clay_exposure"] = vs.exposure
        looks = [i.identifier for i in vs.bl_rna.properties["look"].enum_items]
        want = next((l for l in looks if l.endswith("Medium High Contrast")), None)
        if want and vs.look in ("None", ""):
            try: vs.look = want
            except TypeError: pass
    if not st["dof"] or st["blur"] <= 0: return
    marks = {m.camera.name: m.frame for m in scene.timeline_markers if m.camera}; keep = scene.frame_current
    for o in scene.collection.all_objects:
        if o.type != 'CAMERA': continue
        tr = next((c for c in o.constraints if c.type == 'TRACK_TO' and c.target), None)
        if tr is None: continue
        scene.frame_set(max(1, marks.get(o.name, 1))); bpy.context.view_layer.update()
        s = max(0.5, (tr.target.matrix_world.translation - o.matrix_world.translation).length); f = o.data.lens / 1000.0
        # an f-number that blurs something 1.5 m behind the focus by about 1/300 of the picture's width (still a readable face),
        # which leaves the far background several times softer: the shallow focus of a lens close to a small model
        coc = o.data.sensor_width / 1000.0 / 300.0 * st["blur"]
        o.data.dof.use_dof = True; o.data.dof.focus_object = tr.target
        o.data.dof.aperture_fstop = max(0.1, f * f * 1.5 / (coc * (s + 1.5) * s))
    scene.frame_set(keep)


def stepping(scene, st):
    """Hold every pose for `step` frames: a Stepped modifier on each animation curve of everything in the scene."""
    step = st["step"]
    if step <= 1: return 0
    owners = []
    for o in scene.collection.all_objects:
        if o.name.startswith("Sub_"): continue                # subtitles appear exactly with the words
        owners += [o, o.data, getattr(o.data, "shape_keys", None)]
        for sl in getattr(o, "material_slots", []):
            if sl.material: owners += [sl.material, sl.material.node_tree]
    if scene.world: owners += [scene.world, scene.world.node_tree]
    actions = {}
    for x in owners:
        ad = getattr(x, "animation_data", None) if x is not None else None
        if ad and ad.action: actions[ad.action.name] = ad.action
    n = sum(_step_action(a, step) for a in actions.values())
    for mk in scene.timeline_markers:                         # a cut lands on the first frame of a held pair
        if mk.camera: mk.frame = max(1, mk.frame - ((mk.frame - 1) % step))
    return n


def apply(scene, cfg):
    """The whole look, on a finished film scene."""
    st = settings(cfg)
    if cfg.get("subtitles"): st["dof"] = False                # burned-in subtitles sit just in front of the lens and would be blurred with the foreground
    n = materials(list(scene.collection.all_objects), st, scene)
    lighting(scene, st)
    curves = stepping(scene, st)
    scene["sf_style"] = "clay"
    print(f"[storyforge] clay look: {n} materials, {curves} curves held on {st['step']}s" + ("" if st["dof"] else ", no depth of field"))
