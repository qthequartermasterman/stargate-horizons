"""U. Daylight look development. Run on a fresh S master."""

import json
import random
import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "U"
ft = 0.3048
rng = random.Random(47)
preview = "preview" in sys.argv


def group(name):
    c = bpy.data.collections.new("U • " + name)
    s.collection.children.link(c)
    return c


col = group("West daylight")


def add(name, data, parent=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    return o


def p(x, y, z):
    return Vector((x - 105, 80 - y, z)) * ft


def camera(name, a, b, lens):
    c = add(name, bpy.data.cameras.new(name))
    c.location = p(*a)
    c.rotation_euler = (p(*b) - c.location).to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lens
    c.data.clip_end = 170000
    return c


hero = camera("140 • Four desks", (32.4, 87, 5.42), (14.5, 77.5, 3.78), 28)
s.camera = hero
s.render.resolution_percentage = 50 if preview else 100
s.cycles.samples = 6 if preview else 48
s.cycles.use_denoising = True
s.render.image_settings.file_format = "PNG"
s.render.use_persistent_data = True
if "metal" in sys.argv:
    cp = bpy.context.preferences.addons["cycles"].preferences
    cp.compute_device_type = "METAL"
    cp.refresh_devices()
    for d in cp.devices:
        d.use = d.type == "METAL"
    s.cycles.device = "GPU"


def render(name):
    s.render.filepath = str(out / (name + ".png"))
    bpy.ops.render.render(write_still=True)


bpy.data.collections["M • Day shift"].hide_render = True
if "compare" in sys.argv:
    render("139_Blockout")


def mat(name, rgb, rough=0.45, metal=0):
    m = bpy.data.materials.new("U • " + name)
    m.use_nodes = True
    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*rgb, 1)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    return m


def node(m, t, *args):
    n = m.node_tree.nodes.new("ShaderNode" + t)
    for i, v in enumerate(args):
        if isinstance(v, bpy.types.NodeSocket):
            link(m, v, n.inputs[i])
        elif v is not None:
            n.inputs[i].default_value = v
    return n


def link(m, a, b):
    m.node_tree.links.new(a, b)


def image(name):
    im = bpy.data.images.load(str(out / name))
    im.pack()
    return im


def finish(asset, size, tone):
    m = mat(asset, (1, 1, 1))
    bs = m.node_tree.nodes["Principled BSDF"]
    coord = node(m, "TexCoord").outputs[
        "Object" if asset.startswith("oak") else "Generated"
    ]
    v = node(m, "VectorMath", coord, size)
    v.operation = "MULTIPLY"

    def tex(key):
        t = node(m, "TexImage", v.outputs[0])
        t.image = image(asset + "_" + key + ".jpg")
        t.projection = "BOX"
        t.projection_blend = 0.14
        if key != "Diffuse":
            t.image.colorspace_settings.name = "Non-Color"
        return t.outputs[0]

    color = node(m, "MixRGB", 1, tex("Diffuse"), (*tone, 1))
    color.blend_type = "MULTIPLY"
    link(m, color.outputs[0], bs.inputs["Base Color"])
    link(m, tex("Rough"), bs.inputs["Roughness"])
    normal = node(m, "NormalMap", 0.45, tex("nor_gl"))
    normal.space = "OBJECT"
    link(m, normal.outputs[0], bs.inputs["Normal"])
    return m


oak = finish("oak_veneer_01", (0.55, 0.55, 0.55), (0.86, 0.63, 0.45))
pier = finish("concrete_wall_004", (0.33, 0.33, 1.75), (0.76, 0.8, 0.85))


def assign(o, m):
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m


for o in s.objects:
    if o.name.startswith("Pier") and o.location.x < -21 and abs(o.location.y) < 12:
        assign(o, pier)
    if o.name.endswith("• worktop") or o.name == "Soldering return":
        assign(o, oak)
for m in bpy.data.materials:
    if m.name.startswith("Contract tile"):
        bs = m.node_tree.nodes["Principled BSDF"]
        n = node(m, "TexNoise", node(m, "TexCoord").outputs["Generated"], None, 390, 3)
        bump = node(m, "Bump")
        bump.inputs["Distance"].default_value = 0.0015
        bump.inputs["Strength"].default_value = 0.45
        link(m, n.outputs[0], bump.inputs["Height"])
        link(m, bump.outputs[0], bs.inputs["Normal"])
        tint = node(
            m, "MixRGB", 1, bs.inputs[0].links[0].from_socket, (0.52, 0.67, 0.86, 1)
        )
        tint.blend_type = "MULTIPLY"
        link(m, tint.outputs[0], bs.inputs[0])
w = bpy.data.worlds.new("U • Afternoon sky")
w.use_nodes = True
s.world = w
v = node(w, "VectorRotate")
v.rotation_type = "Z_AXIS"
v.inputs["Angle"].default_value = 2.1
link(w, node(w, "TexCoord").outputs["Generated"], v.inputs[0])
env = node(w, "TexEnvironment", v.outputs[0])
env.image = image("sky.hdr")
clip = node(w, "MixRGB", 1, env.outputs[0], (3, 3, 3, 1))
clip.blend_type = "DARKEN"
bg = w.node_tree.nodes["Background"]
link(w, clip.outputs[0], bg.inputs[0])
bg.inputs[1].default_value = 3.1
sun = s.objects["Afternoon"]
sun.rotation_euler = Vector((1, 0.23, -0.292)).to_track_quat("-Z", "Y").to_euler()
sun.data.energy = 14
sun.data.angle = 0.022
sun.data.color = (1, 0.75, 0.5)
s.view_settings.exposure = -0.39
glass = mat("Solar glazing", (0.9, 0.92, 0.95), 0.028, 1)
trans = node(glass, "BsdfTransparent", (0.95, 0.98, 1, 1))
mix = node(
    glass,
    "MixShader",
    0.032,
    trans.outputs[0],
    glass.node_tree.nodes["Principled BSDF"].outputs[0],
)
link(glass, mix.outputs[0], glass.node_tree.nodes["Material Output"].inputs[0])
for o in bpy.data.collections["02 • West"].objects:
    if o.name.startswith("Glazing"):
        assign(o, glass)


def mesh(name, vs, fs, m=None, parent=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vs, [], fs)
    if m:
        data.materials.append(m)
    return add(name, data, parent)


# Local buildings in the same metre frame as S.
vs = []
fs = []
idx = []
for item in json.loads((out / "lower.json").read_bytes()):
    prop = item["properties"]
    geom = item["geometry"]
    z = prop["Ground_Elevation"] * ft - s["floor_m"]
    h = prop["Bldg_Height"] * ft
    for poly in (
        geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    ):
        pts = [
            ((lon + 104.964) * 85700, (lat - 39.7451) * 111035)
            for lon, lat in poly[0][:-1]
        ]
        if len(pts) < 3 or any(x * x + y * y < 55**2 for x, y in pts):
            continue
        a = len(vs)
        n = len(pts)
        wall = rng.randrange(5)
        vs.extend((x, y, t) for t in (z - 10, z + h) for x, y in pts)
        for i in range(n):
            j = (i + 1) % n
            fs.append((a + i, a + j, a + j + n, a + i + n))
            idx.append(wall)
        fs.append(tuple(range(a + n, a + 2 * n)))
        idx.append(5)
city = s.objects["Downtown massing"].data
low = mesh("Denver • Low roofs", vs, fs).data
for m in city.materials:
    low.materials.append(m)
low.polygons.foreach_set("material_index", idx)
uv = low.uv_layers.new()
for f in low.polygons:
    if f.material_index == 5:
        continue
    a, b, c, _ = [low.vertices[k].co for k in f.vertices]
    width = max(1, round((a - b).length / 2.4)) / 16
    height = (c - b).length / 59
    for j, xy in zip(
        f.loop_indices, [(0, -height), (width, -height), (width, 0), (0, 0)]
    ):
        uv.data[j].uv = xy
for m in [*city.materials, *s.objects["Front Range"].data.materials]:
    target = m.node_tree.nodes["Material Output"].inputs[0]
    fade = node(
        m,
        "MapRange",
        node(m, "CameraData").outputs["View Distance"],
        100,
        7400,
        0,
        0.61,
    )
    haze = node(m, "Emission", (0.56, 0.74, 1, 1), 1.55)
    mix = node(
        m, "MixShader", fade.outputs[0], target.links[0].from_socket, haze.outputs[0]
    )
    link(m, mix.outputs[0], target)


# DETAIL
# Local dimensions in feet. Set dressing uses plan Y, controls use Blender Y.
def loc(v, parent):
    return Vector(v) * ft if parent else p(*v)


def box(name, center, size, m, r=0.01, parent=None):
    vs = [
        Vector((i * size[0], j * size[1], k * size[2])) * ft * 0.5
        for k in (-1, 1)
        for j in (-1, 1)
        for i in (-1, 1)
    ]
    o = mesh(
        name,
        vs,
        [
            (0, 2, 3, 1),
            (4, 5, 7, 6),
            (0, 1, 5, 4),
            (1, 3, 7, 5),
            (3, 2, 6, 7),
            (2, 0, 4, 6),
        ],
        m,
        parent,
    )
    o.location = loc(center, parent)
    if r:
        mod = o.modifiers.new("Radius", "BEVEL")
        mod.width = r * ft
        mod.segments = 4
        mod.harden_normals = True
    return o


def tube(name, path, r, m, parent=None, loop=False):
    d = bpy.data.curves.new(name, "CURVE")
    d.dimensions = "3D"
    d.bevel_depth = r * ft
    d.bevel_resolution = 3
    d.use_fill_caps = True
    sp = d.splines.new("BEZIER")
    sp.bezier_points.add(len(path) - 1)
    sp.use_cyclic_u = loop
    for b, pt in zip(sp.bezier_points, path):
        b.co = loc(pt, parent)
        b.handle_left_type = b.handle_right_type = "AUTO"
    d.materials.append(m)
    return add(name, d, parent)


black = mat("Carbon", (0.014, 0.018, 0.022), 0.33)
slate = mat("Graphite", (0.052, 0.061, 0.068), 0.34, 0.33)
nickel = mat("Satin nickel", (0.5, 0.52, 0.53), 0.25, 0.86)
paper = mat("Label stock", (0.79, 0.77, 0.68))
yellow = mat("Safety yellow", (0.96, 0.48, 0.02))
orange = mat("Vermilion", (0.59, 0.053, 0.009))
cloth = mat("Seat fabric", (0.036, 0.049, 0.058), 0.82)
cloth.node_tree.nodes["Principled BSDF"].inputs["Sheen Weight"].default_value = 0.34
col = group("Task chairs")
for who, turn in zip(["Owen", "Elena", "Maya", "Marcus"], [0.18, -0.34, 0.16, -0.27]):
    root = s.objects["MOVE • Chair • " + who]
    for ob in root.children:
        if ob.name.startswith(("Lumbar", "Back rail")) or ob.type == "CURVE":
            ob.hide_render = ob.hide_viewport = True
        if ob.name.startswith("Seat"):
            assign(ob, cloth)
    root.rotation_euler.z += turn
    if who == "Owen":
        root.location = p(19.3, 82.73, 0)

    def back(u, v):
        return (
            u * (0.76 + 0.073 * sin(v * pi) - 0.085 * v),
            -0.84 - 0.3 * v + 0.15 * sin(1.5 * pi * v) + 0.155 * u * u,
            1.59 + 1.99 * v - 0.12 * u * u * v + 0.07 * u * u * (1 - v),
        )

    for side in (-1, 1):
        tube("Back frame", [back(side, i / 8) for i in range(9)], 0.053, slate, root)
        tube(
            "Yoke",
            [
                (0, -0.4, 1.19),
                (side * 0.27, -1.09, 1.5),
                (side * 0.54, -0.96, 2.28),
                back(side, 0.47),
            ],
            0.064,
            black,
            root,
        )
        tube(
            "Tilt button",
            [(side * 0.71, -0.96, 2.45), (side * 0.79, -0.96, 2.45)],
            0.048,
            nickel,
            root,
        )
    for v in [0, 1]:
        tube("Edge", [back(i / 8, v) for i in range(-8, 9)], 0.046, black, root)
    for i in range(65):
        tube("Warp", [back(i / 32 - 1, j / 6) for j in range(7)], 0.009, black, root)
    for j in range(88):
        tube("Weft", [back(i / 3, j / 87) for i in range(-3, 4)], 0.006, cloth, root)
    box("Lumbar adjuster", (0, -0.94, 2.11), (1.15, 0.1, 0.27), black, 0.05, root)
    box("Seat pan", (0, 0, 1.24), (1.59, 1.48, 0.14), black, 0.06, root)
    tube(
        "Release",
        [(0, 0, 1.16), (0.7, 0.18, 1.08), (0.95, 0.19, 1.1)],
        0.031,
        nickel,
        root,
    )
    box("Paddle", (0.95, 0.19, 1.1), (0.23, 0.15, 0.08), black, 0.035, root)
col = group("Displays")
for name in (
    "TURN • Owen",
    "TURN • Marcus",
    "TURN • Maya",
    "TURN • Elena",
    "Map swivel",
):
    root = s.objects[name]
    box("Rear shell", (0, -0.029, 0), (1.76, 0.095, 0.87), black, 0.045, root)
    box("VESA", (0, 0.044, 0), (0.48, 0.065, 0.48), slate, 0.032, root)
    for i in range(30):
        box(
            "Exhaust",
            ((i - 14.5) * 0.051, -0.044, 0.453),
            (0.029, 0.012, 0.064),
            black,
            0.004,
            root,
        )
    for j in range(2):
        tube(
            "Signal" if j else "Power",
            [
                (0.37 + j * 0.12, 0.015, -0.23),
                (0.37 + j * 0.12, 0.076, -0.51),
                (0.13, 0.13 + j * 0.04, -0.65),
                (0, 0.09, -0.38),
                (0, 0.05, -0.14),
            ],
            0.015,
            black,
            root,
        )
    box("Serial", (-0.52, 0.021, -0.25), (0.37, 0.008, 0.112), paper, 0.003, root)
    for j in range(16):
        box(
            "Barcode",
            (-0.66 + j * 0.018, 0.026, -0.25),
            (0.005 + 0.007 * rng.random(), 0.003, 0.08),
            black,
            0,
            root,
        )
col = group("Owen • Repairs")
# A curved fan grille on the outward-facing side.
for i in range(1, 8):
    tube(
        "Fan guard",
        [
            (
                22.951,
                84.04 + 0.061 * i * cos(j * pi / 8),
                3.15 + 0.061 * i * sin(j * pi / 8),
            )
            for j in range(16)
        ],
        0.011,
        slate,
        None,
        True,
    )
for side in [-1, 1]:
    tube(
        "Cross brace",
        [(22.96, 84.04 + side * 0.44, 2.71), (22.96, 84.04 - side * 0.44, 3.59)],
        0.013,
        nickel,
    )
for i in range(11):
    box(
        "Cooling slot",
        (22.565, 81.85 + (i - 5) * 0.059, 2.85),
        (0.018, 0.033, 0.28),
        black,
    )
for i in range(2):
    for j in range(5):
        z = 2.597 + j * 0.21
        y = 86.57 + 0.37 * i
        box("Bin", (22.755, y, z), (0.021, 0.32, 0.17), slate)
        box(
            "Index",
            (22.77, y, z),
            (0.01, 0.223, 0.087),
            [yellow, paper, paper, paper, orange][j],
            0.003,
        )
        for k in range(2):
            box(
                "Print",
                (22.777, y + 0.025, z - 0.015 + k * 0.03),
                (0.004, 0.119 - k * 0.03, 0.012),
                black,
                0,
            )
for j in range(5):
    box("Rib", (22, 87.123, 2.597 + j * 0.21), (1.35, 0.025, 0.04), black)
for y in (85.28, 85.74):
    tube("Core", [(22.41, y, 2.89), (22.41, y, 2.898)], 0.083, black)
    for i in range(9):
        tube(
            "Tin",
            [(22.41, y, 2.593 + 0.026 * i), (22.41, y, 2.611 + 0.026 * i)],
            0.178,
            nickel,
        )
tube(
    "Solder",
    [
        (22.35, 85.32, 2.74),
        (22.2, 85.3, 2.72),
        (22.03, 85.22, 2.55),
        (21.82, 85.06, 2.535),
    ],
    0.006,
    nickel,
)
for j, y in enumerate([81.78, 82.02, 83.84]):
    tube(
        "Power lead",
        [
            (22.49 if j < 2 else 22.88, y, 2.66),
            (22.99, y, 2.62),
            (23.12, y + 0.22, 2.33),
            (23.04, y + 0.23, 1.91),
            (22.81, y, 1.94),
            (22.61, 81.52 + 0.12 * j, 2.18),
        ],
        0.021,
        black if j != 1 else orange,
    )
box("Distribution", (22.56, 82.65, 2.16), (0.26, 2.9, 0.24), black, 0.032)
# Spring-balanced magnifier, lit annulus, knurled clamp.
box("Clamp", (22.94, 84.82, 2.435), (0.23, 0.24, 0.27), slate, 0.04)
for dx in (-0.066, 0.066):
    for a, b in [
        ((22.94, 84.82, 2.56), (22.84, 85.15, 4.05)),
        ((22.84, 85.15, 4.05), (21.91, 84.31, 3.75)),
    ]:
        tube("Link", [(x + dx, y, z) for x, y, z in (a, b)], 0.032, slate)
for x, y, z in [(22.94, 84.82, 2.61), (22.84, 85.15, 4.05), (21.91, 84.31, 3.75)]:
    tube("Pivot", [(x - 0.116, y, z), (x + 0.116, y, z)], 0.072, black)
    tube("Bolt", [(x + 0.115, y, z), (x + 0.13, y, z)], 0.038, nickel)
for r, z, m in [(0.343, 3.73, slate), (0.338, 3.682, bpy.data.materials["Task light"])]:
    tube(
        "Inspection ring",
        [
            (
                21.71 + r * cos(i * pi / 12),
                84.04 + r * sin(i * pi / 12),
                z + 0.14 * sin(i * pi / 12),
            )
            for i in range(24)
        ],
        0.049 if m == slate else 0.026,
        m,
        None,
        True,
    )
lamp = bpy.data.lights.new("Bench LED", "AREA")
lamp.energy = 3
lamp.size = 0.19
lamp.color = (0.75, 0.89, 1)
add("Bench LED", lamp).location = p(21.71, 84.04, 3.58)
col = group("West • Trim")
for j in range(6, 18):
    y = j * 20 / 3
    for dy in [-0.126, 0.126]:
        box("Seal", (0.13, y + dy, 5.8), (0.11, 0.037, 11.2), slate)
    box("Sill", (0.49, y + 10 / 3, 0.89), (0.98, 6.65, 0.1), slate)
    for k in range(6):
        box(
            "Convector",
            (0.33 + k * 0.098, y + 10 / 3, 0.95),
            (0.043, 6.42, 0.023),
            black,
        )
for x in range(2, 32, 3):
    box("Deck seam", (x, 80, 11.455), (0.08, 74, 0.08), slate)
for y in range(43, 120, 8):
    for z, r, m in [
        (10.89, 0.089, slate),
        (11.17, 0.05, nickel),
        (11.34, 0.031, nickel),
    ]:
        tube("Service", [(0.17, y, z), (32, y, z)], r, m)
col = group("West • Practical fill")
fill = bpy.data.lights.new("Ceiling bounce", "AREA")
fill.energy = 109
fill.shape = "DISK"
fill.size = 3.7
fill.color = (0.84, 0.91, 1)
add("Ceiling bounce", fill).location = p(25, 83, 9.5)
col = group("West • Personal effects")


def lettering(string, at, scale, m, rot=(0, 0, 0)):
    d = bpy.data.curves.new("Print", "FONT")
    d.body = string
    d.align_x = "CENTER"
    d.align_y = "CENTER"
    d.size = scale * ft
    d.materials.append(m)
    o = add("Print • " + string, d)
    o.location = p(*at)
    o.rotation_euler = rot


for j in range(5):
    for i in range(15):
        if j == 4 and 4 <= i <= 9:
            continue
        lettering(
            [
                " 1234567890-+  ",
                " QWERTYUIOP[]  ",
                " ASDFGHJKL;    ",
                " ZXCVBNM,./    ",
                "               ",
            ][j][i],
            (19 + (i - 7) * 0.102, 80.49 + (j - 2) * 0.103, 2.589),
            0.04,
            paper,
        )
for x, y, title in [(22, 81.85, "HOT   /   ESD"), (21.98, 86.75, "SPARES   04")]:
    z = 3.124 if y < 82 else 3.54
    box("Tape", (x, y, z), (0.62, 0.155, 0.008), yellow, 0.003)
    lettering(title, (x, y, z + 0.005), 0.072, black, (0, 0, 0))
lettering("345 C", (21.412, 81.99, 2.875), 0.115, black, (pi / 2, 0, -pi / 2))
for j in range(3):
    tube(
        "Selector",
        [(21.439, 81.86 + 0.12 * j, 2.671), (21.408, 81.86 + 0.12 * j, 2.671)],
        0.043,
        [black, slate, orange][j],
    )
for j in range(8):
    box("Intake", (21.84 + j * 0.055, 82.318, 2.82), (0.029, 0.012, 0.24), black, 0.004)
tube("Iron collar", [(22.29, 82.85, 2.79), (22.15, 82.85, 2.93)], 0.12, black)
for j in range(6):
    tube(
        "Grip",
        [
            (21.69 + j * 0.043, 82.85, 3.32 - j * 0.036),
            (21.71 + j * 0.043, 82.85, 3.303 - j * 0.036),
        ],
        0.074,
        black,
    )
for y in (81.65, 81.77):
    tube(
        "Thermal lead",
        [
            (22.02, y, 3.12),
            (22.11, y + 0.1, 3.17),
            (22.43, y + 0.25, 3.23),
            (22.81, y + 0.12, 2.79),
            (22.68, y - 0.03, 2.53),
        ],
        0.012,
        black,
    )
# Written field log and removable tabs beside the keyboard.
box("Field book", (17.17, 80.62, 2.558), (0.64, 0.9, 0.105), slate, 0.03)
box("Log", (17.17, 80.62, 2.617), (0.6, 0.86, 0.015), paper, 0.004)
for i in range(12):
    box("Rule", (17.17, 80.32 + i * 0.057, 2.626), (0.52, 0.003, 0.002), slate, 0)
for i in range(8):
    tube(
        "Binding",
        [
            (16.83, 80.3 + i * 0.09, 2.55),
            (16.86, 80.3 + i * 0.09, 2.65),
            (16.91, 80.3 + i * 0.09, 2.61),
        ],
        0.007,
        nickel,
    )
lettering("04    /    BENCH", (17.17, 80.255, 2.629), 0.051, black)
tube("Pencil", [(17.08, 80.94, 2.65), (17.37, 80.33, 2.65)], 0.018, yellow)
for x, y in [(9.3, 77.37), (15.58, 75.26), (6.51, 80.7)]:
    for i in range(3):
        box(
            "Report",
            (x + i * 0.035, y, 2.515 + i * 0.012),
            (0.76, 0.92, 0.01),
            paper,
            0.003,
        ).rotation_euler.z = 0.1 * i
    for i in range(8):
        box(
            "Ledger row",
            (x + 0.05, y - 0.3 + 0.064 * i, 2.546),
            (0.53 if i < 7 else 0.38, 0.013, 0.002),
            slate,
            0,
        )
# Ground-level foliage for the nearest blocks. Placement is scenic.
col = group("Denver • Streets")
vs = []
fs = []
idx = []
for item in json.loads((out / "lower.json").read_bytes()):
    geom = item["geometry"]
    if geom["type"] != "Polygon":
        continue
    lon, lat = geom["coordinates"][0][0]
    x = (lon + 104.964) * 85700
    y = (lat - 39.7451) * 111035
    if x > -68 or x < -1220 or abs(y) > 1300:
        continue
    z = item["properties"]["Ground_Elevation"] * ft - s["floor_m"]
    for k in range(5):
        cx = x + rng.uniform(-10, 10)
        cy = y + rng.uniform(-10, 10)
        r = rng.uniform(2.5, 5.5)
        a = len(vs)
        t = rng.randrange(4)
        for j in range(5):
            for i in range(7):
                b = i * 2 * pi / 7 + j * 0.42
                d = r * rng.uniform(0.81, 1.21) * sin(0.1 + j * 0.74)
                vs.append(
                    (
                        cx + d * cos(b),
                        cy + d * sin(b),
                        z
                        + 2.02 * r
                        + r * cos(0.1 + j * 0.74) * rng.uniform(0.85, 1.22),
                    )
                )
                if j:
                    u = a + j * 7 + i
                    v = a + j * 7 + (i + 1) % 7
                    fs.append((u, v, v - 7, u - 7))
                    idx.append(t)
crowns = mesh("Neighborhood trees", vs, fs).data
for c in [
    (0.065, 0.109, 0.026),
    (0.12, 0.14, 0.045),
    (0.031, 0.072, 0.042),
    (0.074, 0.102, 0.044),
]:
    crowns.materials.append(mat("Foliage", c, 0.84))
crowns.polygons.foreach_set("material_index", idx)
crowns.polygons.foreach_set("use_smooth", [True] * len(fs))
bench = camera("141 • Bench", (16.14, 87.43, 6.27), (20.05, 81.27, 3.02), 25)
if not preview:
    bpy.context.preferences.filepaths.save_version = 0
    s.render.filepath = "//frame_"
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-U.blend"))
render("test" if preview else "140_Daylight")
s.camera = bench
render("insert" if preview else "141_Bench")
