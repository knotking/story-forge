"""Procedural stylized hero figures (parametric body, painted suit, accessories). Use via cast.make("hero:<id>")."""
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from .kit import link

SKIN = (0.78, 0.50, 0.38)
HC = Vector((0, -0.015, 1.648))           # head centre
HR = Vector((0.079, 0.096, 0.117))        # skull radii


# ---------------------------------------------------------------- primitives
def frame(A, B):
    ax = (B - A).normalized()
    ref = Vector((0, -1, 0)); ref = ref - ax * ref.dot(ax)
    if ref.length < 0.4:
        ref = Vector((0, 0, 1)) - ax * ax.z
    ref.normalize()
    return ref, ax.cross(ref), ax


def ell(bm, c, radii, rot=None, seg=24):
    M = Matrix.Translation(Vector(c))
    if rot is not None:
        M = M @ rot.to_4x4()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg * 2 // 3), radius=1,
                              matrix=M @ Matrix.Diagonal((*radii, 1)))


def cap(bm, A, B, r1, r2, seg=24):
    A = Vector(A); B = Vector(B)
    ref, side, ax = frame(A, B)
    R = Matrix((ref, side, ax)).transposed()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=(B - A).length,
                          matrix=Matrix.Translation((A + B) / 2) @ R.to_4x4())
    ell(bm, A, (r1, r1, r1), seg=seg); ell(bm, B, (r2, r2, r2), seg=seg)


def muscle(bm, A, B, t, of, radii):
    ref, side, ax = frame(A, B)
    ell(bm, A + (B - A) * t + ref * of, radii, Matrix((ref, side, ax)).transposed())


def new_obj(name, bm_or_mesh):
    if isinstance(bm_or_mesh, bpy.types.Mesh):
        me = bm_or_mesh
    else:
        me = bpy.data.meshes.new(name); bm_or_mesh.to_mesh(me)
    ob = bpy.data.objects.new(name, me)
    link(ob)
    return ob


def bake(ob):
    dg = bpy.context.evaluated_depsgraph_get(); dg.update()
    me2 = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    old = ob.data; ob.modifiers.clear(); ob.data = me2; bpy.data.meshes.remove(old)


def blobify(ob, voxel, smooth):
    m = ob.modifiers.new("Remesh", 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = voxel
    bake(ob)
    m = ob.modifiers.new("Smooth", 'SMOOTH'); m.factor = 1.0; m.iterations = smooth
    bake(ob)
    ob.data.shade_smooth()


def mat(name, color, metal=0.0, rough=0.5, emit=0.0):
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Metallic"].default_value = metal; b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1); b.inputs["Emission Strength"].default_value = emit
    return m


def paint_mat():
    m = bpy.data.materials.get("Hero_Paint")
    if m:
        return m
    m = bpy.data.materials.new("Hero_Paint"); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    c = nt.nodes.new("ShaderNodeAttribute"); c.attribute_name = "col"
    p = nt.nodes.new("ShaderNodeAttribute"); p.attribute_name = "pbr"
    s = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(p.outputs["Vector"], s.inputs[0])
    k = nt.nodes.new("ShaderNodeMath"); k.operation = 'MULTIPLY'; k.inputs[1].default_value = 6.0
    nt.links.new(s.outputs[2], k.inputs[0])
    nt.links.new(c.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(c.outputs["Color"], b.inputs["Emission Color"])
    nt.links.new(s.outputs[0], b.inputs["Metallic"]); nt.links.new(s.outputs[1], b.inputs["Roughness"])
    nt.links.new(k.outputs[0], b.inputs["Emission Strength"])
    return m


class Paint:
    def __init__(s, N, color, metal=0.0, rough=0.5):
        s.c = np.tile(np.array(color, 'f'), (N, 1)); s.p = np.tile(np.array((metal, rough, 0), 'f'), (N, 1))

    def set(s, m, color=None, metal=None, rough=None, emit=None):
        if color is not None: s.c[m] = color
        if metal is not None: s.p[m, 0] = metal
        if rough is not None: s.p[m, 1] = rough
        if emit is not None: s.p[m, 2] = emit

    def skin(s, m, color=SKIN):
        s.set(m, color, 0.0, 0.5, 0.0)

    def write(s, ob):
        me = ob.data; N = len(me.vertices)
        a = me.color_attributes.new("col", 'FLOAT_COLOR', 'POINT')
        a.data.foreach_set('color', np.concatenate([s.c, np.ones((N, 1), 'f')], 1).ravel())
        b = me.attributes.new("pbr", 'FLOAT_VECTOR', 'POINT'); b.data.foreach_set('vector', s.p.ravel())
        me.materials.clear(); me.materials.append(paint_mat()); me.update()


def verts(ob):
    me = ob.data; N = len(me.vertices)
    co = np.empty(N * 3, 'f'); me.vertices.foreach_get('co', co)
    no = np.empty(N * 3, 'f'); me.vertices.foreach_get('normal', no)
    return co.reshape(N, 3), no.reshape(N, 3)


# ---------------------------------------------------------------- body
def joints(sw=1.0, bulk=1.0, over=None):
    dx = 0.205 * (sw - 1) + (bulk - 1) * 0.08
    J = {'pelvis': (0, 0, 0.98), 'waist': (0, 0, 1.12), 'ribs': (0, -0.01, 1.27), 'chest': (0, -0.015, 1.40),
         'neck0': (0, 0.005, 1.49), 'neck1': (0, -0.005, 1.575)}
    lx = (bulk - 1) * 0.06
    for s, n in ((1, 'L'), (-1, 'R')):
        J.update({'sh' + n: (s * 0.205 * sw, 0, 1.435), 'el' + n: (s * (0.29 + dx), 0.03, 1.155),
                  'wr' + n: (s * (0.33 + dx), -0.06, 0.915), 'ha' + n: (s * (0.34 + dx), -0.085, 0.82),
                  'hip' + n: (s * (0.092 + lx), 0, 0.94), 'kn' + n: (s * (0.115 + lx * 1.6), -0.035, 0.52),
                  'an' + n: (s * (0.14 + lx * 2), 0.02, 0.09), 'toe' + n: (s * (0.165 + lx * 2.2), -0.16, 0.04)})
    if over: J.update(over)
    return {k: Vector(v) for k, v in J.items()}


def build_body(name, J, bulk=1.0, tw=1.0, td=1.0, sw=1.0, pw=1.0, abs_=True, chest=(0.092, 0.044, 0.068)):
    T = bmesh.new(); A_ = bmesh.new(); L_ = bmesh.new(); b = bulk
    ell(T, (0, 0.005, 0.985), (0.150 * pw, 0.102 * td, 0.11))
    ell(T, (0, -0.005, 1.12), (0.146 * tw, 0.097 * td, 0.14))
    ell(T, (0, 0.0, 1.29), (0.176 * tw, 0.115 * td, 0.17))
    cap(T, J['shL'], J['shR'], 0.064 * td, 0.064 * td)
    cap(T, J['neck0'] + Vector((0, 0.01, -0.04)), J['neck1'], 0.056 * b, 0.05 * b)
    for s in (1, -1):
        ell(T, (s * 0.068 * pw, 0.045 * td, 0.945), (0.075 * pw, 0.066 * td, 0.08))
        ell(T, (s * 0.083 * tw, -0.080 * td, 1.375), (chest[0] * tw, chest[1] * td, chest[2]))
        ell(T, (s * 0.105 * tw, 0.035 * td, 1.30), (0.088 * tw, 0.08 * td, 0.16))
        cap(T, (s * 0.02, 0.02, 1.50), (s * 0.16 * sw, 0.012, 1.46), 0.048 * b, 0.046 * b)
        if abs_:
            ell(T, (s * 0.046 * tw, -0.074 * td, 1.20), (0.042 * tw, 0.03 * td, 0.05))
            ell(T, (s * 0.046 * tw, -0.077 * td, 1.105), (0.042 * tw, 0.03 * td, 0.05))
    for s, n in ((1, 'L'), (-1, 'R')):
        sh, el, wr = J['sh' + n], J['el' + n], J['wr' + n]
        ell(A_, sh + Vector((s * 0.008, 0, -0.02)), (0.066 * b, 0.07 * b, 0.095))
        cap(A_, sh, el, 0.056 * b, 0.046 * b)
        muscle(A_, sh, el, 0.5, 0.016 * b, (0.05 * b, 0.049 * b, 0.11))
        muscle(A_, sh, el, 0.5, -0.018 * b, (0.048 * b, 0.048 * b, 0.12))
        cap(A_, el, wr, 0.046 * b, 0.031 * b)
        muscle(A_, el, wr, 0.28, 0, (0.049 * b, 0.052 * b, 0.10))
        hip, kn, an, toe = J['hip' + n], J['kn' + n], J['an' + n], J['toe' + n]
        cap(L_, hip, kn, 0.084 * b, 0.058 * b)
        muscle(L_, hip, kn, 0.42, 0.022 * b, (0.07 * b, 0.072 * b, 0.19))
        muscle(L_, hip, kn, 0.40, -0.02 * b, (0.064 * b, 0.068 * b, 0.18))
        ell(L_, kn + Vector((0, -0.012, 0)), (0.055 * b, 0.055 * b, 0.06))
        cap(L_, kn, an, 0.054 * b, 0.038 * b)
        muscle(L_, kn, an, 0.27, -0.024 * b, (0.055 * b, 0.055 * b, 0.125))
        cap(L_, an + Vector((0, 0.01, -0.02)), toe, 0.044 * b, 0.035 * b)
        ell(L_, an + Vector((0, 0.035, -0.048)), (0.041 * b, 0.046 * b, 0.045))
        ell(L_, toe, (0.047 * b, 0.055 * b, 0.034))
    trees = {'T': BVHTree.FromBMesh(T), 'A': BVHTree.FromBMesh(A_), 'L': BVHTree.FromBMesh(L_)}
    for part in (A_, L_):
        tmp = bpy.data.meshes.new("_tmp"); part.to_mesh(tmp); T.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    bmesh.ops.bisect_plane(T, geom=T.verts[:] + T.edges[:] + T.faces[:], plane_co=(0, 0, 0.004),
                           plane_no=(0, 0, -1), clear_outer=True)
    ob = new_obj(name, T)
    blobify(ob, 0.007, 10)
    return ob, trees


class Info:
    pass


def analyze(ob, trees, J):
    co, no = verts(ob); N = len(co)
    kind = np.empty(N, 'U1')
    for i in range(N):
        v = Vector(co[i]); best = (1e9, 'T')
        for k in 'TAL':
            d = trees[k].find_nearest(v)[3]
            if d < best[0]: best = (d, k)
        kind[i] = best[1]
    chains = {'T': [['pelvis', 'waist', 'ribs', 'chest', 'neck0', 'neck1']],
              'A': [['sh' + n, 'el' + n, 'wr' + n, 'ha' + n] for n in 'LR'],
              'L': [['hip' + n, 'kn' + n, 'an' + n, 'toe' + n] for n in 'LR']}
    u = np.zeros(N, 'f'); ang = np.zeros(N, 'f')
    for k in 'TAL':
        idx = np.where(kind == k)[0]; c = co[idx]; bd = np.full(len(idx), 1e9)
        uu = np.zeros(len(idx), 'f'); aa = np.zeros(len(idx), 'f')
        for ch in chains[k]:
            acc = 0.0
            for a, b in zip(ch, ch[1:]):
                A = J[a]; B = J[b]; L = (B - A).length; A2 = np.array(A); AB = np.array(B - A)
                t = np.clip(((c - A2) @ AB) / (L * L), 0, 1); r = c - (A2 + t[:, None] * AB)
                d = np.linalg.norm(r, axis=1); ref, side, ax = frame(A, B)
                better = d < bd; bd[better] = d[better]; uu[better] = (acc + t * L)[better]
                aa[better] = np.arctan2(r @ np.array(side), r @ np.array(ref))[better]; acc += L
        u[idx] = uu; ang[idx] = aa
    i = Info(); i.N = N
    i.T = kind == 'T'; i.A = kind == 'A'; i.L = kind == 'L'
    i.xs = co[:, 0]; i.x = np.abs(co[:, 0]); i.y = co[:, 1]; i.z = co[:, 2]; i.sx = np.sign(co[:, 0])
    i.nx = no[:, 0]; i.ny = no[:, 1]; i.nz = no[:, 2]; i.u = u; i.ang = ang
    i.UA = (J['elL'] - J['shL']).length; i.FA = (J['wrL'] - J['elL']).length
    i.TH = (J['knL'] - J['hipL']).length; i.SH = (J['anL'] - J['knL']).length
    i.tang = np.arctan2(co[:, 0], -co[:, 1])      # angle around the torso axis, 0 = front
    return i


# ---------------------------------------------------------------- hands
def build_hands(name, J, hb=1.0):
    H = bmesh.new()
    for s, n in ((1, 'L'), (-1, 'R')):
        W = J['wr' + n]; d = (J['ha' + n] - W).normalized()
        m = Vector((-s, 0, 0)); m = m - d * m.dot(d)
        if m.length < 0.3: m = Vector((0, 0, -1)) - d * (-d.z)
        m.normalize(); f = d.cross(m)
        if f.y > 0 or (abs(f.y) < 0.2 and f.z < 0): f = -f
        R = Matrix((f, m, d)).transposed()
        cap(H, W - d * 0.04 * hb, W + d * 0.015 * hb, 0.031 * hb, 0.029 * hb, 16)
        ell(H, W + d * 0.052 * hb, (0.043 * hb, 0.017 * hb, 0.052 * hb), R, 16)
        for k in range(4):
            p = W + (d * (0.092 - 0.004 * abs(k - 1.2)) + f * (0.031 - k * 0.0205)) * hb
            a = math.radians(12 + k * 3); r = (0.0105 - 0.0006 * k) * hb
            for ln, da in ((0.042, 0), (0.027, 28), (0.021, 30)):
                a += math.radians(da)
                q = p + (d * math.cos(a) + m * math.sin(a)) * ln * hb * (1 - 0.07 * abs(k - 1))
                cap(H, p, q, r, r * 0.92, 12); p = q; r *= 0.92
        p = W + (d * 0.03 + f * 0.036 + m * 0.004) * hb
        q = p + (d * 0.62 + f * 0.68 + m * 0.25).normalized() * 0.042 * hb; cap(H, p, q, 0.014 * hb, 0.0125 * hb, 12)
        q2 = q + (d * 0.9 + f * 0.25 + m * 0.35).normalized() * 0.032 * hb; cap(H, q, q2, 0.0125 * hb, 0.011 * hb, 12)
    ob = new_obj(name, H)
    blobify(ob, 0.003 * max(1.0, hb), 4)
    return ob


# ---------------------------------------------------------------- head
def build_head(name, hs=1.0, jaw=0.30, nose=True, brow=False, hair=()):
    S = bmesh.new(); Hh = bmesh.new(); R = HR * hs
    ell(S, HC, R, seg=48)
    for v in S.verts:
        p = v.co - HC; z = p.z / R.z
        if z < 0:
            k = (-z) ** 1.4; p.x *= 1 - jaw * k
            if p.y > 0: p.y *= 1 - 0.25 * k
        if p.y > 0: p.y *= 1.06
        v.co = HC + p
    if nose:
        ell(S, HC + Vector((0, -0.092, -0.012)) * hs, (0.012 * hs, 0.014 * hs, 0.024 * hs), seg=12)
    if brow:
        ell(S, HC + Vector((0, -0.082, 0.032)) * hs, (0.062 * hs, 0.022 * hs, 0.018 * hs), seg=12)
    for off, rad in hair:
        ell(Hh, HC + Vector(off) * hs, tuple(x * hs for x in rad), seg=24)
    trees = (BVHTree.FromBMesh(S), BVHTree.FromBMesh(Hh) if hair else None)
    if hair:
        tmp = bpy.data.meshes.new("_tmp"); Hh.to_mesh(tmp); S.from_mesh(tmp); bpy.data.meshes.remove(tmp)
    ob = new_obj(name, S)
    blobify(ob, 0.003, 3)
    co, no = verts(ob); N = len(co)
    hm = np.zeros(N, bool)
    if hair:
        for i in range(N):
            v = Vector(co[i])
            hm[i] = trees[1].find_nearest(v)[3] < trees[0].find_nearest(v)[3]
    p = (co - np.array(HC)) / np.array(R)
    return ob, p, hm


def face(P, p, brow_col=(0.05, 0.03, 0.02), iris=(0.03, 0.06, 0.12), skin=SKIN, mouth=True):
    front = p[:, 1] < -0.2; ax = np.abs(p[:, 0]); z = p[:, 2]
    e = ((ax - 0.36) / 0.17) ** 2 + ((z - 0.08) / 0.075) ** 2
    P.set(front & (e < 1.25), (0.02, 0.015, 0.015), 0, 0.4)
    P.set(front & (e < 1), (0.85, 0.85, 0.85), 0, 0.25)
    P.set(front & (((ax - 0.36) / 0.08) ** 2 + ((z - 0.08) / 0.08) ** 2 < 1), iris, 0, 0.2)
    P.set(front & (ax > 0.16) & (ax < 0.60) & (z > 0.215 - 0.05 * (ax - 0.16)) & (z < 0.285 - 0.05 * (ax - 0.16)), brow_col, 0, 0.6)
    if mouth:
        P.set(front & (ax < 0.25) & (np.abs(z + 0.50 - 0.1 * ax) < 0.022), (0.28, 0.08, 0.08), 0, 0.5)


CAP_HAIR = ((0, 0.014, 0.016), (0.0837, 0.1018, 0.124))


# ---------------------------------------------------------------- accessories
def star_mesh(name, r_out, r_in, n=5):
    bm = bmesh.new(); c = bm.verts.new((0, 0, 0)); ring = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in; a = math.pi / 2 + i * math.pi / n
        ring.append(bm.verts.new((r * math.cos(a), 0, r * math.sin(a))))
    for i in range(2 * n):
        bm.faces.new((c, ring[i], ring[(i + 1) % (2 * n)]))
    bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=3, use_grid_fill=True)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return me


def stick_on(ob, target, offset=0.003):
    m = ob.modifiers.new("SW", 'SHRINKWRAP'); m.target = target; m.wrap_method = 'PROJECT'
    m.use_project_y = True; m.use_positive_direction = True; m.use_negative_direction = False; m.offset = offset


def shield(name, R=0.30):
    bm = bmesh.new(); rings = 24; seg = 64; rows = []
    for i in range(rings + 1):
        r = R * i / rings; d = 0.055 * (1 - (r / R) ** 2)
        rows.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), -d, r * math.sin(2 * math.pi * k / seg)))
                     for k in range(seg)] if i else [bm.verts.new((0, -0.055, 0))])
    mats = [mat("Shield_Red", (0.5, 0.02, 0.02), 0.9, 0.3), mat("Shield_White", (0.8, 0.8, 0.82), 0.9, 0.3),
            mat("Shield_Blue", (0.02, 0.06, 0.4), 0.9, 0.3)]
    for i in range(rings):
        frac = (i + 0.5) / rings
        mi = 2 if frac < 0.37 else (0 if frac < 0.58 else (1 if frac < 0.79 else 0))
        for k in range(seg):
            if i == 0:
                f = bm.faces.new((rows[0][0], rows[1][k], rows[1][(k + 1) % seg]))
            else:
                f = bm.faces.new((rows[i][k], rows[i + 1][k], rows[i + 1][(k + 1) % seg], rows[i][(k + 1) % seg]))
            f.material_index = mi; f.smooth = True
    ob = new_obj(name, bm)
    for m_ in mats: ob.data.materials.append(m_)
    so = ob.modifiers.new("Solid", 'SOLIDIFY'); so.thickness = 0.012
    st = new_obj(name + "_Star", star_mesh(name + "_Star", 0.105, 0.042))
    st.data.materials.append(mats[1]); st.location = (0, -0.5, 0); stick_on(st, ob, 0.002); st.parent = ob
    return ob, st


# ---------------------------------------------------------------- characters
def wipe(prefix):
    for o in [o for o in bpy.data.objects if o.name == prefix or o.name.startswith(prefix + "_")]:
        bpy.data.objects.remove(o, do_unlink=True)


def assemble(prefix, parts, loc, scale):
    root = bpy.data.objects.new(prefix, None); link(root)
    root.empty_display_size = 0.2
    for p in parts:
        if p.parent is None: p.parent = root
    root.location = loc; root.scale = (scale,) * 3
    return root


def build(which):
    cfg = CHARS[which]; prefix = cfg['name']; wipe(prefix)
    bulk = cfg.get('bulk', 1.0); sw = cfg.get('sw', 1.0); tw = cfg.get('tw', 1.0)
    J = joints(sw, bulk, cfg.get('pose'))
    body, trees = build_body(prefix + "_Body", J, bulk, tw, cfg.get('td', tw), sw, cfg.get('pw', 1.0),
                             cfg.get('abs', True), cfg.get('chest', (0.092, 0.044, 0.068)))
    i = analyze(body, trees, J); i.tw = tw
    P = Paint(i.N, *cfg['base']); cfg['paint'](i, P); P.write(body)
    hands = build_hands(prefix + "_Hands", J, cfg.get('hb', 0.95 + 0.25 * (bulk - 1)))
    Ph = Paint(len(hands.data.vertices), *cfg['hands']); Ph.write(hands)
    head, p, hm = build_head(prefix + "_Head", **cfg.get('head', {}))
    Pd = Paint(len(p), SKIN, 0, 0.5); cfg['headpaint'](p, hm, Pd); Pd.write(head)
    parts = [body, hands, head] + (cfg['extras'](prefix, J, body) if 'extras' in cfg else [])
    assemble(prefix, parts, cfg['loc'], cfg.get('scale', 1.0))
    return prefix, len(body.data.vertices)


# ---- Captain America
def paint_cap(i, P):
    red = (0.5, 0.02, 0.02); white = (0.75, 0.75, 0.75)
    st = i.T & (i.z > 1.03) & (i.z < 1.235)
    P.set(st & (np.cos(i.tang * 8) > 0), red); P.set(st & (np.cos(i.tang * 8) <= 0), white)
    P.set(i.T & (np.abs(i.z - 1.0) < 0.03), (0.12, 0.06, 0.02), 0, 0.6)
    P.set(i.A & (i.u > 0.13) & (i.u < i.UA + 0.03), white)
    P.set(i.A & (i.u >= i.UA + 0.10), red)
    P.set(i.L & (i.z < 0.40), red)


def head_cap(p, hm, P):
    blue = (0.02, 0.06, 0.33); ax = np.abs(p[:, 0]); z = p[:, 2]; front = p[:, 1] < -0.2
    cowl = (z > -0.22) | (p[:, 1] > 0.2)
    P.set(cowl, blue, 0, 0.55)
    e = ((ax - 0.36) / 0.17) ** 2 + ((z - 0.08) / 0.075) ** 2
    P.skin(front & (e < 2.4))
    face(P, p, mouth=True)
    P.set(front & (z > -0.22) & (z < 0.19) & ~(e < 2.4), blue, 0, 0.55)   # hide brows under the cowl
    P.set((ax > 0.80) & (z > 0.10) & (z < 0.34) & (p[:, 1] < 0.35), (0.8, 0.8, 0.8))
    P.set(front & (ax < 0.10) & (z > 0.50) & (z < 0.78), (0.8, 0.8, 0.8))


def extras_cap(prefix, J, body):
    st = new_obj(prefix + "_ChestStar", star_mesh(prefix + "_ChestStar", 0.07, 0.028))
    st.data.materials.append(mat("Hero_White", (0.78, 0.78, 0.78), 0, 0.5)); st.location = (0, -0.5, 1.345)
    stick_on(st, body)
    sh, star = shield(prefix + "_Shield")
    sh.location = J['wrL'] + Vector((0.01, -0.075, 0.03)); sh.rotation_euler = (math.radians(-8), 0, math.radians(12))
    return [st, sh]


# ---- Iron Man
def paint_iron(i, P):
    gold = (0.75, 0.45, 0.08)
    P.set(i.A & (i.u > 0.12) & (i.u < i.UA - 0.03), gold)
    P.set(i.L & (i.u > 0.08) & (i.u < i.TH - 0.07), gold)
    P.set(i.T & (i.x > 0.075) & (np.abs(i.z - 1.14) < 0.075) & (i.ny < 0.3), gold)
    P.set(i.T & (np.abs(i.z - 0.995) < 0.02), (0.15, 0.02, 0.02))
    d = np.sqrt(i.xs ** 2 + (i.z - 1.355) ** 2)
    P.set(i.T & (d < 0.047) & (i.ny < -0.3), (0.2, 0.2, 0.22), 1, 0.3)
    P.set(i.T & (d < 0.036) & (i.ny < -0.3), (0.55, 0.9, 1.0), 0, 0.2, 1.0)


def head_iron(p, hm, P):
    red = (0.45, 0.015, 0.015); gold = (0.75, 0.45, 0.08); ax = np.abs(p[:, 0]); z = p[:, 2]
    P.set(np.ones(len(p), bool), red, 1, 0.28)
    plate = (p[:, 1] < -0.30) & (ax < 0.66 - 0.25 * np.clip(-z, 0, 1)) & (z > -0.9) & (z < 0.52)
    P.set(plate, gold, 1, 0.25)
    P.set(plate & (ax > 0.17) & (ax < 0.54) & (z > 0.06 + 0.10 * (ax - 0.17)) & (z < 0.15 + 0.10 * (ax - 0.17)),
          (0.7, 0.95, 1.0), 0, 0.2, 1.2)
    P.set(plate & (ax < 0.22) & (np.abs(z + 0.52) < 0.018), (0.05, 0.03, 0.02), 1, 0.4)


# ---- Thor
def paint_thor(i, P):
    silver = (0.6, 0.6, 0.62)
    for cx, cz in ((0.075, 1.375), (0.07, 1.25), (0.06, 1.13)):
        d = np.sqrt((i.x - cx * i.tw) ** 2 + (i.z - cz) ** 2)
        P.set(i.T & (d < 0.032) & (i.ny < -0.2), silver, 1, 0.25)
    P.skin(i.A & (i.u > 0.10) & (i.u < i.UA + 0.04))
    P.set(i.A & (i.u >= i.UA + 0.04), (0.30, 0.17, 0.04), 0.85, 0.35)
    P.set(i.L, (0.02, 0.025, 0.05), 0, 0.65)
    P.set(i.L & (i.z < 0.43), (0.07, 0.04, 0.02), 0.2, 0.5)
    P.set(i.L & (i.z < 0.43) & (i.z > 0.39), (0.30, 0.17, 0.04), 0.85, 0.35)
    P.set(i.T & (np.abs(i.z - 1.0) < 0.028), (0.30, 0.17, 0.04), 0.85, 0.35)
    P.skin(i.T & (i.z > 1.505))


def head_thor(p, hm, P):
    blond = (0.62, 0.42, 0.14)
    face(P, p, brow_col=(0.30, 0.2, 0.08), iris=(0.05, 0.2, 0.5))
    ok = (p[:, 2] > -0.1) | (p[:, 1] > -0.3) | ((p[:, 2] < -0.42) & (p[:, 1] < 0))
    P.set(hm & ok, blond, 0, 0.6)


def extras_thor(prefix, J, body):
    out = []
    # cape
    nx, nz = 24, 36; bm = bmesh.new(); grid = []
    for a in range(nz + 1):
        t = a / nz; row = []
        for b in range(nx + 1):
            s = b / nx * 2 - 1
            x = s * (0.215 + 0.14 * t) * 1.12
            y = 0.075 + 0.05 * (1 - abs(s)) + 0.17 * t ** 0.8 + 0.03 * math.sin(s * 7 + t * 3) * t
            if t < 0.06: y -= 0.06 * (1 - t / 0.06) * abs(s)
            row.append(bm.verts.new((x, y, 1.50 - t * 1.25 - 0.03 * abs(s) * (1 - t))))
        grid.append(row)
    for a in range(nz):
        for b in range(nx):
            f = bm.faces.new((grid[a][b], grid[a + 1][b], grid[a + 1][b + 1], grid[a][b + 1])); f.smooth = True
    cape = new_obj(prefix + "_Cape", bm); cape.data.materials.append(mat("Thor_Cape", (0.45, 0.01, 0.015), 0, 0.7))
    so = cape.modifiers.new("Solid", 'SOLIDIFY'); so.thickness = 0.008
    cape.modifiers.new("Sub", 'SUBSURF').levels = 1
    out.append(cape)
    # hammer
    W = J['wrR']; d = (J['haR'] - W).normalized(); bm = bmesh.new()
    a = W + d * 0.045; b_ = W + d * 0.36
    ref, side, ax = frame(a, b_); R = Matrix((ref, side, ax)).transposed()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.016, radius2=0.016, depth=(b_ - a).length,
                          matrix=Matrix.Translation((a + b_) / 2) @ R.to_4x4())
    hd = bmesh.new()
    bmesh.ops.create_cube(hd, size=1, matrix=Matrix.Translation(b_ + d * 0.05) @ R.to_4x4() @ Matrix.Diagonal((0.23, 0.125, 0.125, 1)))
    bmesh.ops.bevel(hd, geom=hd.edges[:], offset=0.014, segments=2, affect='EDGES')
    handle = new_obj(prefix + "_HammerHandle", bm); handle.data.materials.append(mat("Thor_Leather", (0.09, 0.05, 0.025), 0, 0.7))
    head = new_obj(prefix + "_Hammer", hd); head.data.materials.append(mat("Thor_Steel", (0.45, 0.45, 0.47), 1, 0.3))
    out += [handle, head]
    return out


# ---- Hulk
def paint_hulk(i, P):
    purple = (0.13, 0.03, 0.22)
    P.set(i.T & (i.z < 1.045 + 0.012 * np.sin(i.tang * 9)), purple, 0, 0.75)
    P.set(i.L & (i.u < i.TH * 0.82 + 0.035 * np.sin(i.ang * 5) + 0.02 * np.sin(i.ang * 11)), purple, 0, 0.75)


def head_hulk(p, hm, P):
    g = (0.10, 0.30, 0.04)
    P.set(np.ones(len(p), bool), g, 0, 0.6)
    face(P, p, brow_col=(0.01, 0.01, 0.01), iris=(0.1, 0.25, 0.05), mouth=True)
    P.set(hm & ((p[:, 2] > 0.0) | (p[:, 1] > 0.2)) & ((p[:, 2] > -0.25) | (p[:, 1] > 0.5)), (0.01, 0.012, 0.01), 0, 0.5)


# ---- Black Widow
def paint_widow(i, P):
    P.set(i.T & (np.abs(i.z - 1.0) < 0.02), (0.25, 0.2, 0.1), 0.9, 0.35)
    hg = i.T & (i.ny < -0.3) & (np.abs(i.z - 1.0) < 0.035) & (i.x < 0.012 + 0.6 * np.abs(i.z - 1.0))
    P.set(hg, (0.6, 0.02, 0.02), 0, 0.3, 0.25)
    P.set(i.A & (i.u > i.UA + 0.07) & (i.u < i.UA + 0.20), (0.25, 0.2, 0.1), 0.9, 0.35)
    P.set(i.T & (i.x < 0.006) & (i.ny < -0.3) & (i.z > 1.05) & (i.z < 1.44), (0.3, 0.3, 0.32), 0.9, 0.3)
    P.skin(i.T & ((i.z > 1.50) | ((i.z > 1.44 + 1.2 * i.x) & (i.ny < 0))))
    P.set(i.L & (i.z < 0.42), (0.01, 0.01, 0.012), 0.1, 0.25)


def head_widow(p, hm, P):
    face(P, p, brow_col=(0.2, 0.04, 0.02), iris=(0.05, 0.25, 0.12))
    P.set(p[:, 1] < -0.2, None)
    front = p[:, 1] < -0.2
    P.set(front & (np.abs(p[:, 0]) < 0.25) & (np.abs(p[:, 2] + 0.50 - 0.1 * np.abs(p[:, 0])) < 0.03), (0.5, 0.03, 0.04), 0, 0.3)
    P.set(hm & ((p[:, 2] > -0.1) | (p[:, 1] > -0.45)), (0.42, 0.05, 0.02), 0, 0.45)


# ---- Hawkeye
def paint_hawk(i, P):
    P.set(i.T & (i.z > 1.03) & (i.x < 0.075 + 0.25 * (i.z - 1.03)), (0.16, 0.03, 0.26), 0, 0.5)
    P.skin(i.A & (i.u > 0.07))
    P.set(i.A & (i.sx > 0) & (i.u > i.UA + 0.03), (0.02, 0.02, 0.025), 0.1, 0.4)
    P.skin(i.T & (i.z > 1.505))
    P.set(i.T & (np.abs(i.z - 1.0) < 0.025), (0.09, 0.05, 0.03), 0, 0.6)


def head_hawk(p, hm, P):
    face(P, p, brow_col=(0.12, 0.07, 0.03), iris=(0.05, 0.1, 0.2))
    P.set(hm & (p[:, 2] > -0.05 - 0.4 * np.clip(p[:, 1], 0, 1)), (0.16, 0.09, 0.04), 0, 0.6)


def extras_hawk(prefix, J, body):
    out = []; hx, hy, hz = J['haL']
    cu = bpy.data.curves.new(prefix + "_Bow", 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.011; cu.bevel_resolution = 4
    sp = cu.splines.new('NURBS'); n = 17; sp.points.add(n - 1)
    for k in range(n):
        t = k / (n - 1) * 2 - 1
        sp.points[k].co = (0, -0.20 * (1 - t * t) + 0.06 * t ** 4, 0.62 * t, 1)
    sp.use_endpoint_u = True; sp.order_u = 4
    bow = bpy.data.objects.new(prefix + "_Bow", cu); link(bow)
    bow.location = (hx + 0.005, hy + 0.20 - 0.02, hz + 0.05); bow.data.materials.append(mat("Hawk_Bow", (0.02, 0.02, 0.02), 0.3, 0.35))
    cs = bpy.data.curves.new(prefix + "_String", 'CURVE'); cs.dimensions = '3D'; cs.bevel_depth = 0.0025
    s2 = cs.splines.new('POLY'); s2.points.add(1); s2.points[0].co = (0, 0.06, -0.62, 1); s2.points[1].co = (0, 0.06, 0.62, 1)
    stg = bpy.data.objects.new(prefix + "_String", cs); link(stg)
    stg.location = bow.location; stg.data.materials.append(mat("Hawk_String", (0.6, 0.6, 0.6), 0, 0.5))
    out += [bow, stg]
    bm = bmesh.new(); a = Vector((-0.13, 0.135, 1.02)); b = Vector((0.10, 0.125, 1.50))
    ref, side, ax = frame(a, b); R = Matrix((ref, side, ax)).transposed()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.04, radius2=0.048, depth=(b - a).length,
                          matrix=Matrix.Translation((a + b) / 2) @ R.to_4x4())
    q = new_obj(prefix + "_Quiver", bm); q.data.materials.append(mat("Hawk_Quiver", (0.05, 0.03, 0.02), 0, 0.6))
    am = bmesh.new()
    for k, (ox, oy) in enumerate(((0.012, 0), (-0.015, 0.01), (0, -0.016), (0.02, 0.018))):
        a2 = b + ref * ox + side * oy; b2 = a2 + ax * (0.16 + 0.02 * k)
        bmesh.ops.create_cone(am, cap_ends=True, segments=8, radius1=0.004, radius2=0.004, depth=(b2 - a2).length,
                              matrix=Matrix.Translation((a2 + b2) / 2) @ R.to_4x4())
        bmesh.ops.create_cone(am, cap_ends=True, segments=8, radius1=0.014, radius2=0.004, depth=0.05,
                              matrix=Matrix.Translation(b2 - ax * 0.02) @ R.to_4x4())
    ar = new_obj(prefix + "_Arrows", am); ar.data.materials.append(mat("Hawk_Arrows", (0.25, 0.04, 0.35), 0, 0.5))
    out += [q, ar]
    return out


LONG_BACK = [CAP_HAIR, ((0, 0.062, -0.09), (0.08, 0.045, 0.13)), ((0.068, 0.02, -0.07), (0.03, 0.05, 0.10)),
             ((-0.068, 0.02, -0.07), (0.03, 0.05, 0.10))]

CHARS = {
    'cap': dict(name="CaptainAmerica", loc=(0, -0.25, 0), scale=1.02, bulk=1.08, tw=1.06, sw=1.05,
                base=((0.02, 0.06, 0.33), 0, 0.55), hands=((0.5, 0.02, 0.02), 0, 0.5),
                pose={'elL': (0.315, 0.02, 1.165), 'wrL': (0.25, -0.20, 1.10), 'haL': (0.21, -0.27, 1.10)},
                paint=paint_cap, headpaint=head_cap, extras=extras_cap, head=dict()),
    'iron': dict(name="IronMan", loc=(0.95, 0, 0), scale=1.0, bulk=1.12, tw=1.08, sw=1.07,
                 base=((0.45, 0.015, 0.015), 1, 0.28), hands=((0.45, 0.015, 0.015), 1, 0.28),
                 paint=paint_iron, headpaint=head_iron, head=dict(nose=False, jaw=0.24, hs=1.04)),
    'thor': dict(name="Thor", loc=(-0.95, 0, 0), scale=1.07, bulk=1.16, tw=1.12, sw=1.10,
                 base=((0.03, 0.03, 0.04), 0.6, 0.4), hands=(SKIN, 0, 0.5),
                 paint=paint_thor, headpaint=head_thor, extras=extras_thor,
                 head=dict(hair=LONG_BACK + [((0, -0.058, -0.105), (0.042, 0.026, 0.032))])),
    'hulk': dict(name="Hulk", loc=(2.25, 0.35, 0), scale=1.32, bulk=1.5, tw=1.36, td=1.3, sw=1.36, pw=1.2, hb=1.35,
                 base=((0.10, 0.30, 0.04), 0, 0.6), hands=((0.10, 0.30, 0.04), 0, 0.6),
                 pose={'elL': (0.47, 0.02, 1.19), 'wrL': (0.56, -0.09, 0.97), 'haL': (0.57, -0.12, 0.87),
                       'elR': (-0.47, 0.02, 1.19), 'wrR': (-0.56, -0.09, 0.97), 'haR': (-0.57, -0.12, 0.87)},
                 paint=paint_hulk, headpaint=head_hulk,
                 head=dict(hs=0.95, jaw=0.12, brow=True, hair=[((0, 0.012, 0.02), (0.085, 0.103, 0.126))])),
    'widow': dict(name="BlackWidow", loc=(-1.85, 0.1, 0), scale=0.93, bulk=0.80, tw=0.80, td=0.84, sw=0.84, pw=0.98,
                  abs=False, chest=(0.068, 0.058, 0.062),
                  base=((0.012, 0.012, 0.016), 0.15, 0.35), hands=((0.012, 0.012, 0.016), 0.15, 0.35),
                  paint=paint_widow, headpaint=head_widow,
                  head=dict(hs=0.97, jaw=0.36, hair=[CAP_HAIR, ((0, 0.06, -0.06), (0.078, 0.042, 0.11)),
                                                    ((0.072, 0.012, -0.05), (0.03, 0.06, 0.105)),
                                                    ((-0.072, 0.012, -0.05), (0.03, 0.06, 0.105))])),
    'hawk': dict(name="Hawkeye", loc=(3.45, 0.1, 0), scale=0.99, bulk=1.0,
                 base=((0.02, 0.02, 0.025), 0.05, 0.5), hands=(SKIN, 0, 0.5),
                 paint=paint_hawk, headpaint=head_hawk, extras=extras_hawk, head=dict(hair=[CAP_HAIR])),
}
