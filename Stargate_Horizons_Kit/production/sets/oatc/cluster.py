"""X | Group look study, generated from W. Plan feet, local +Y away from the user."""

import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Euler, Vector

s = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "X"
assert "146 • Worktop" in s.objects and "147 • Cluster" not in s.objects
ft = 0.3048
M = bpy.data.materials
O = s.objects


def p(x, y, z):
    return Vector((x - 105, 80 - y, z)) * ft


def group(name):
    c = bpy.data.collections.new("X • " + name)
    s.collection.children.link(c)
    return c


def obj(name, data=None, parent=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.empty_display_size = 0.034
    return o


def hide(o):
    o.hide_render = o.hide_viewport = True


def finish(o, m):
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m


def root(name, at, angle=0, parent=None):
    o = obj("MOVE • " + name, None, parent)
    o.location = Vector(at) * ft if parent else p(*at)
    o.rotation_euler.z = angle
    return o


def copy(o, parent=None):
    a = o.copy()
    col.objects.link(a)
    a.parent = parent
    return a


def instance(source, name, at, angle=0):
    old = O["MOVE • " + source]
    dest = root(name, at, angle)
    for child in old.children:
        if not child.hide_render:
            copy(child, dest)
    return dest


def material(name, c):
    m = M["V • Moulded ABS"].copy()
    m.name = "X • " + name
    m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (*c, 1)
    return m


black = M["V • Black oxide"]
graphite = M["V • Moulded ABS"]
paper = M["W • Stock"]
ivory = M["V • Warm grey resin"]
silver = M["V • Machined alloy"]
brass = M["V • Contact plating"]
blue = M["V • Enamel"]
ink = M["V • Ballpoint"]
white = M["V • Silkscreen"]
kraft = material("Kraft", (0.56, 0.38, 0.183))
red = material("Red oxide", (0.45, 0.046, 0.019))
teal = material("Petrol", (0.012, 0.129, 0.123))
yellow = material("Tab", (0.91, 0.62, 0.12))


def mesh(name, vs, fs, m, parent):
    data = bpy.data.meshes.new(name)
    data.from_pydata([Vector(v) * ft for v in vs], [], fs)
    data.materials.append(m)
    return obj(name, data, parent)


def box(parent, name, pt, dims, m, r=0.004):
    x, y, z = [a / 2 for a in dims]
    o = mesh(
        name,
        [
            (i * x, j * y, k * z)
            for k in (-1, 1)
            for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        ],
        [(3, 2, 1, 0), (4, 5, 6, 7)]
        + [(i, (i + 1) % 4, 4 + (i + 1) % 4, i + 4) for i in range(4)],
        m,
        parent,
    )
    o.location = Vector(pt) * ft
    if r:
        mod = o.modifiers.new("Edge", "BEVEL")
        mod.width = r * ft
        mod.segments = 3
        mod.harden_normals = True
    return o


def disk(parent, name, pt, r, h, m, side=False):
    n = 40
    o = mesh(
        name,
        [
            (r * cos(i * 2 * pi / n), r * sin(i * 2 * pi / n), k * h / 2)
            for k in (-1, 1)
            for i in range(n)
        ],
        [tuple(reversed(range(n))), tuple(range(n, 2 * n))]
        + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)],
        m,
        parent,
    )
    o.location = Vector(pt) * ft
    if side:
        o.rotation_euler.x = pi / 2
    mod = o.modifiers.new("Rounded lip", "BEVEL")
    mod.width = min(h * 0.22, 0.004) * ft
    mod.segments = 3
    return o


def label(parent, txt, pt, size, m=ink, side=False):
    d = bpy.data.curves.new("Lettering", "FONT")
    d.body = txt
    d.align_x = "CENTER"
    d.align_y = "CENTER"
    d.size = size * ft
    d.materials.append(m)
    o = obj("Mark • " + txt, d, parent)
    o.location = Vector(pt) * ft
    if side:
        o.rotation_euler.x = pi / 2
    return o


def printmat(key):
    m = paper.copy()
    m.name = "X • " + key
    nt = m.node_tree
    t = nt.nodes.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(str(out / (key + ".png")))
    t.image.pack()
    nt.links.new(t.outputs[0], nt.nodes["Principled BSDF"].inputs[0])
    return m


prints = [printmat("leaf" + str(i)) for i in range(5)]


def graphic(parent, m, at, w, h, vertical=False):
    o = mesh(
        "REPLACE • " + m.name,
        [(i * w / 2, j * h / 2, 0) for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]],
        [(0, 1, 2, 3)],
        m,
        parent,
    )
    o.location = Vector(at) * ft
    if vertical:
        o.rotation_euler.x = pi / 2
    uv = o.data.uv_layers.new()
    for v, xy in zip(uv.data, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        v.uv = xy
    return o


def packet(who, x, y, z, a, idx, thick, flag):
    r = root(who + " • File " + str(idx), (x, y, z), a)
    box(r, "Cover", (0, 0, 0.004), (0.787, 1.024, 0.008), kraft, 0.003)
    box(r, "Tab", (0.19, 0.525, 0.005), (0.33, 0.084, 0.01), flag)
    label(r, "041  /  0" + str(idx + 1), (0.19, 0.533, 0.011), 0.034, black)
    for j in range(5):
        box(
            r,
            "Leaves",
            (0.004 * sin(j * 4), 0.005 * cos(j), 0.008 + (j + 0.5) * thick / 5),
            (0.71, 0.92, thick / 5),
            paper,
            0.001,
        ).rotation_euler.z = 0.008 * sin(j)
    graphic(r, prints[idx], (0, 0, thick + 0.009), 0.702, 0.91)
    box(r, "Page marker", (-0.382, 0.22, thick + 0.007), (0.104, 0.114, 0.004), flag)
    return r


def asset(key, at, a):
    dest = root(key, at, a)
    with bpy.data.libraries.load(str(out / (key + ".blend"))) as (src, dst):
        dst.objects = [
            n for n in src.objects if not n.startswith("vintage_stapler_staple")
        ]
    for o in dst.objects:
        col.objects.link(o)
        o.parent = dest
    bpy.context.view_layer.update()
    bottom = min(
        (o.matrix_local @ v.co).z for o in dst.objects for v in o.data.vertices
    )
    for o in dst.objects:
        o.location.z -= bottom
        for slot in o.material_slots:
            for n in slot.material.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image and not n.image.packed_file:
                    n.image.filepath = str(
                        out / "textures" / Path(n.image.filepath).name
                    )
                    n.image.pack()
    return dest


# Share W's geometry and images. Offset each wood sample to avoid identical grain.
seats = {
    "Marcus": (10, 76.25, -1),
    "Maya": (19, 76.25, -1),
    "Elena": (10, 79.75, 1),
    "Owen": (19, 79.75, 1),
}
for j, (who, (x, y, sign)) in enumerate(seats.items()):
    col = group(who)
    eq = bpy.data.collections["E • Desk equipment • " + who].objects
    for o in bpy.data.collections["E • Desk • " + who].objects:
        if o.name.startswith(("Drawer", "Steel post")):
            finish(o, graphite)
        if o.name.startswith("Handle"):
            finish(o, black)
    if who == "Owen":
        continue
    a = pi if sign < 0 else 0
    oak = M["W • Clear satin"].copy()
    oak.name = "X • " + who + " veneer"
    next(n for n in oak.node_tree.nodes if n.type == "MAPPING").inputs[
        "Location"
    ].default_value.x += 0.174 * (j + 1)
    finish(O[who + " • worktop"], oak)
    edge = copy(O["Edge band"])
    edge.location = p(x, y + sign * 1.501, 2.426)
    edge.rotation_euler.z = a
    pad = (x, y + sign * 0.75, 2.509)
    stitch = copy(O["Edge stitch"])
    stitch.rotation_euler.z = a
    stitch.location = p(*pad) - stitch.rotation_euler.to_matrix() @ p(19, 80.5, 2.509)
    for o in eq:
        key = o.name.split(".")[0]
        if key == "Desk pad":
            finish(o, M["W • Grained mat"])
        if key in [
            "Keyboard",
            "Mouse",
            "Key",
            "Space",
            "Pen cup",
            "Folder",
            "Report",
            "Mug",
            "Coffee",
            "Button",
            "LCD",
            "Calculator",
            "Planter",
            "Stem",
            "Leaf",
            "Soil",
            "Sample rack",
            "Specimen",
            "Journal",
            "Binder",
            "Spine",
            "Index",
            "To sign",
            "Challenge coin",
            "Dusk",
            "Ridgeline",
        ] or key.startswith("Insert • form"):
            hide(o)
        if key == "Flex" and who == "Marcus":
            hide(o)
        if key == "Rod" and (
            2.93 < o.location.z / ft < 3.08
            or (
                who == "Elena"
                and o.location.x / ft + 105 > 11
                and o.location.z / ft < 3.01
            )
        ):
            hide(o)
        if key == "Shade":
            finish(o, blue if who == "Elena" else black)
    kb = instance(
        "Mechanical keyboard",
        who + " keyboard",
        (x, y + sign * 0.74, 2.52),
        a + [0.061, -0.008, -0.06][j],
    )
    for o in kb.children:
        if o.name.startswith("Keycap"):
            finish(o, graphite if who != "Maya" else ivory)
        if o.name.startswith("Legend"):
            finish(o, white if who != "Maya" else black)
    instance(
        "Mouse",
        who + " mouse",
        (x + sign * 1.08, y + sign * 0.707, 2.518),
        a + [0.036, 0.13, -0.17][j],
    )
    cup = instance(
        "Stationery",
        who + " stationery",
        [(11.94, 76.276, 2.5), (20.893, 76.013, 2.5), (8.107, 79.95, 2.5)][j],
        a + 0.95 * j,
    )
    for o in cup.children:
        if j == 1 and "pencil_new" in o.name:
            hide(o)
        if j == 2 and "pen_red" in o.name:
            hide(o)
# DRESS
col = group("Marcus • queue")
for j in range(4):
    packet(
        "Marcus",
        7.1 - 0.047 * j,
        75.856 - 0.049 * j,
        2.5 + j * 0.053,
        pi + [-0.122, 0.084, -0.023, 0.138][j],
        [0, 4, 3, 0][j],
        0.044,
        [blue, red, teal, yellow][j],
    )
packet("Marcus", 8.066, 76.91, 2.5, pi - 0.116, 4, 0.026, blue)
instance("Stoneware", "Marcus coffee", (11.99, 75.208, 2.5), pi + 0.21)
asset("vintage_stapler", (13.266, 75.467, 2.5), 1.23)
frame = root("Marcus • print", (11.72, 76.998, 2.81), pi)
graphic(frame, printmat("ridge"), (0, 0, 0), 0.643, 0.418, True)
for i in range(3):
    coin = root(
        "Marcus • coin " + str(i + 1),
        (12.38 + i * 0.251, 76.13 - 0.1 * sin(i), 2.5),
        -0.31 + i * 0.37,
    )
    disk(coin, "Edge", (0, 0, 0.008), 0.081, 0.016, brass)
    disk(coin, "Enamel", (0, 0, 0.017), 0.07, 0.004, [blue, red, black][i])
    label(coin, ["CO", "V", "17"][i], (0, 0, 0.02), 0.052, brass)
for j, (x, y, txt) in enumerate([(9.465, 75.14, "SIGN"), (9.176, 75.082, "CALL")]):
    r = root("Marcus • " + txt, (x, y, 2.518), pi + 0.13 * j)
    box(r, "Flag", (0, 0, 0.0015), (0.25, 0.219, 0.003), yellow if j == 0 else kraft)
    label(r, txt, (0, 0, 0.0032), 0.053)
col = group("Maya • reconciliation")
asset("potted_plant_04", (15.6, 77.19, 2.5), -0.45)
for j in range(2):
    packet(
        "Maya",
        16.658 - j * 0.953,
        75.594,
        2.5,
        pi + 0.03 * j,
        1 + 2 * j,
        0.022,
        [teal, yellow][j],
    )
for i in range(5):
    r = root("Maya • ledger " + str(i + 1), (18.207 - 0.288 * i, 76.88, 2.5), pi)
    c = [blue, graphite, blue, teal, graphite][i]
    h = 1.13 + 0.03 * cos(i)
    for side in [-1, 1]:
        box(r, "Cover", (side * 0.122, 0, h / 2), (0.015, 0.99, h), c)
    box(r, "Contents", (0, 0.018, h * 0.49), (0.224, 0.93, h * 0.965), paper)
    box(r, "Spine", (0, -0.485, h / 2), (0.259, 0.054, h), c, 0.02)
    box(r, "Label", (0, -0.514, 0.746), (0.205, 0.008, 0.535), paper)
    box(
        r,
        "Index",
        (0, -0.522, 0.961),
        (0.18, 0.006, 0.045),
        [teal, red, yellow, blue, red][i],
    )
    for txt, z, size in [
        ("DNV", 0.857, 0.045),
        ("041", 0.767, 0.073),
        (["BANK", "WIRE", "CASH", "TRUST", "AUDIT"][i], 0.63, 0.036),
        ("0" + str(i + 1), 0.55, 0.052),
    ]:
        label(r, txt, (0, -0.521, z), size, ink, True)
    disk(r, "Eyelet", (0, -0.516, 0.236), 0.054, 0.01, silver, True)
    disk(r, "Inset", (0, -0.523, 0.236), 0.041, 0.006, black, True)
r = root("Maya • calculator", (21.125, 75.243, 2.5), pi - 0.091)
box(r, "Shell", (0, 0, 0.035), (0.475, 0.749, 0.07), graphite, 0.027)
box(r, "LCD", (0, 0.24, 0.076), (0.404, 0.143, 0.018), ivory)
label(r, "18,740.00", (0.025, 0.243, 0.087), 0.069)
for i, key in enumerate(
    [
        "MC",
        "MR",
        "M-",
        "M+",
        "7",
        "8",
        "9",
        "/",
        "4",
        "5",
        "6",
        "x",
        "1",
        "2",
        "3",
        "-",
        "0",
        ".",
        "=",
        "+",
    ]
):
    x = (i % 4 - 1.5) * 0.105
    y = 0.093 - (i // 4) * 0.1
    box(
        r, "Cap", (x, y, 0.089), (0.09, 0.081, 0.047), teal if i == 18 else black, 0.012
    )
    label(r, key, (x, y, 0.114), 0.04, white)
col = group("Elena • examination")
clip = asset("clipboard", (7.46, 80.618, 2.5), -0.096)
board = clip.children[0]
hit, z, _, _ = board.ray_cast(Vector((0, 0, 1)), Vector((0, 0, -1)))
assert hit
height = (board.location.z + z.z) / ft
box(clip, "Paper", (0, -0.022, height + 0.005), (0.676, 0.898, 0.01), paper)
graphic(clip, prints[2], (0, -0.022, height + 0.011), 0.673, 0.897)
for i in range(3):
    journal = root(
        "Elena • Field book " + str(i + 1),
        (8.063, 79.056, 2.5 + 0.086 * i),
        [0.07, -0.108, 0.12][i],
    )
    c = [blue, kraft, teal][i]
    for z in [0.005, 0.081]:
        box(journal, "Cloth", (0, 0, z), (0.723, 0.965, 0.01), c)
    box(journal, "Leaves", (0, 0, 0.043), (0.698, 0.935, 0.066), paper)
    box(journal, "Binding", (-0.345, 0, 0.043), (0.037, 0.965, 0.084), c, 0.013)
    box(journal, "Card", (0, 0.195, 0.087), (0.473, 0.249, 0.003), paper)
    label(journal, ["NOTES", "OPTICS", "FIELD LOG"][i], (0, 0.225, 0.09), 0.056)
    label(journal, "0" + str(i + 1), (0, 0.145, 0.09), 0.046)
tray = root("Elena • rack", (12.32, 80.64, 2.5))
box(tray, "Base", (0, 0, 0.028), (1.11, 0.412, 0.056), graphite, 0.02)
box(tray, "Tray", (0, 0, 0.067), (1.06, 0.37, 0.022), silver)
for i in range(5):
    x = (i - 2) * 0.197
    disk(tray, "Seat", (x, 0, 0.086), 0.092, 0.018, black)
    vial = root("Elena • sample " + str(i + 1), (x, 0, 0.095), 0, tray)
    disk(vial, "Wall", (0, 0, 0.156), 0.065, 0.312, teal if i % 2 else blue)
    disk(vial, "Label", (0, 0, 0.155), 0.067, 0.186, paper)
    disk(vial, "Cap", (0, 0, 0.336), 0.077, 0.068, red if i >= 3 else graphite)
    disk(vial, "Top", (0, 0, 0.372), 0.062, 0.005, ivory)
    label(vial, "A" + str(1 + i), (0, 0, 0.376), 0.052)
    label(vial, "0" + str(1 + i), (0, -0.068, 0.15), 0.044, ink, True)
for i in range(4):
    for j in range(2):
        if i in (0, 3):
            disk(
                tray,
                "Bolt",
                ((i - 1.5) * 0.313, (j - 0.5) * 0.302, 0.081),
                0.017,
                0.007,
                silver,
            )
r = root("Elena • optics", (12.51, 78.98, 2.5))
for z, radius, h, m in [
    (0.147, 0.245, 0.04, silver),
    (0.176, 0.228, 0.02, black),
    (0.245, 0.134, 0.116, brass),
    (0.545, 0.122, 0.042, silver),
    (0.595, 0.129, 0.049, black),
    (0.721, 0.174, 0.078, graphite),
    (0.898, 0.176, 0.048, teal),
    (1.391, 0.169, 0.023, black),
]:
    disk(r, "Lens assembly", (0, 0, z), radius, h, m)
for i in range(20):
    disk(
        r,
        "Knurl",
        (0.175 * sin(i * pi / 10), 0.175 * cos(i * pi / 10), 0.72),
        0.007,
        0.072,
        black,
    )
box(r, "Slide", (0, 0, 0.311), (0.377, 0.13, 0.016), ivory)
disk(r, "Object", (0, 0, 0.323), 0.039, 0.008, teal)


# LIGHTS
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


for o in bpy.data.collections["U • West • Personal effects"].objects:
    if o.name.startswith(("Report", "Ledger row")):
        hide(o)
# Consolidate each practical and the microscope under its own move control.
for who, at in [
    ("Elena", (6.78, 79.92, 2.5)),
    ("Marcus", (13.25, 77.02, 2.5)),
    ("Owen", (15.65, 78.85, 2.5)),
]:
    col = group(who + " • task light")
    lamp = root(who + " • lamp", at)
    collection = (
        "E • Owen • hardware" if who == "Owen" else "E • Desk equipment • " + who
    )
    active = False
    for o in bpy.data.collections[collection].objects:
        if o.name.startswith("Task lamp"):
            active = True
        if active:
            o.parent = lamp
            o.location -= lamp.location
            if o.name.startswith("Reading light"):
                break
    disk(lamp, "Bottom trim", (0, 0, 0.009), 0.344, 0.014, silver)
    disk(lamp, "Stem collar", (0, 0, 0.084), 0.085, 0.052, black)
    disk(lamp, "Switch", (0.165, 0, 0.073), 0.039, 0.017, graphite)
    disk(lamp, "Switch cap", (0.165, 0, 0.086), 0.025, 0.009, silver)
optic = O["MOVE • Elena • optics"]
active = False
for o in bpy.data.collections["E • Desk equipment • Elena"].objects:
    if o.name.startswith("Inspection stage"):
        active = True
    if active:
        if o.name.startswith("Rod") and o.location.z / ft < 2.8:
            hide(o)
        o.parent = optic
        o.location -= optic.location
        if o.name.startswith("Flex"):
            break
col = group("Detail • optics")
for x in (-0.526, 0.601):
    for y in (-0.203, 0.593):
        disk(optic, "Machine screw", (x, y, 0.13), 0.021, 0.009, silver)
        box(optic, "Slot", (x, y, 0.135), (0.025, 0.004, 0.002), graphite, 0)
for z in (1.245, 1.31):
    disk(optic, "Clamp", (0.49, 0.05, z), 0.098, 0.058, graphite)
disk(optic, "Adjuster", (0.49, -0.061, 1.28), 0.088, 0.114, black, True)
disk(optic, "Centre", (0.49, -0.121, 1.28), 0.038, 0.01, silver, True)
label(optic, "DX   /   40", (0.045, -0.165, 1.084), 0.049, graphite, True)
for j in range(9):
    box(
        optic,
        "Scale",
        (-0.47 + j * 0.025, -0.158, 0.126),
        (0.004, 0.065 if j % 4 == 0 else 0.031, 0.002),
        white,
        0,
    )
col = group("Personal • notes")


def pen(key, xyz, angle, parent=None):
    o = copy(O["stationery_supplies_" + key])
    place(o, Vector(xyz) * ft if parent else p(*xyz), (0, 0, angle), parent)
    return o


pen("pen_blue", (10.94, 75.52, 2.518), 1.225)
pen("pencil_used", (19.876, 75.239, 2.518), 0.267)
pen("pen_fancy", (0.225, -0.022, height + 0.0112), 1.67, clip)
pen("pencil_old", (10.801, 80.351, 2.518), 1.29)
# A working sheet pulled away from the approval stack.
file = root("Marcus • in review", (10.407, 76.878, 2.5), pi - 0.115)
for i in range(4):
    box(
        file,
        "Copies",
        (0, 0.006 * i, 0.001 + 0.002 * i),
        (0.711, 0.92, 0.002),
        paper,
        0.0005,
    ).rotation_euler.z = 0.008 * i
graphic(file, prints[0], (0, 0, 0.0083), 0.708, 0.916)
box(file, "Flag", (-0.321, -0.301, 0.009), (0.14, 0.079, 0.002), yellow)
label(file, "SIGN", (-0.321, -0.301, 0.0105), 0.03)
# Give the cases visible handling details and preserve all pivots.
for key in ["notes", "sample", "ledger", "map", "links"]:
    body = O["Panel • " + key]
    finish(body, graphite)
    pr = body.parent
    box(pr, "Bezel trim", (0, -0.193, -0.646), (2.1, 0.007, 0.02), black)
    label(pr, "D  /  27", (0, -0.2, -0.651), 0.023, ivory, True)
    for dx in [-1, 1]:
        disk(pr, "Screw", (dx, -0.046, -0.478), 0.022, 0.012, silver, True)
        box(pr, "Slot", (dx, -0.039, -0.478), (0.023, 0.004, 0.005), ink, 0)
    m = O["Insert • " + key].active_material
    bs = m.node_tree.nodes["Principled BSDF"].inputs
    bs["Coat Weight"].default_value = 0.16
    bs["Coat Roughness"].default_value = 0.18
    bs["Emission Strength"].default_value = 1.23
# Consolidated light rig, with one soft source above each bank.
col = group("West light")
for o in bpy.data.collections["W • Daylight"].objects:
    hide(o)
s.view_settings.exposure = -0.73
O["Ceiling bounce"].data.energy = 92
O["Window return"].data.energy = 99


def light(name, at, target, power, size, color):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "DISK"
    data.size = size
    data.energy = power
    data.color = color
    ob = obj(name, data)
    ob.location = p(*at)
    ob.rotation_euler = (p(*target) - ob.location).to_track_quat("-Z", "Y").to_euler()


light("North bank", (17, 73, 8.94), (17, 76.1, 2.5), 88, 2.3, (0.86, 0.92, 1))
light("South bank", (15.3, 82.98, 9.02), (15, 79.73, 2.5), 69, 2.5, (1, 0.91, 0.8))
light("Reflected west", (5.96, 76, 7.79), (11, 76.3, 2.5), 114, 1.96, (1, 0.86, 0.72))
# Final small-scale features for the close cameras.
col = group("Bench details")


def cord(parent, pts, r, m):
    d = bpy.data.curves.new("Cable", "CURVE")
    d.dimensions = "3D"
    d.bevel_depth = r * ft
    d.bevel_resolution = 3
    d.use_fill_caps = True
    sp = d.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for b, pt in zip(sp.bezier_points, pts):
        b.co = Vector(pt) * ft
        b.handle_left_type = b.handle_right_type = "AUTO"
    d.materials.append(m)
    return obj("Cord", d, parent)


for name, x, y, _ in [
    ("Marcus", -0.417, -0.516, -0.86),
    ("Elena", -0.433, 1.197, 0.43),
    ("Owen", 0.432, 0.429, 0.2),
]:
    lamp = O["MOVE • " + name + " • lamp"]
    disk(lamp, "Grommet", (x, y, 0.005), 0.104, 0.01, graphite)
    disk(lamp, "Strain relief", (x, y, 0.012), 0.049, 0.01, black)
    cord(
        lamp,
        [
            (x * 0.44, y * 0.18, 0.041),
            (x * 0.97, y * 0.25, 0.015),
            (x * 1.15, y * 0.72, 0.014),
            (x, y, 0.072),
            (x, y, 0),
        ],
        0.012,
        black,
    )
# Elena's optical focus scale and fluted grips.
for j in range(32):
    a = 2 * pi * j / 32
    disk(
        optic,
        "Focus grip",
        (0.49 + 0.086 * sin(a), -0.062, 1.28 + 0.086 * cos(a)),
        0.006,
        0.095,
        graphite,
        True,
    )
for j in range(5):
    vial = O["MOVE • Elena • sample " + str(j + 1)]
    for i in range(25):
        a = i * 2 * pi / 25
        disk(
            vial,
            "Rib",
            (0.077 * cos(a), 0.077 * sin(a), 0.335),
            0.0034,
            0.059,
            black if j < 3 else red,
        )
    for i in range(14):
        a = (i - 6.5) * 0.119
        line = box(
            vial,
            "Barcode",
            (0.067 * sin(a), -0.067 * cos(a), 0.192),
            (0.0024 + (i % 3) * 0.0014, 0.001, 0.039),
            black,
            0,
        )
        line.rotation_euler.z = a
    label(vial, "041", (0, -0.069, 0.094), 0.021, black, True)
# Digital calipers lie beside the sample tray.
gauge = root("Elena • calipers", (11.513, 79.325, 2.5), 1.14)
box(gauge, "Rail", (0, 0, 0.031), (0.767, 0.058, 0.023), silver)
for i in range(58):
    box(
        gauge,
        "Graduation",
        (-0.245 + 0.0105 * i, 0.015, 0.043),
        (0.0018, 0.025 if i % 5 == 0 else 0.014, 0.001),
        black,
        0,
    )
for x in [-0.361, -0.224]:
    box(gauge, "Jaw", (x, -0.048, 0.028), (0.038, 0.256, 0.053), silver)
    box(gauge, "Beak", (x, -0.175, 0.028), (0.024, 0.075, 0.048), silver)
box(gauge, "Reader", (-0.158, 0.005, 0.051), (0.222, 0.139, 0.086), black, 0.01)
box(gauge, "Display", (-0.158, 0.022, 0.095), (0.17, 0.069, 0.004), ivory)
label(gauge, "30.18", (-0.158, 0.022, 0.098), 0.051)
for i, m in enumerate((red, teal, yellow)):
    disk(gauge, "Preset", (-0.216 + i * 0.057, -0.031, 0.097), 0.013, 0.006, m)
# Insert set of reusable steel clips tucked around the exposed corners.
for who, x, y, z in [
    ("Marcus", 6.688, 75.338, 2.713),
    ("Maya", 16.464, 75.222, 2.531),
    ("Maya", 15.51, 75.219, 2.531),
]:
    c = root(who + " • clip", (x, y, z), pi + 0.069)
    cord(
        c,
        [
            (-0.011, -0.055, 0.003),
            (-0.011, 0.053, 0.003),
            (0.021, 0.057, 0.003),
            (0.02, -0.076, 0.003),
            (-0.023, -0.076, 0.003),
            (-0.023, 0.04, 0.005),
            (0.006, 0.041, 0.006),
            (0.006, -0.041, 0.005),
        ],
        0.0024,
        silver,
    )
    # Keep the removable clip with its folder when carried.
    bundle = O[
        "MOVE • Marcus • File 0.001"
        if who == "Marcus"
        else "MOVE • Maya • File " + ("1" if x > 16 else "3")
    ]
    c.parent = bundle
    c.location = bundle.rotation_euler.to_matrix().transposed() @ (
        c.location - bundle.location
    )
    c.rotation_euler.z -= bundle.rotation_euler.z
for i in range(5):
    ledger = O["MOVE • Maya • ledger " + str(i + 1)]
    for j in range(5):
        box(
            ledger,
            "Divider",
            (-0.087 + 0.045 * j, 0.022, (1.13 + 0.03 * cos(i)) * 0.973),
            (0.003, 0.926, 0.008),
            ivory,
            0,
        )
    for j in range(3):
        box(
            ledger,
            "Marker",
            (-0.085 + 0.068 * j, 0.506, 0.72 - j * 0.11),
            (0.009, 0.089, 0.091),
            [teal, kraft, yellow][j],
        )
# Tie the older personal frame and its print to a single handle.
for o in bpy.data.collections["E • Desk equipment • Marcus"].objects:
    if o.name.split(".")[0] in ("Personal frame", "Mat"):
        o.parent = frame
        o.location = Vector(
            (
                frame.location.x - o.location.x,
                frame.location.y - o.location.y,
                o.location.z - frame.location.z,
            )
        )
        o.rotation_euler.z -= pi
for i in range(3):
    pc = O["MOVE • Marcus • coin " + str(i + 1)]
    for j in range(24):
        a = j * pi / 12
        disk(
            pc, "Beading", (0.061 * cos(a), 0.061 * sin(a), 0.019), 0.0025, 0.002, brass
        )
# Map the 6 ft return along its own long grain direction.
ret = M["W • Clear satin"].copy()
ret.name = "X • Return"
next(n for n in ret.node_tree.nodes if n.type == "MAPPING").inputs[
    "Rotation"
].default_value.z = 0
finish(O["Soldering return"], ret)
trim = M["W • Matching lipping"].copy()
trim.name = "X • Return edge"
turn = next(n for n in trim.node_tree.nodes if n.bl_idname == "ShaderNodeVectorRotate")
turn.rotation_type = "Y_AXIS"
next(n for n in trim.node_tree.nodes if n.type == "MAPPING").inputs[
    "Rotation"
].default_value.z = 0
finish(O["Edge band.001"], trim)
col = group("Coverage")


def camera(name, a, b, lens, stop):
    o = obj(name, bpy.data.cameras.new(name))
    o.location = p(*a)
    v = p(*b) - o.location
    o.rotation_euler = v.to_track_quat("-Z", "Y").to_euler()
    o.data.lens = lens
    o.data.clip_end = 170000
    d = o.data.dof
    d.use_dof = True
    d.focus_distance = v.length
    d.aperture_fstop = stop
    d.aperture_blades = 9
    return o


shots = [
    camera("147 • Cluster", (31.35, 87.9, 6.52), (14.35, 78.3, 3.15), 24, 4),
    camera("148 • Reverse", (3.62, 70.72, 6.89), (14.6, 77.44, 3.0), 21, 4),
    camera("149 • Marcus", (11.34, 71, 5.52), (10.18, 76.21, 3.029), 26, 3.2),
    camera("150 • Maya", (18.02, 70.58, 5.74), (19.16, 76.04, 3.06), 23, 3.2),
    camera("151 • Elena", (10.57, 84.72, 5.73), (10.04, 79.85, 3.04), 24, 3.2),
    camera("152 • Owen", (16.14, 87.43, 6.27), (20.05, 81.27, 3.02), 25, 3.2),
    camera("153 • Review", (10.4, 73.2, 4.43), (11.75, 75.972, 2.672), 42, 4.8),
    camera("154 • Reconcile", (18.88, 73.45, 4.61), (16.85, 76.03, 2.75), 44, 5),
    camera("155 • Inspect", (10.22, 82.99, 4.71), (12.275, 80.02, 2.933), 40, 5),
    camera("156 • Repair", (18.81, 86.76, 4.98), (21.87, 83.59, 2.87), 46, 5.6),
]
# The inherited mouse mesh starts 0.02 ft above its pivot. Seat it on the pad.
for who in seats:
    mouse = O["MOVE • Mouse" if who == "Owen" else "MOVE • " + who + " mouse"]
    mouse.location.z = 2.498 * ft
s.camera = shots[0]
quick = "preview" in sys.argv
s.render.resolution_percentage = 39 if quick else 100
s.cycles.samples = 5 if quick else 36
s.render.use_persistent_data = True
s.cycles.device = "CPU"
if "metal" in sys.argv:
    cp = bpy.context.preferences.addons["cycles"].preferences
    cp.compute_device_type = "METAL"
    cp.refresh_devices()
    for device in cp.devices:
        device.use = device.type == "METAL"
    s.cycles.device = "GPU"
if not quick:
    bpy.context.preferences.filepaths.save_version = 0
    s.render.filepath = "//frame_"
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-X.blend"))
for c in shots:
    s.camera = c
    file = c.name.replace(" • ", "_")
    s.render.filepath = str(out / (("test" if quick else "") + file + ".png"))
    bpy.ops.render.render(write_still=True)
