"""Matched-camera material and light test on a clean OATC-V file."""

import sys
from math import pi
from pathlib import Path

import bpy
from mathutils import Euler, Vector

s = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "W"
quick = "preview" in sys.argv
ft = 0.3048
assert "142 • Owen" in s.objects and "146 • Worktop" not in s.objects


def p(x, y, z):
    return Vector((x - 105, 80 - y, z)) * ft


def group(name):
    c = bpy.data.collections.new("W • " + name)
    s.collection.children.link(c)
    return c


def obj(name, data=None, parent=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.empty_display_size = 0.02
    return o


col = group("Study")
cam = obj("146 • Worktop", bpy.data.cameras.new("Worktop"))
cam.location = p(19.44, 82.93, 4.38)
target = p(17.695, 80.505, 2.577)
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 53
cam.data.clip_end = 160000
d = cam.data.dof
d.use_dof = True
d.aperture_fstop = 4.8
d.aperture_blades = 9
d.focus_distance = (target - cam.location).length
s.camera = cam
s.render.resolution_percentage = 50 if quick else 100
s.cycles.samples = 8 if quick else 64
s.render.use_persistent_data = True
s.cycles.device = "CPU"
if "metal" in sys.argv:
    cp = bpy.context.preferences.addons["cycles"].preferences
    cp.compute_device_type = "METAL"
    cp.refresh_devices()
    for device in cp.devices:
        device.use = device.type == "METAL"
    s.cycles.device = "GPU"


def render(name):
    if quick and "all" not in sys.argv and not name.startswith("146"):
        return
    s.render.filepath = str(out / (("preview" if quick else "") + name + ".png"))
    bpy.ops.render.render(write_still=True)


render("144_Previous")


def hide(o):
    o.hide_render = True
    o.hide_viewport = True


for o in s.objects["MOVE • Log entries"].children:
    hide(o)
for o in bpy.data.collections["E • Desk equipment • Owen"].objects:
    if o.name.startswith(("Pen cup", "Rod")):
        hide(o)


# Drop objects onto a horizontal support by transformed vertices, in metres.
def place(o, point, angles=(0, 0, 0), parent=None):
    o.rotation_euler = Euler(angles)
    o.scale = (1, 1, 1)
    rotation = o.rotation_euler.to_matrix()
    points = [rotation @ v.co for v in o.data.vertices]
    lower = Vector(tuple(min(v[i] for v in points) for i in range(3)))
    upper = Vector(tuple(max(v[i] for v in points) for i in range(3)))
    offset = (lower + upper) * 0.5
    offset.z = lower.z
    o.parent = parent
    o.location = point - offset
    return upper.z - lower.z


col = group("Stationery")
library = {}
for asset in ("stationery_supplies", "binder_notebook"):
    with bpy.data.libraries.load(str(out / (asset + ".blend")), link=False) as (
        src,
        dst,
    ):
        dst.objects = [name for name in src.objects if name != "binder_notebook"]
    for o in dst.objects:
        col.objects.link(o)
        library[o.name.removeprefix("stationery_supplies_")] = o
        for m in o.data.materials:
            for node in m.node_tree.nodes:
                if (
                    node.type == "TEX_IMAGE"
                    and node.image
                    and not node.image.packed_file
                ):
                    node.image.filepath = str(
                        out / "textures" / Path(node.image.filepath).name
                    )
                    node.image.pack()
book = obj("MOVE • Pocket binder")
book.location = p(17.042, 80.622, 2.5)
book.rotation_euler.z = -0.126
h = place(library["binder_notebook_closed"], Vector((0, 0, 0)), parent=book)
place(library["pencil_used"], Vector((-0.021, 0.009, h)), (0.4, 0, 1.17), book)
hide(library["eraser"])
cup = obj("MOVE • Stationery")
cup.location = p(17.165, 79.935, 2.5)
place(library["pencilcup"], Vector((0, 0, 0)), parent=cup)
for name, x, y, angle, lean in [
    ("pen_red", 0.01, 0.01, 0.55, 0.145),
    ("pencil_new_a", -0.012, 0.011, 2.35, 0.23),
    ("pen_blue", -0.013, -0.006, 3.45, 0.205),
    ("pencil_new_b", 0.008, -0.016, 5.1, 0.16),
    ("pencil_old", -0.002, -0.009, 4.23, 0.12),
]:
    place(library[name], Vector((x, y, 0.004)), (0, lean - pi / 2, angle), cup)
# A physical 1.5 m wood sample with local x along the grain.
wood = bpy.data.materials.new("W • Clear satin")
nt = wood.node_tree
bs = nt.nodes["Principled BSDF"].inputs


def connect(a, b):
    nt.links.new(a, b)


def node(t):
    return nt.nodes.new("ShaderNode" + t)


mapping = node("Mapping")
mapping.inputs["Rotation"].default_value.z = pi / 2
mapping.inputs["Scale"].default_value = (1 / 1.5,) * 3
mapping.inputs["Location"].default_value = (0.47, 0.37, 0)
connect(node("TexCoord").outputs["Object"], mapping.inputs[0])


def texture(name):
    t = node("TexImage")
    t.image = bpy.data.images.load(str(out / (name + ".jpg")))
    if name != "Diffuse":
        t.image.colorspace_settings.name = "Non-Color"
    t.image.pack()
    connect(mapping.outputs[0], t.inputs[0])
    return t.outputs[0]


tint = node("MixRGB")
tint.blend_type = "MULTIPLY"
tint.inputs[0].default_value = 1
tint.inputs[2].default_value = (1.13, 1.96, 2.28, 1)
connect(texture("Diffuse"), tint.inputs[1])
connect(tint.outputs[0], bs[0])
connect(texture("Rough"), bs["Roughness"])
normal = node("NormalMap")
normal.space = "OBJECT"
normal.inputs["Strength"].default_value = 0.39
connect(texture("nor_gl"), normal.inputs["Color"])
connect(normal.outputs[0], bs["Normal"])
bs["Coat Weight"].default_value = 0.3
bs["Coat Roughness"].default_value = 0.28
s.objects["Owen • worktop"].material_slots[0].material = wood
# Front band uses the same veneer along the desk length. Unfold local Z into Y.
edge = wood.copy()
edge.name = "W • Matching lipping"
nt = edge.node_tree
turn = node("VectorRotate")
turn.rotation_type = "X_AXIS"
turn.inputs["Angle"].default_value = pi / 2
mapping = next(n for n in nt.nodes if n.type == "MAPPING")
connect(mapping.inputs[0].links[0].from_socket, turn.inputs["Vector"])
connect(turn.outputs[0], mapping.inputs[0])
mapping.inputs["Location"].default_value.x = 0.77
for o in bpy.data.collections["V • Surface details"].objects:
    if o.name.startswith("Edge band") and o.dimensions.x > 2:
        o.material_slots[0].link = "OBJECT"
        o.material_slots[0].material = edge
for o in bpy.data.collections["E • Owen • hardware"].objects:
    if o.name.startswith("Laptop key"):
        o.location.z -= o.dimensions.z * 0.24
        o.scale.z *= 0.52
        bevel = o.modifiers.new("Key radius", "BEVEL")
        bevel.width = 0.00076
        bevel.segments = 3
# KEYS
# Seat the pencil on the actual local cover, away from the clasp.
bpy.context.view_layer.update()
pencil = library["pencil_used"]
binder = library["binder_notebook_closed"]
gaps = []
for v in pencil.data.vertices:
    pt = pencil.matrix_local @ v.co - binder.location
    hit, loc, _, _ = binder.ray_cast(pt + Vector((0, 0, 0.02)), Vector((0, 0, -1)))
    if hit:
        gaps.append(pt.z - loc.z)
pencil.location.z -= min(gaps)
# Grained black desk leather, using the previous pad's dimensions.
leather = bpy.data.materials.new("W • Grained mat")
nt = leather.node_tree
bs = nt.nodes["Principled BSDF"].inputs
mapping = node("Mapping")
mapping.inputs["Scale"].default_value = (2.5,) * 3
connect(node("TexCoord").outputs["Object"], mapping.inputs[0])
mono = node("RGBToBW")
connect(texture("pad_Diffuse"), mono.inputs[0])
tone = node("MixRGB")
tone.blend_type = "MULTIPLY"
tone.inputs[0].default_value = 1
tone.inputs[2].default_value = (0.225, 0.267, 0.318, 1)
connect(mono.outputs[0], tone.inputs[1])
connect(tone.outputs[0], bs[0])
normal = node("NormalMap")
normal.space = "OBJECT"
normal.inputs["Strength"].default_value = 0.32
connect(texture("pad_nor_gl"), normal.inputs["Color"])
connect(normal.outputs[0], bs["Normal"])
connect(texture("pad_Rough"), bs["Roughness"])
for o in bpy.data.collections["E • Desk equipment • Owen"].objects:
    if o.name.startswith("Desk pad"):
        o.material_slots[0].material = leather
for o in bpy.data.collections["V • Surface details"].objects:
    if o.name.startswith("Overlock"):
        hide(o)
col = group("Bindings")
d = bpy.data.curves.new("Stitches", "CURVE")
d.dimensions = "3D"
d.bevel_depth = 0.00031
d.bevel_resolution = 1
d.materials.append(bpy.data.materials["V • Moulded ABS"])
for a, b in [
    ((17.39, 81.128), (20.61, 81.128)),
    ((17.39, 79.87), (20.61, 79.87)),
    ((17.39, 79.87), (17.39, 81.128)),
    ((20.61, 79.87), (20.61, 81.128)),
]:
    length = (Vector(a) - Vector(b)).length
    n = round(length / 0.012)
    for i in range(n):
        spline = d.splines.new("POLY")
        spline.points.add(2)
        for k, pt in enumerate(spline.points):
            x, y = Vector(a).lerp(Vector(b), (i + 0.37 * k) / n)
            pt.co = (*p(x, y, 2.5186 if k == 1 else 2.5176), 1)
obj("Edge stitch", d)
# Match standard 19.05 mm switch centres. A compact ANSI board.
# Keep the repair notes in frame as a detachable leaf from the binder.
col = group("Case notes")
sheet = obj("MOVE • Measurements")
sheet.location = p(17.908, 80.55, 2.518)
sheet.rotation_euler.z = 0.105
paper = bpy.data.materials.new("W • Stock")
nt = paper.node_tree
bs = nt.nodes["Principled BSDF"].inputs
noise = node("TexNoise")
noise.inputs["Scale"].default_value = 2900
connect(node("TexCoord").outputs["Object"], noise.inputs["Vector"])
color = node("MixRGB")
color.inputs[1].default_value = (0.39, 0.365, 0.287, 1)
color.inputs[2].default_value = (0.78, 0.75, 0.68, 1)
connect(noise.outputs[0], color.inputs[0])
connect(color.outputs[0], bs[0])
bs["Roughness"].default_value = 0.81
bump = node("Bump")
bump.inputs["Distance"].default_value = 0.00013
bump.inputs["Strength"].default_value = 0.35
connect(noise.outputs[0], bump.inputs["Height"])
connect(bump.outputs[0], bs["Normal"])
for j in range(3):
    vs = []
    fs = []
    for iy in range(33):
        for ix in range(25):
            u = ix / 12 - 1
            v = iy / 16 - 1
            curl = max(0, u - v - 1.42) ** 2 * 0.009 + max(0, v - 0.86) ** 2 * 0.013
            vs.append((u * 0.088, v * 0.117, 0.00014 * (j + 1) + curl * (j + 1) / 3))
            k = len(vs) - 1
            if iy and ix:
                fs.append((k - 26, k - 25, k, k - 1))
    mesh = bpy.data.meshes.new("Loose leaf")
    mesh.from_pydata(vs, [], fs)
    mesh.materials.append(paper)
    for face in mesh.polygons:
        face.use_smooth = True
    leaf = obj("Loose leaf", mesh, sheet)
    leaf.rotation_euler.z = [0.076, -0.046, 0][j]
    leaf.modifiers.new("Paper", "SOLIDIFY").thickness = 0.00012
log = s.objects["MOVE • Log entries"]
for o in list(log.children):
    if o.type != "FONT" and not o.name.startswith(("Trace", "Strike", "Rule")):
        continue
    o.hide_render = o.hide_viewport = False
    o.parent = sheet
    o.location.x *= 0.9
    o.location.y *= 0.85
    o.location.z -= 0.128 * ft
    o.scale.x *= 0.9
    o.scale.y *= 0.85
    if o.name.startswith(("Trace", "Strike")):
        o.data.bevel_depth = 0.000235
    elif o.name.startswith("Rule"):
        o.location.z = 0.000455
        o.scale.z = 0.05
        o.scale.y = 0.23
        o.data.materials[0] = bpy.data.materials["V • Machined alloy"]
    else:
        o.location.z = 0.00052
    if o.name.startswith("Print • 04"):
        o.location.y = 0.102
        o.data.size *= 0.7
# The pen resting across the notes.
place(library["pen_fancy"], Vector((0.053, -0.011, 0.00042)), (0, 0, 1.36), sheet)
col = group("Key set")
kb = s.objects["MOVE • Mechanical keyboard"]
for o in kb.children:
    hide(o)


def part(name, x, y, z, w, h, t, m, bevel=0.001, taper=0):
    vs = [
        (x + u * (w / 2 - j * taper), y + v * (h / 2 - j * taper), z + j * t)
        for j in (0, 1)
        for u, v in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(
        vs,
        [],
        [(3, 2, 1, 0), (4, 5, 6, 7)]
        + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)],
    )
    mesh.materials.append(bpy.data.materials["V • " + m])
    o = obj(name, mesh, kb)
    mod = o.modifiers.new("Edge", "BEVEL")
    mod.width = bevel
    mod.segments = 4
    mod.harden_normals = True


def mark(txt, x, y, z, m):
    data = bpy.data.curves.new("Legend", "FONT")
    data.body = txt
    data.size = 0.0042 if len(txt) > 1 else 0.0056
    data.align_x = "CENTER"
    data.align_y = "CENTER"
    data.materials.append(bpy.data.materials["V • " + m])
    obj("Legend", data, kb).location = (x, y, z)


part("Skirt", 0, 0, -0.0006, 0.29, 0.099, 0.004, "Elastomer")
part("Case", 0, 0, 0.003, 0.298, 0.108, 0.012, "Machined alloy", 0.002)
part("Bed", 0, 0, 0.014, 0.289, 0.098, 0.003, "Black oxide")
for j, row in enumerate(
    [
        "Esc 1 2 3 4 5 6 7 8 9 0 - = Back",
        "Tab Q W E R T Y U I O P [ ] |",
        "Caps A S D F G H J K L ; : Enter",
        "Shift Z X C V B N M , . / Shift",
        "Ctrl Win Alt _ Alt Fn Menu Ctrl",
    ]
):
    x = -7.5
    for i, key in enumerate(row.split()):
        units = {
            "Back": 2,
            "Tab": 1.5,
            "|": 1.5,
            "Caps": 1.75,
            "Enter": 2.25,
            "Shift": 2.25 if i == 0 else 2.75,
            "_": 6.25,
        }.get(key, 1.25 if j == 4 else 1)
        u = (x + units / 2) * 0.01905
        v = (2 - j) * 0.01905
        m = (
            "Amber key"
            if key == "Esc"
            else "Enamel"
            if key == "Enter"
            else "Moulded ABS"
            if len(key) > 1
            else "Warm grey resin"
        )
        part(
            "Keycap",
            u,
            v,
            0.017,
            0.01905 * units - 0.0013,
            0.01775,
            0.010,
            m,
            0.00083,
            0.002,
        )
        if key != "_":
            mark(
                key,
                u,
                v,
                0.02704,
                "Black oxide" if m == "Warm grey resin" else "Silkscreen",
            )
        x += units
# Keep rear cable connected to the narrower case.
for o in bpy.data.collections["V • Equipment"].objects:
    if o.name.startswith("Braided USB"):
        o.data.splines[0].bezier_points[0].co = p(19.03, 80.32, 2.559)
render("145_Assets")
col = group("Daylight")
s.objects["Window return"].data.energy = 24
s.objects["Desk practical"].data.energy = 5
s.objects["Ceiling bounce"].data.energy = 6
s.view_settings.exposure = -1.12


def light(name, at, energy, w, h, rgb):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size = w
    data.size_y = h
    data.energy = energy
    data.color = rgb
    o = obj(name, data)
    o.location = p(*at)
    o.rotation_euler = (target - o.location).to_track_quat("-Z", "Y").to_euler()


light("West softbox", (14.45, 79.46, 5.93), 87, 1.16, 0.68, (1, 0.88, 0.71))
light("Cool return", (18.72, 79.95, 4.85), 6, 0.6, 0.31, (0.61, 0.79, 1))
if not quick:
    bpy.context.preferences.filepaths.save_version = 0
    s.render.filepath = "//frame_"
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-W.blend"))
render("146_Worktop")
