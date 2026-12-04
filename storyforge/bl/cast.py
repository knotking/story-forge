"""Character engines. `make(kind, ...)` returns an Actor (see acting.py).

  kind "robot"                       a small wheeled robot
  kind "baker"                       a baker in a dress and chef's hat
  kind "man" "woman" "boy" "girl" "grandpa" "grandma"   jointed people who walk, sit, carry things, talk and show
                                     expressions; hair, outfit, build and extras are shaped through `look`
  kind "cat" "dog" "rabbit"          four-legged animals
  kind "hero:<id>"                   procedural hero figure (cap, iron, thor, hulk, widow, hawk); a static statue
  kind "file"         import a model you supply (.glb/.gltf/.fbx/.obj), e.g. a rigged
                      character downloaded from Sketchfab or Mixamo
  kind "picture"      a 2D picture (.png/.jpg/.webp) standing up as a flat card, for a character
                      that only exists as a drawing; clear parts of a PNG stay clear

Characters face -Y at rotation 0; turn them with a Z rotation.
"""
import os
import bpy
from . import kit
from ..castinfo import PEOPLE, ANIMALS


def import_model(path, name, height=None):
    """Bring an external model in under one parent. `height` rescales it to that many metres tall."""
    scene = kit._st.scene; before = set(scene.collection.all_objects); ext = os.path.splitext(path)[1].lower()
    if ext in (".glb", ".gltf"): bpy.ops.import_scene.gltf(filepath=path)
    elif ext == ".fbx": bpy.ops.import_scene.fbx(filepath=path)
    elif ext == ".obj": bpy.ops.wm.obj_import(filepath=path)
    else: raise ValueError(f"unsupported model type {ext} (use .glb, .gltf, .fbx or .obj)")
    new = [o for o in scene.collection.all_objects if o not in before]
    root = kit.empty(name)
    for o in new:
        if o.parent is None: o.parent = root
    if height and new:
        bpy.context.view_layer.update()
        zs = [(o.matrix_world @ v.co).z for o in new if o.type == 'MESH' for v in o.data.vertices]
        if zs and max(zs) > min(zs):
            s = height / (max(zs) - min(zs)); root.scale = (s, s, s); root.location.z = -min(zs) * s
    return root


def picture_card(path, name, height=1.6):
    """A 2D picture standing on the floor as a flat card `height` metres tall, facing -Y."""
    import bmesh
    img = bpy.data.images.load(path, check_existing=True); w, h = img.size; half = height * (w / h if h else 1) / 2
    bm = bmesh.new(); vs = [bm.verts.new(p) for p in ((-half, 0, 0), (half, 0, 0), (half, 0, height), (-half, 0, height))]
    face = bm.faces.new(vs); uv = bm.loops.layers.uv.new("UVMap")
    for loop, c in zip(face.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): loop[uv].uv = c
    m = bpy.data.materials.new(name + "_Picture"); m.use_nodes = True; nt = m.node_tree
    sh = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], sh.inputs["Base Color"]); nt.links.new(tex.outputs["Alpha"], sh.inputs["Alpha"]); sh.inputs["Roughness"].default_value = 0.9
    for attr, val in (("blend_method", "HASHED"), ("surface_render_method", "DITHERED")):      # which of these exists depends on the Blender version
        try: setattr(m, attr, val)
        except (AttributeError, TypeError): pass
    root = kit.empty(name); card = kit.obj(name + "_Card", bm, m, parent=root)
    return root


def make(kind, name=None, look=None, scale=1.0, **opts):
    """Build a character and return it as an Actor. `look` overrides colours (see castinfo.py); `scale` resizes it."""
    from .acting import Actor
    if kind == "robot":
        from .characters import build_pip
        parts = build_pip(name or "Robot", look)
    elif kind == "baker":
        from .characters import build_rosie
        parts = build_rosie(name or "Baker", look)
    elif kind in PEOPLE:
        from .people import build_person
        parts = build_person(name or kind.title(), kind, look)
    elif kind in ANIMALS:
        from .people import build_animal
        parts = build_animal(name or kind.title(), kind, look)
    elif kind.startswith("hero:"):
        from . import heroes
        prefix, _ = heroes.build(kind.split(":", 1)[1])
        root = kit.get(prefix); root.location = opts.get("location", (0, 0, 0))
        if name and name != prefix: root.name = name
        scale = scale * root.scale[0]; parts = dict(kind="hero", root=root)
    elif kind == "file":
        root = import_model(opts["path"], name or "Model", opts.get("height"))
        scale = scale * root.scale[0]; parts = dict(kind="file", root=root)
    elif kind == "picture":
        parts = dict(kind="file", root=picture_card(opts["path"], name or "Picture", opts.get("height") or 1.6))
    else:
        raise ValueError(f"unknown character kind {kind!r}")
    parts["root"].scale = (scale, scale, scale)
    return Actor(**parts)
