"""N: convert the western small meeting room on floor 20. Start from M."""

from math import cos, pi, sin
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "M • Day shift" in bpy.data.collections
    and "N • Counsel" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "N"
out.mkdir(exist_ok=True)
ft = 0.3048
rng = Random(460)


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("N • " + n)
    s.collection.children.link(c)
    return c


room = group("Counsel")
cast = group("Desk marks")
cams = group("Coverage")


def obj(name, loc, parent=None, data=None, col=room):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.location = loc
    if data is None:
        o.empty_display_size = 0.12
    return o


def copy_tree(src, dst, col):
    for ch in src.children:
        o = ch.copy()
        col.objects.link(o)
        o.parent = dst
        copy_tree(ch, o, col)


def fixture(name, source, x, y, angle=0, z=0, col=room):
    root = obj(name, pos(x, y, z), col=col)
    root.rotation_euler.z = angle
    copy_tree(s.objects[source], root, col)
    return root


wood = "K • Oiled walnut"
steel = "Powder coat"
dark = "Charcoal polymer"
brass = "Brushed brass"


def shape(n, p, vs, fs, m, parent, r):
    data = bpy.data.meshes.new(n)
    data.from_pydata([Vector(v) * ft for v in vs], [], fs)
    data.materials.append(bpy.data.materials[m])
    o = obj(n, p, data=data, parent=parent)
    if r:
        b = o.modifiers.new("Edge", "BEVEL")
        b.width = r * ft
        b.segments = 3
        b.harden_normals = True
    return o


def box(n, x, y, z, w, d, h, m, r=0.012, parent=None):
    vs = [
        (i * w / 2, j * d / 2, k * h / 2)
        for i in (-1, 1)
        for j in (-1, 1)
        for k in (-1, 1)
    ]
    fs = [
        (0, 1, 3, 2),
        (4, 6, 7, 5),
        (0, 4, 5, 1),
        (2, 3, 7, 6),
        (0, 2, 6, 4),
        (1, 5, 7, 3),
    ]
    return shape(
        n,
        pos(x, y, z + h / 2) if parent is None else Vector((x, -y, z + h / 2)) * ft,
        vs,
        fs,
        m,
        parent,
        r,
    )


def disk(parent, r, z, h, m):
    n = 64
    vs = [
        (r * cos(i * 2 * pi / n), r * sin(i * 2 * pi / n), level)
        for level in (0, h)
        for i in range(n)
    ]
    fs = [tuple(reversed(range(n))), tuple(range(n, n * 2))] + [
        (i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)
    ]
    return shape("Round table", Vector((0, 0, z * ft)), vs, fs, m, parent, 0.024)


# Preserve all adjacent furniture, including the other six-place meeting room.
old = [
    o
    for o in bpy.data.collections["12 • Leadership"].objects
    if 52 < 105 + o.location.x / ft < 71 and 0 < 80 - o.location.y / ft < 30
]
assert len(old) == 27
for o in old:
    o.hide_render = o.hide_viewport = True
# The last exterior blind crosses the partition at 71 ft. Split its fabric there.
s["Blinds • Counsel"] = 0.0
s.id_properties_ui("Blinds • Counsel").update(min=0, max=1)
for o in list(s.objects):
    if not o.name.startswith("Blinds • Meetings"):
        continue
    x = 105 + o.location.x / ft
    if x > 71:
        continue
    if abs(x - 69) < 0.01:
        tail = o.copy()
        o.users_collection[0].objects.link(tail)
        tail.location.x = pos(71.5, 0).x
        tail.scale.x = ft
        o.location.x = pos(68.5, 0).x
        o.scale.x = 5 * ft
    o.name = "Blinds • Counsel"
    o.animation_data.drivers[0].driver.variables[0].targets[
        0
    ].data_path = '["Blinds • Counsel"]'
# Door swings into the office and clears the consultation area.
door = obj("OPEN • Counsel", pos(66.86, 30))
door["Open"] = 0.0
door.id_properties_ui("Open").update(min=0, max=1)
drv = door.driver_add("rotation_euler", 2).driver
v = drv.variables.new()
v.name = "swing"
v.targets[0].id = door
v.targets[0].data_path = '["Open"]'
drv.expression = "-1.5707963*swing"
box("Solid leaf", -1.86, 0, 0.04, 3.72, 0.165, 7.92, wood, 0.02, door)
for i in (-1, 1):
    box("Plate", -3.38, 0.099 * i, 3, 0.2, 0.05, 0.52, steel, 0.01, door)
    box("Hub", -3.38, 0.16 * i, 3.18, 0.095, 0.15, 0.095, "Chrome", 0.01, door)
    box("Lever", -3.17, 0.24 * i, 3.19, 0.48, 0.065, 0.065, "Chrome", 0.018, door)
box("Nameplate", 61.12, 30.235, 4.68, 2.58, 0.07, 0.58, "Navy")
face = bpy.data.curves.new("Counsel sign", "FONT")
face.body = "FBI   /   LEGAL COUNSEL"
face.align_x = face.align_y = "CENTER"
face.size = 0.184 * ft
face.materials.append(bpy.data.materials["Paper"])
obj("Office title", pos(61.12, 30.277, 4.97), data=face).rotation_euler.x = pi / 2
# Standard support desk with the screen offset to the side.
desk = fixture("MOVE • Counsel desk", "DESK • North 02", 62.75, 9.8, pi)
for o in desk.children:
    if o.name.startswith("Monitor"):
        o.location.x = -2.32 * ft
        o.rotation_euler.z = 0.54
        panel = next(p for p in o.children if p.name.startswith("Screen"))
        panel.data = panel.data.copy()
        panel.data.materials[0] = bpy.data.materials["Print • notes"]
    if o.name.startswith("Top"):
        o.data = o.data.copy()
        o.data.materials[0] = bpy.data.materials[wood]
box("Modesty panel", 0, 0.99, 0.81, 6.32, 0.085, 1.46, wood, 0.012, desk)
fixture("MOVE • Counsel chair", "MOVE • Chair • Owen", 62.75, 7.24, pi)
for i, x in enumerate([61.14, 64.36]):
    fixture(
        "MOVE • Guest " + str(i + 1),
        "MOVE • Conference South",
        x,
        13.19,
        (-1 if i == 0 else 1) * 0.15,
    )
for name, x, y, a in [
    ("Counsel", 62.75, 7.24, pi),
    ("Visitor A", 61.14, 13.19, -0.15),
    ("Visitor B", 64.36, 13.19, 0.15),
]:
    fixture(
        "MARK • " + name,
        "MARK • Whitaker" if name == "Counsel" else "MARK • Barrett",
        x,
        y,
        a,
        col=cast,
    )
# Built-in files and working library.
for j in range(4):
    y = 6.5 + 3.6 * j
    box("Carcass", 52.96, y, 0.1, 1.65, 3.59, 2.61, wood)
    for k in range(3):
        box("Drawer", 53.81, y, 0.18 + 0.82 * k, 0.083, 3.46, 0.775, steel)
        box("Pull", 53.88, y, 0.71 + 0.82 * k, 0.065, 0.9, 0.063, brass)
    box("Counter", 53.02, y, 2.71, 1.84, 3.6, 0.12, wood)
    if j == 3:
        continue
    box("Backing", 52.21, y, 2.83, 0.14, 3.6, 4.6, wood)
    for edge in (-1, 1):
        box("Upright", 52.89, y + edge * 1.76, 2.83, 1.36, 0.085, 4.58, wood)
    for level in range(3):
        z = 2.84 + 1.49 * level
        box("Shelf", 52.89, y, z + 1.39, 1.36, 3.5, 0.1, wood)
        tint = rng.choice(["Navy", "Walnut", "Graphite", "Cognac leather"])
        for k in range(rng.randint(7, 12)):
            yy = y - 1.53 + 0.269 * k
            h = rng.uniform(1, 1.23)
            box("Reference", 53.02, yy, z, 0.91, 0.252, h, tint, 0.015)
            for dz in (0.09, h - 0.13):
                box("Foil", 53.481, yy, z + dz, 0.016, 0.224, 0.025, brass, 0)
            box(
                "Volume label", 53.481, yy, z + h - 0.43, 0.017, 0.18, 0.164, "Kraft", 0
            )
# North-window credenza and warm practical.
box("Credenza", 62.4, 2.17, 0.14, 9.7, 1.62, 2.22, wood, 0.04)
for j in range(5):
    x = 58.52 + 1.94 * j
    box("Cabinet", x, 3, 0.21, 1.89, 0.075, 2.05, wood)
    box("Handle", x, 3.08, 1.99, 0.54, 0.065, 0.051, brass)
fixture("MOVE • Counsel lamp", "MOVE • Tripod", 55.85, 3.45)
fixture("MOVE • Window plant", "MOVE • Sofa plant", 68.61, 3.64)
fixture("MOVE • Library plant", "MOVE • Sofa plant", 53.05, 17.35, z=2.84).scale = (
    0.34,
) * 3
# Small working table, no assigned head.
table = obj("MOVE • Consultation table", pos(58.5, 22.8))
disk(table, 1.34, 0.03, 0.12, steel)
disk(table, 0.31, 0.145, 2.28, steel)
disk(table, 2.21, 2.39, 0.15, wood)
for j, a in enumerate((0, 2 * pi / 3, 4 * pi / 3)):
    fixture(
        "MOVE • Consultation " + str(j + 1),
        "MOVE • Conference South",
        58.5 + 3.57 * sin(a),
        22.8 + 3.57 * cos(a),
        a,
    )
for j, (x, y, a) in enumerate([(-0.86, -0.27, -2.1), (0.31, 1.12, 0.08)]):
    f = fixture("PROP • Legal brief " + str(j + 1), "PROP • Brief 1", 0, 0, a)
    f.parent = table
    f.location = Vector((x, -y, 2.54)) * ft
# Work surface along the opposite wall.
box("Files", 69.81, 16.1, 0.1, 1.8, 8, 2.8, steel, 0.045)
box("Oak cap", 69.81, 16.1, 2.9, 1.87, 8.1, 0.13, wood)
for j in range(4):
    y = 13.1 + j * 2
    box("Front", 68.88, y, 0.18, 0.08, 1.94, 2.59, steel)
    box("Pull", 68.8, y, 2.43, 0.08, 0.55, 0.08, brass)
for j in range(2):
    y = 14.4 + 1.65 * j
    box("Records carton", 69.72, y, 3.03, 1.33, 1.44, 1.01, "Kraft")
    box("Lid", 69.72, y, 4.04, 1.37, 1.5, 0.13, "Kraft")
    box("Label", 69.04, y, 3.41, 0.022, 0.64, 0.29, "Paper")


def shot(label, eye, aim, lens):
    d = bpy.data.cameras.new(label)
    d.clip_end = 170000
    d.lens = lens
    c = obj(label, pos(*eye), data=d, col=cams)
    c.rotation_euler = (pos(*aim) - c.location).to_track_quat("-Z", "Y").to_euler()
    return c


wide = shot("72_Office", (66.18, 26, 5.25), (60, 10.5, 3.6), 24)
deskcam = shot("73_Counsel", (58, 16.9, 4.36), (62.55, 7.5, 3.98), 38)
reverse = shot("74_Clients", (60.45, 5.05, 4.35), (62.72, 13.2, 4.04), 31)
consult = shot("75_Consult", (68, 25.91, 4.84), (57.5, 21.4, 3.25), 30)
entry = shot("76_Door", (63.5, 36.8, 5.02), (63.4, 29, 4.63), 30)
plan = shot("77_Plan", (61.5, 15, 80), (61.5, 15, 0), 35)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 58 * ft
plan.data.clip_start = 72 * ft
s.camera = wide
cast.hide_render = cast.hide_viewport = True
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-N.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 9
for cam, people, opened, shaded in [
    (wide, 0, 0, 0),
    (deskcam, 1, 0, 0),
    (reverse, 1, 0, 0),
    (consult, 0, 0, 0),
    (plan, 0, 0, 0),
    (entry, 0, 0, 0),
    (entry, 0, 1, 0),
    (wide, 0, 0, 1),
]:
    s.camera = cam
    cast.hide_render = cast.hide_viewport = not people
    door["Open"] = float(opened)
    s["Blinds • Counsel"] = float(shaded)
    door.update_tag()
    s.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(
        out / (cam.name + ("-open" if opened else "-shaded" if shaded else "") + ".png")
    )
    bpy.ops.render.render(write_still=True)
