"""S • Remaining support sets and floor continuity. Build from R."""

import sys
from itertools import pairwise
from math import pi
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "R • Presentation" in bpy.data.collections
    and "S • Meeting 2" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "S"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("S • " + n)
    s.collection.children.link(c)
    return c


room = group("Meeting 2")
cast = group("Stand-ins")
cams = group("Coverage")


def obj(n, loc, parent=None, data=None, col=None):
    o = bpy.data.objects.new(n, data)
    (room if col is None else col).objects.link(o)
    o.parent = parent
    o.location = loc
    if data is None:
        o.empty_display_size = 0.13
    return o


def duplicate(src, dst, col):
    for part in src.children:
        new = part.copy()
        col.objects.link(new)
        new.parent = dst
        duplicate(part, new, col)


def fixture(n, source, x, y, turn=0, z=0, col=None):
    root = obj(n, pos(x, y, z), col=col)
    root.rotation_euler.z = turn
    duplicate(s.objects[source], root, room if col is None else col)
    return root


def mark(n, source, x, y, turn):
    return fixture("MARK • " + n, "CAST • " + source, x, y, turn, 0.025, cast)


wood = "K • Oiled walnut"
iron = "Powder coat"
ink = "Charcoal polymer"
white = "Plaster"
brass = "Brushed brass"
navy = "Navy"


def box(n, x, y, z, w, d, h, m, r=0.01, parent=None):
    data = bpy.data.meshes.new(n)
    data.from_pydata(
        [
            (i * w * ft / 2, j * d * ft / 2, k * h * ft / 2)
            for i in (-1, 1)
            for j in (-1, 1)
            for k in (-1, 1)
        ],
        [],
        [
            (0, 1, 3, 2),
            (4, 6, 7, 5),
            (0, 4, 5, 1),
            (2, 3, 7, 6),
            (0, 2, 6, 4),
            (1, 5, 7, 3),
        ],
    )
    data.materials.append(bpy.data.materials[m])
    o = obj(
        n,
        pos(x, y, z + h / 2) if parent is None else Vector((x, -y, z + h / 2)) * ft,
        parent,
        data,
    )
    if r:
        b = o.modifiers.new("Edges", "BEVEL")
        b.width = r * ft
        b.segments = 3
        b.harden_normals = True
    return o


def text(n, txt, x, y, z, size, yaw=0, m="Paper"):
    data = bpy.data.curves.new(n, "FONT")
    data.body = txt
    data.size = size * ft
    data.align_x = data.align_y = "CENTER"
    data.extrude = 0.005 * ft
    data.materials.append(bpy.data.materials[m])
    o = obj(n, pos(x, y, z), data=data)
    o.rotation_euler = (pi / 2, 0, yaw)
    return o


def light(n, x, y, z, w, energy, tint):
    d = bpy.data.lights.new(n, "AREA")
    d.shape = "DISK"
    d.size = w * ft
    d.energy = energy
    d.color = tint
    return obj(n, pos(x, y, z), data=d)


def door(x, y, sign, label):
    leaf = obj("OPEN • " + label, pos(x + 1.85, y))
    leaf["Open"] = 0.0
    leaf.id_properties_ui("Open").update(min=0, max=1)
    drv = leaf.driver_add("rotation_euler", 2).driver
    v = drv.variables.new()
    v.name = "swing"
    v.targets[0].id = leaf
    v.targets[0].data_path = '["Open"]'
    drv.expression = f"{sign * 1.570796}*swing"
    box("Solid door", -1.85, 0, 0.05, 3.7, 0.155, 7.92, wood, 0.025, leaf)
    for face in (-1, 1):
        box("Lever base", -3.34, 0.125 * face, 3.1, 0.15, 0.16, 0.25, iron, 0.01, leaf)
        box(
            "Lever",
            -3.16,
            0.24 * face,
            3.19,
            0.48,
            0.09,
            0.081,
            "Brushed steel",
            0.018,
            leaf,
        )
    box("Room plaque", x - 3.3, y - sign * 0.237, 4.56, 2.27, 0.066, 0.77, navy)
    text(
        "Room label",
        label.upper(),
        x - 3.3,
        y - sign * 0.28,
        4.95,
        0.211,
        0 if sign < 0 else pi,
    )
    return leaf


def shot(n, eye, aim, lens):
    d = bpy.data.cameras.new(n)
    d.clip_end = 170000
    d.lens = lens
    o = obj(n, pos(*eye), data=d, col=cams)
    o.rotation_euler = (pos(*aim) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


def finish(name, c, glow=0):
    m = bpy.data.materials.new("S • " + name)
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*c, 1)
    if glow:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = glow
    return m.name


def unit(n, x, y, z=0, yaw=0):
    root = obj(n, pos(x, y, z))
    root.rotation_euler.z = yaw
    return root


def part(root, n, x, y, z, w, d, h, m, r=0.016):
    return box(n, x, y, z, w, d, h, m, r, root)


steel = "Brushed steel"
oak = "Ash"
mat = "P • Graphite rubber"
stone = "Stone"
teal = "P • Petrol enamel"
glow = "P • Opal"
amber = "P • Index"
signal = "P • Signal"
felt = "R • Acoustic felt"
tile = finish("Ceramic", (0.49, 0.57, 0.54))
mirror = finish("Silvered glass", (0.37, 0.5, 0.57))
b = bpy.data.materials[mirror].node_tree.nodes.get("Principled BSDF")
b.inputs["Metallic"].default_value = 0.92
b.inputs["Roughness"].default_value = 0.11


def hinge(a, sign):
    a["Open"] = 0.0
    a.id_properties_ui("Open").update(min=0, max=1)
    d = a.driver_add("rotation_euler", 2).driver
    v = d.variables.new()
    v.name = "angle"
    v.targets[0].id = a
    v.targets[0].data_path = '["Open"]'
    d.expression = f"{sign * pi / 2}*angle"
    return a


def west(y, label):
    a = hinge(unit("OPEN • " + label, 76, y + 1.85), -1)
    part(a, "Door", 0, -1.85, 0.045, 0.16, 3.7, 7.92, wood)
    for side in (-1, 1):
        part(a, "Handle", side * 0.14, -3.3, 3, 0.18, 0.12, 0.56, steel)
    box("Room plaque", 75.758, y - 3.65, 4.52, 0.07, 2.95, 0.82, navy)
    text("Room name", label.upper(), 75.71, y - 3.65, 4.93, 0.21, -pi / 2)
    return a


def bench(x, y, w, d, z=2.55):
    a = unit("MOVE • Worktable", x, y)
    part(a, "Work surface", 0, 0, z - 0.15, w, d, 0.15, oak, 0.048)
    for dx in (-w / 2 + 0.38, w / 2 - 0.38):
        for dy in (-d / 2 + 0.38, d / 2 - 0.38):
            part(a, "Tube", dx, dy, 0.03, 0.17, 0.17, z - 0.18, iron)
    return a


def bins(x, y, z, i):
    a = unit("PROP • Carton", x, y, z)
    part(a, "File box", 0, 0, 0, 1.86, 1.44, 1.04, "Kraft" if i % 3 else teal, 0.025)
    part(a, "Cover", 0, 0, 1.03, 1.9, 1.49, 0.15, "Kraft" if i % 3 else teal)
    for side in (-1, 1):
        part(a, "Label", 0, 0.727 * side, 0.31, 1, 0.021, 0.43, "Paper")
        part(
            a, "Tab", 0.3, 0.75 * side, 0.33, 0.22, 0.02, 0.39, amber if i % 2 else navy
        )
    return a


def shelves(x, y, n, flip=0):
    a = unit("MOVE • Shelves", x, y, 0, flip)
    w = 2.14 * n
    for dx in (-w / 2, w / 2):
        for dy in (-0.92, 0.92):
            part(a, "Upright", dx, dy, 0.02, 0.12, 0.12, 7.32, iron)
    for j in range(5):
        part(a, "Shelf", 0, 0, 0.19 + j * 1.68, w, 2, 0.115, steel)
        if j == 4:
            continue
        for i in range(n):
            if (i + j * 2 + int(x)) % 6 == 0:
                continue
            c = bins(x, y, 0.305 + j * 1.68, i + j)
            c.parent = a
            c.location = Vector(((i - (n - 1) / 2) * 2.14, 0, 0.305 + j * 1.68)) * ft
    return a


def sideboard(x, y, width):
    box("Base", x, y, 0.03, width, 2.15, 2.77, wood, 0.032)
    box("Counter", x, y, 2.8, width + 0.12, 2.32, 0.15, stone, 0.025)
    for i in range(4):
        for side in (-1, 1):
            xx = x + (i - 1.5) * width / 4
            box("Face", xx, y + side * 1.11, 0.22, width / 4 - 0.05, 0.08, 2.51, wood)
            box("Pull", xx, y + side * 1.19, 2.37, 0.72, 0.08, 0.06, brass)


# Meeting 2 retains the six chairs and separate north blinds in the approved plan.
old = [
    o
    for o in bpy.data.collections["12 • Leadership"].objects
    if 71 < 105 + o.location.x / ft < 90 and 0 < 80 - o.location.y / ft < 30
]
assert len(old) == 27
for o in old:
    o.hide_render = o.hide_viewport = True
meeting = door(84, 30, -1, "Meeting 2")
box("Inset carpet", 80.5, 14.3, 0.021, 14.2, 18, 0.028, "Carpet")
table = unit("MOVE • Six place", 80.5, 14)
part(table, "Walnut", 0, 0, 2.37, 4.75, 9.53, 0.17, wood, 0.08)
for sign in (-1, 1):
    part(table, "Shoe", 0, sign * 2.84, 0.05, 3.2, 1.27, 0.095, iron)
    part(table, "Column", 0, sign * 2.84, 0.14, 0.75, 0.54, 2.23, iron)
part(table, "Power", 0, 0, 2.54, 0.52, 2.41, 0.035, iron)
for i, (x, y, yaw) in enumerate(
    [
        (76.96, 11.98, -pi / 2),
        (76.96, 16.02, -pi / 2),
        (84.04, 11.98, pi / 2),
        (84.04, 16.02, pi / 2),
        (80.5, 8, pi),
        (80.5, 20, 0),
    ]
):
    fixture("MOVE • Meeting seat", "MOVE • Conference South", x, y, yaw, 0.05)
    if i in (0, 1, 2, 5):
        mark("Meeting " + str(i), "Support 0" + str((i % 4) + 1), x, y, yaw)
    if i < 4:
        fixture(
            "PROP • Agenda",
            "PROP • Brief 1",
            x + (1.96 if i < 2 else -1.96),
            y,
            yaw,
            2.54,
        )
        fixture(
            "PROP • Tea",
            "PROP • Cup 1",
            x + (2.52 if i < 2 else -2.52),
            y + 0.96,
            0,
            2.54,
        )
sideboard(76.39, 28.32, 8)
fixture("MOVE • Meeting plant", "MOVE • Sofa plant", 86.9, 4.3)
for i in range(16):
    box("Acoustic batten", 71.31, 8 + i * 0.78, 0.06, 0.16, 0.22, 10.8, oak)
box("Display", 71.56, 14, 3.38, 0.22, 7.22, 4.18, ink, 0.07)
src = s.objects["INSERT • Conference"]
tv = obj("INSERT • Meeting 2", pos(71.695, 14, 5.47), data=src.data.copy())
tv.rotation_euler = (pi / 2, 0, pi / 2)
tv.scale = src.scale * 0.865
tv.data.materials[0] = src.data.materials[0].copy()
tv.data.materials[0].name = "S • Meeting feed"
box("Whiteboard", 89.63, 15, 3, 0.16, 10.3, 4.77, "Paper")
box("Tray", 89.4, 15, 3, 0.42, 9.95, 0.12, iron)
light("Table wash", 80.5, 14, 9.72, 6, 148, (1, 0.855, 0.72))

room = group("Records")
west(87.5, "Records")
for i, x in enumerate((80, 84, 88, 92, 96, 100)):
    for y, sign in ((79, 1), (96, -1)):
        for j in range(5):
            box("Drawer", x, y + sign * 1.104, 0.27 + j, 3.78, 0.034, 0.97, "Core")
            box("ID", x - 1.14, y + sign * 1.14, 0.55 + j, 0.86, 0.04, 0.34, "Paper")
        if i % 2:
            bins(x, y, 5.55, i)
bench(90, 87.5, 10, 4.3, 3.05)
for x in (86.8, 88.96):
    bins(x, 87.5, 3.05, int(x))
fixture("PROP • Retrieval", "PROP • Brief 1", 92, 87.4, 0.16, 3.05)
shelves(101.18, 87.5, 4, pi / 2)
light("Sort", 90, 87, 9.81, 5, 177, (1, 0.91, 0.74))

room = group("Print")
west(69.5, "Copy and print")
sideboard(91, 75.25, 17)
for x in (85, 93):
    a = unit("MOVE • Copier", x, 64.78)
    part(a, "Cabinet", 0, 0, 0.18, 4.32, 3.13, 3.04, stone, 0.105)
    for i in range(3):
        part(a, "Paper drawer", 0, 1.59, 0.28 + i * 0.89, 4.09, 0.11, 0.83, white)
        part(a, "Recess", 0, 1.662, 0.87 + i * 0.89, 1.54, 0.035, 0.144, ink)
    part(a, "Output", -0.66, 0, 3.22, 2.87, 2.8, 0.84, ink)
    part(a, "Spine", 1.52, 0, 3.19, 1.21, 3.04, 0.95, white)
    part(a, "Lid", 0, 0, 4.04, 4.4, 3.24, 0.36, stone, 0.07)
    part(a, "Feeder", -0.64, 0, 4.38, 2.7, 2.4, 0.37, iron, 0.06)
    part(a, "Controls", 1.21, 1.8, 3.83, 1.37, 0.31, 0.86, ink)
    part(a, "Panel", 1.21, 1.97, 3.92, 1.08, 0.04, 0.62, "Display")
for j in range(6):
    box("Mail divider", 84 + j * 2.08, 76, 3, 0.09, 1.43, 3.23, oak)
for j in range(4):
    box("Mail shelf", 89.2, 76, 3 + j * 1.04, 10.5, 1.45, 0.09, oak)
    for i in range(4):
        box("Ream", 84.98 + i * 2.08, 75.94, 3.1 + j * 0.99, 1.45, 1.16, 0.26, "Paper")
shelves(101, 69.5, 4, pi / 2)
light("Print", 88, 69.6, 10, 5, 150, (1, 0.91, 0.8))

room = group("Supply")
door(117, 30, -1, "Supply")
for x in (109.85, 124.15):
    for y in (7.2, 18.58):
        shelves(x, y, 5, pi / 2)
bench(117, 12, 4, 8, 3)
bins(117, 12, 3, 2)
bins(117, 14, 3, 1)
fixture("MOVE • Stock cart", "MOVE • Field cart", 113.9, 24, pi / 2)
room = group("Utility")
door(161, 130, 1, "Utility")
for x in (154, 168):
    shelves(x, 150, 5, pi / 2)
for j in range(3):
    x = 153.55 + j * 1.94
    box("Utility locker", x, 131.62, 0.05, 1.91, 2.53, 7.3, "Core")
    box("Latch", x + 0.67, 132.96, 3.37, 0.14, 0.12, 0.64, steel)
    for k in range(4):
        box("Vent", x, 132.9, 6.18 + k * 0.15, 1.33, 0.05, 0.057, ink)
box("Slop basin", 168, 138, 0.13, 3.08, 4.43, 2.71, white, 0.091)
box("Basin recess", 168, 138, 2.84, 2.66, 4.02, 0.02, steel)
box("Faucet", 169.28, 138, 2.87, 0.11, 0.15, 1.49, steel)
box("Spout", 168.7, 138, 4.25, 1.19, 0.16, 0.13, steel)
for j in range(3):
    x = 155.47 + j * 1.22
    box("Cleaning handle", x, 134, 0.25, 0.105, 0.105, 5, oak)
    box("Brush", x, 134, 0.03, 1.13, 0.52, 0.26, teal)
for x in (160, 161.74):
    box("Rolling bin", x, 148, 0.18, 1.59, 2.05, 2.67, teal, 0.095)
    box("Lid", x, 148, 2.8, 1.68, 2.16, 0.24, ink)
    for y in (147.34, 148.66):
        box("Wheel", x, y, 0.03, 1.26, 0.24, 0.225, iron)

room = group("IT and mechanical")
door(118, 40, 1, "IT and plant")
for i, x in enumerate((107, 111.18, 115.36, 119.54, 123.72)):
    a = unit("MOVE • Server", x, 57.8)
    part(a, "Frame", 0, 0, 0.08, 3.82, 4.52, 8.43, iron)
    part(a, "Inset", 0, -2.29, 0.33, 3.46, 0.14, 7.94, mat)
    for j in range(11):
        part(
            a,
            "Compute tray",
            0,
            -2.39,
            0.49 + j * 0.691,
            3.24,
            0.12,
            0.56,
            ink if j % 4 else steel,
        )
        for k in range(3):
            part(
                a,
                "Status",
                1.35 - k * 0.19,
                -2.47,
                0.72 + j * 0.691,
                0.097,
                0.035,
                0.078,
                amber if (j + k + i) % 8 == 0 else signal,
            )
        part(a, "Intake", -0.42, -2.47, 0.7 + j * 0.691, 1.52, 0.03, 0.105, iron)
for x in (106, 109, 112):
    box("Disconnect", x, 41.2, 1, 2.8, 1.56, 6.7, "Core")
    box("Panel", x, 42.03, 2, 2.5, 0.13, 4.83, iron)
    box("Label", x, 42.12, 6, 0.96, 0.065, 0.32, amber)
for i in range(2):
    y = 45 + i * 8.2
    box("Air handler", 130.3, y, 0.12, 5.2, 7.8, 8.4, steel, 0.09)
    for j in range(13):
        box("Return", 127.65, y, 1.45 + j * 0.38, 0.14, 6.85, 0.17, iron)
    box("Duct", 130.3, y, 8.52, 3, 4, 1.48, steel)
box("Trunk", 118, 49, 9.7, 25.2, 2.13, 1.19, steel)
for x in (108, 114, 120, 126):
    box("Band", x, 49, 9.6, 0.19, 2.32, 1.36, iron)
light("IT work", 114, 52, 9, 5, 234, (0.74, 0.89, 1))
for tag, cy in (("North", 51), ("South", 109)):
    room = group("Restroom " + tag)
    west(cy, "Restroom " + tag)
    box("Tile", 89.5, cy, 0, 26.56, 21.55, 0.035, tile)
    box("Entry screen", 82.42, cy, 0.04, 0.35, 9.26, 9.27, teal)
    for j in range(18):
        box(
            "Screen batten", 82.19, cy - 4.21 + j * 0.495, 0.055, 0.16, 0.15, 9.23, wood
        )
    box("Plinth", 88, cy - 9.46, 0.34, 11.7, 2.35, 2.38, wood)
    box("Vanity", 88, cy - 9.3, 2.68, 12, 2.79, 0.23, white)
    for x in (84.1, 88, 91.9):
        box("Sink", x, cy - 9.22, 2.91, 2.72, 1.68, 0.09, tile, 0.044)
        box("Drain", x, cy - 9.22, 3, 0.23, 0.23, 0.02, steel)
        box("Mixer", x, cy - 10.29, 2.91, 0.135, 0.12, 0.82, steel)
        box("Tap", x, cy - 9.95, 3.64, 0.16, 0.81, 0.12, steel)
        box("Mirror", x, cy - 10.65, 3.67, 3.51, 0.11, 4.12, mirror)
        box("Vanity light", x, cy - 10.53, 7.84, 3.49, 0.14, 0.16, glow)
    for x in (85, 87.6):
        box("Dispenser", x, cy + 10.36, 3.72, 1.62, 0.79, 1.83, white, 0.085)
        box("Towel slot", x, cy + 9.91, 3.85, 1.13, 0.14, 0.24, ink)
    bounds = [cy - 10.8, cy - 6.1, cy - 1.4, cy + 3.3, cy + 10.8]
    for j, (lo, hi) in enumerate(pairwise(bounds)):
        y = (hi + lo) / 2
        if j:
            box("Cubicle", 98.77, lo, 0.38, 7.83, 0.13, 7.41, felt)
        for side in (-1, 1):
            box(
                "Return",
                94.8,
                y + side * ((hi - lo) / 4 + 0.9),
                0.38,
                0.15,
                (hi - lo) / 2 - 1.8,
                7.41,
                felt,
            )
        leaf = hinge(unit(f"OPEN • {tag} stall {j + 1}", 94.8, y + 1.75), -1)
        part(leaf, "Cubicle leaf", 0, -1.75, 0.42, 0.13, 3.5, 7.33, teal)
        part(leaf, "Latch", -0.11, -3.13, 3.23, 0.15, 0.26, 0.45, steel)
        box("WC", 101.12, y, 0.05, 2.81, 1.61, 1.44, white, 0.35)
        box("Seat", 100.96, y, 1.49, 2.42, 1.69, 0.14, white, 0.066)
        box("Flush", 102.67, y, 2.77, 0.15, 0.75, 0.48, steel)
        box("Roll", 99, lo + 0.28, 2.34, 0.71, 0.44, 0.53, "Paper")
    light("Vanity wash", 88, cy - 7, 9.65, 6, 170, (1, 0.9, 0.75))
    light("Aisle", 91, cy + 4, 10, 5, 129, (1, 0.91, 0.8))


# Cab linings sit within the original six shaft bays. One slider control per car.
def slide(leaf, owner, dx):
    d = leaf.driver_add("location", 0).driver
    v = d.variables.new()
    v.name = "amount"
    v.targets[0].id = owner
    v.targets[0].data_path = '["Open"]'
    d.expression = f"{leaf.location.x}+({dx * ft})*amount"


lifts = []


def cab(label, x, y, sign, width, depth, freight=False):
    a = unit("SLIDE • " + label, x, y)
    lifts.append(a)
    a["Open"] = 0.0
    a.id_properties_ui("Open").update(min=0, max=1)
    back = y + sign * depth
    mid = (y + back) / 2
    lining = iron if freight else wood
    for side in (-1, 1):
        if freight:
            leaf = box("Freight slider", x + side * 1.41, y, 0, 2.8, 0.17, 8, steel)
        else:
            leaf = next(
                o
                for o in bpy.data.collections["05 • Core"].objects
                if o.name.startswith("Lift leaf")
                and (o.location - pos(x + side * 0.96, y, 4)).length < 0.008
            )
        slide(leaf, a, side * (2.85 if freight else 1.95))
        span = width / 2 - (2.85 if freight else 1.99)
        box(
            "Inside return",
            x + side * (width / 2 - span / 2),
            y + sign * 0.39,
            0.02,
            span,
            0.21,
            8.89,
            steel,
        )
        box("Car side", x + side * width / 2, mid, 0, 0.19, depth, 9.1, lining)
        box(
            "Side rail",
            x + side * (width / 2 - 0.24),
            mid + sign * 0.99,
            3,
            0.23,
            depth - 2.88,
            0.14,
            steel,
        )
        for j in range(1, 4):
            box(
                "Panel seam",
                x + side * (width / 2 - 0.103),
                y + sign * depth * j / 4,
                0.1,
                0.027,
                0.064,
                8.7,
                ink,
            )
    box("Head", x, y + sign * 0.39, 8, width, 0.21, 1, steel)
    box("Floor", x, mid, 0.002, width, depth, 0.051, mat if freight else "Carpet")
    box("Car back", x, back, 0, width, 0.21, 9, iron)
    for j in range(4):
        box(
            "Back panel",
            x + width * ((j + 0.5) / 4 - 0.5),
            back - sign * 0.14,
            0.18,
            width / 4 - 0.064,
            0.13,
            8.62,
            steel if freight else lining,
        )
    box("Back rail", x, back - sign * 0.37, 3, width - 0.62, 0.28, 0.14, steel)
    box("Car roof", x, mid, 8.94, width, depth, 0.18, iron)
    for side in (-1, 1):
        box(
            "Light strip",
            x + side * width * 0.31,
            mid,
            8.86,
            0.92,
            depth - 0.94,
            0.095,
            glow,
        )
    light("Cab wash", x, mid, 8.71, 4, 156, (1, 0.9, 0.76))
    panel = x + width / 2 - 0.154
    py = y + sign * 1.51
    box("Call panel", panel, py, 2.42, 0.16, 1.43, 4.3, ink)
    text("Floor", "20", panel - 0.097, py, 6.16, 0.52, -pi / 2, glow)
    for j in range(24):
        box(
            "Button",
            panel - 0.11,
            py + (j % 4 - 1.5) * 0.294,
            2.75 + j // 4 * 0.44,
            0.09,
            0.211,
            0.207,
            amber if j == 19 else steel,
        )
    return a


for row, y, sg in (("N", 72, -1), ("S", 88, 1)):
    for i, x in enumerate((108, 118, 128)):
        name = row + str(i + 1)
        room = group("Lift " + name)
        cab(name, x, y, sg, 8.65, 8.71)
room = group("Service")
service = door(118, 120, -1, "Service lift")
cab("Freight", 118, 110, -1, 12, 10.7, True)
for x, w in ((109.02, 11.94), (127.48, 13.04)):
    box("Shaft return", x, 110, 0, w, 0.42, 11.5, "Core")
box("Shaft header", 118, 110, 8, 6, 0.42, 3.5, "Core")
for side in (-1, 1):
    box("Guard", 118 + side * 3.75, 111, 0.035, 0.46, 0.46, 3.25, amber, 0.05)
    box("Bumper", 118 + side * 9, 110.31, 2.22, 8, 0.22, 0.59, ink)
text("Service sign", "FREIGHT    /    20", 118, 110.24, 9, 0.48)
box("Call", 122.45, 110.35, 3.3, 0.52, 0.23, 1.22, steel)
light("Loading", 118, 115, 10, 6, 162, (1, 0.87, 0.74))
for x in (106.6, 128.7):
    bench(x, 115, 4.3, 6.36, 0.47)
    for y in (113.32, 115.1, 116.94):
        bins(x, y, 0.47, 2)

# Preserve the shell objects and their fly switches. Replace each continuous slab
# with panels around two clear holes for the stair flights.
holes = [(92.75, 105.25, 5, 23), (135.75, 148.25, 137, 155)]


def cut(obj, rectangles):
    verts = []
    faces = []
    for left, right, near, far in rectangles:
        i = len(verts)
        verts.extend(
            [
                (x / 210 - 0.5, 0.5 - y / 160, z)
                for x in (left, right)
                for y in (far, near)
                for z in (-0.5, 0.5)
            ]
        )
        faces.extend(
            [
                tuple(i + j for j in face)
                for face in (
                    (0, 1, 3, 2),
                    (4, 6, 7, 5),
                    (0, 4, 5, 1),
                    (2, 3, 7, 6),
                    (0, 2, 6, 4),
                    (1, 5, 7, 3),
                )
            ]
        )
    m = obj.material_slots[0].material
    data = bpy.data.meshes.new("S • " + obj.name)
    data.from_pydata(verts, [], faces)
    data.materials.append(m)
    obj.data = data
    obj.material_slots[0].material = m


panels = [(0, 210, 0, 5), (0, 210, 23, 137), (0, 210, 155, 160)]
for left, right, near, far in holes:
    panels.extend([(0, left, near, far), (right, 210, near, far)])
for name in ("Level 20", "Ceiling"):
    cut(s.objects[name], panels)
for o in list(bpy.data.collections["08 • Fly ceiling"].objects):
    x, y = 105 + o.location.x / ft, 80 - o.location.y / ft
    for left, right, near, far in holes:
        if near - 0.1 <= y <= far + 0.1:
            if o.name.startswith("Service rail"):
                cut(o, [(0, left, 0, 160), (right, 210, 0, 160)])
            elif o.name.startswith("Suspended LED") and left - 4.5 < x < right + 4.5:
                o.hide_render = o.hide_viewport = True


def build_stair(name, x, y, sign):
    global room
    room = group("Stair " + name)
    door(x, y, sign, "Stair " + name)

    def run(t):
        return y + sign * t

    def rail(dx, t0, t1, h0, h1):
        p = pos(x + dx, run(t0), h0)
        q = pos(x + dx, run(t1), h1)
        v = (p + q) / 2
        a = box(
            "Rail",
            x + dx,
            run((t0 + t1) / 2),
            v.z / ft - (q - p).length / ft / 2,
            0.136,
            0.136,
            (q - p).length / ft,
            amber,
            0.035,
        )
        a.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler()

    for side in (-1, 1):
        box("Stair liner", x + side * 6.33, run(16), -14, 0.16, 18.25, 38, teal)
    box("Shaft wall", x, run(24.95), -14, 12.62, 0.18, 38, felt)
    box("Soffit", x, run(16), 23.95, 12.62, 18, 0.3, iron)
    box("Lower landing wall", x, run(6.88), -14, 12.58, 0.2, 13.5, teal)
    box("Upper landing wall", x, run(6.88), 11.92, 12.58, 0.2, 12, teal)
    for level in (-13.8, 13.8):
        box("Landing", x, run(4), level - 0.32, 12.58, 6, 0.32, "Core")
    for level in (-13.8, 0):
        box("Half landing", x, run(22), level + 6.58, 12.49, 6, 0.32, "Core")
        for dx, up in ((-3.07, True), (3.07, False)):
            for j in range(12):
                t = 7.5 + j if up else 18.5 - j
                z = level + (0.575 * (j + 1)) + (0 if up else 6.9)
                box("Tread", x + dx, run(t), z - 0.68, 6.08, 1, 0.68, "Core", 0.009)
                box(
                    "Nosing",
                    x + dx,
                    run(t + (-0.42 if up else 0.42)),
                    z,
                    6.05,
                    0.145,
                    0.021,
                    amber,
                    0.004,
                )
                if j in (0, 3, 6, 9, 11):
                    for side in (-1, 1):
                        box(
                            "Post",
                            x + dx + side * 2.88,
                            run(t),
                            z,
                            0.1,
                            0.1,
                            3.28,
                            iron,
                        )
            h = level + 3.28 + (0 if up else 6.9)
            for side in (-1, 1):
                rail(
                    dx + side * 2.88,
                    7.5 if up else 18.5,
                    18.5 if up else 7.5,
                    h + 0.575,
                    h + 6.9,
                )
        light("Stair practical", x, run(22.5), level + 17.5, 4, 220, (1, 0.88, 0.75))
        text(
            "Level marker",
            name + "   /   " + ("19–20" if level < 0 else "20–21"),
            x,
            run(24.83),
            level + 10.42,
            1.4,
            0 if sign < 0 else pi,
        )
    # Guard the outside edges and the far end at floor level.
    for dx in (-6.42, 6.42):
        box("Side screen", x + dx, run(16), 0, 0.16, 18, 11.5, teal)
    box("End wall", x, run(25.23), 0, 13, 0.15, 11.5, felt)
    box("Landing stripe", x, run(6.79), 0.005, 12.38, 0.17, 0.018, amber)
    light("Landing", x, run(4.5), 10.55, 5.4, 191, (1, 0.9, 0.77))
    text(
        "Storey",
        name + " 20",
        x - 5.2,
        run(0.27),
        5.13,
        1.65,
        pi if sign < 0 else 0,
        teal,
    )


build_stair("A", 99, 30, -1)
build_stair("B", 142, 130, 1)

# Keep the gallery tracking line clear of the two potted plants from M.
for plant in bpy.data.collections["M • Common areas"].objects:
    if plant.name.startswith("MOVE • Common plant") and plant.location.x > pos(65, 0).x:
        plant.location = pos(74, 117 if 80 - plant.location.y / ft > 110 else 103)
        plant.scale = (0.78,) * 3


def plan(n, x, y, width, z=6.42):
    a = shot(n, (x, y, 105), (x, y, 0), 32)
    a.data.type = "ORTHO"
    a.data.ortho_scale = width * ft
    a.data.clip_start = (105 - z) * ft
    return a


meet = shot("120_Meeting", (86.92, 26.55, 5.12), (79.54, 13, 3.93), 28)
reply = shot("121_Consult", (80.5, 6.17, 4.55), (80.5, 16.2, 3.65), 29)
records = shot("122_Records", (78, 87.84, 5.13), (94, 87.5, 3.67), 22)
printroom = shot("123_Print", (78.7, 71.38, 5.17), (91.1, 67.1, 3.52), 24)
supply = shot("124_Supply", (118, 27.3, 5.3), (116.34, 11.9, 3.94), 23)
utility = shot("125_Utility", (165, 154.8, 5.25), (160, 136.9, 3.53), 25)
it = shot("126_IT", (106.6, 44.26, 5.15), (117.1, 55.68, 4.25), 25)
air = shot("127_Plant", (118, 54.44, 5.4), (130, 49, 4.4), 24)
wc = shot("128_North", (91.94, 54.5, 5.22), (86, 42.7, 3.93), 23)
wc2 = shot("129_South", (86.7, 102, 5.2), (94.7, 110, 4.01), 22)
up = shot("130_StairA", (98.45, 28.39, 5.49), (98, 14, 4.2), 22)
down = shot("131_StairB", (138.93, 144, 9.3), (141.8, 132.24, 3.21), 23)
car = shot("132_Car", (118.7, 74.29, 5.1), (117.8, 64.4, 4.05), 23)
lobby = shot("133_Bank", (131.3, 81.6, 5.19), (112, 78.9, 4.19), 22)
freight = shot("134_Freight", (116.9, 119.12, 5.23), (118, 104, 4.25), 23)
loading = shot("135_Loading", (119.3, 100.31, 5.01), (118, 116, 4.36), 22)
whole = plan("136_Level", 105, 80, 292)
core = plan("137_Core", 105, 80, 150)
inside = shot("138_Inside", (115.02, 64.43, 5.16), (118.3, 71, 4.47), 21)
corridor = shot("139_Gallery", (71, 115, 5.27), (73, 56, 4.37), 35)
s.camera = meet
cast.hide_render = cast.hide_viewport = True
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-S.blend"))
s.render.use_persistent_data = True
s.cycles.samples = 8
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam in (
    up,
    down,
    car,
    inside,
    freight,
    meet,
    core,
    wc,
    wc2,
    it,
    records,
    supply,
    utility,
    printroom,
    air,
    reply,
    lobby,
    loading,
    corridor,
    whole,
):
    if args and cam.name.split("_")[0] not in args:
        continue
    s.camera = cam
    cast.hide_render = cast.hide_viewport = cam in (whole, core)
    for i, a in enumerate(lifts):
        a["Open"] = float(
            (i == 1 and cam in (lobby, inside, car, core))
            or (i == 6 and cam in (freight, loading, core))
        )
        a.update_tag()
    for a in (meeting, service):
        a["Open"] = float(cam in (core, whole, loading))
        a.update_tag()
    s.render.resolution_percentage = 150 if cam == whole else 75 if cam == core else 50
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + ".png"))
    bpy.ops.render.render(write_still=True)
