"""Q • Staff kitchen and break room. Build from P."""

import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "P • Evidence" in bpy.data.collections and "Q • Kitchen" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "Q"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("Q • " + n)
    s.collection.children.link(c)
    return c


room = group("Kitchen")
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
    m = bpy.data.materials.new("Q • " + name)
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


for o in bpy.data.collections["14 • Visitor and break"].objects:
    if 170 < 105 + o.location.x / ft and 130 < 80 - o.location.y / ft:
        o.hide_render = o.hide_viewport = True
entry = door(190, 130, 1, "Break room")
sage = finish("Spruce", (0.075, 0.175, 0.153))
rust = finish("Cinnamon", (0.48, 0.165, 0.068))
ochre = finish("Mustard", (0.79, 0.39, 0.09))
canvas = finish("Oatmeal", (0.66, 0.555, 0.404))
milk = finish("Milk glass", (0.98, 0.83, 0.62), 1.8)
tile = finish("Glazed clay", (0.39, 0.48, 0.425))
slate = finish("Slate", (0.128, 0.14, 0.135))
steel = "Brushed steel"
oak = "Ash"
stone = "Stone"
box("Resilient floor", 190, 145, 0, 39.55, 29.58, 0.022, slate)


def revolve(parent, n, x, y, z, profile, m):
    verts = []
    faces = []
    for k, (r, h) in enumerate(profile):
        for j in range(32):
            a = 2 * pi * j / 32
            verts.append((r * cos(a) * ft, r * sin(a) * ft, h * ft))
            if k:
                i = 32 * k + j
                b = 32 * k + (j + 1) % 32
                faces.append((i - 32, b - 32, b, i))
    faces.extend(
        [tuple(reversed(range(32))), tuple(range(len(verts) - 32, len(verts)))]
    )
    data = bpy.data.meshes.new(n)
    data.from_pydata(verts, [], faces)
    data.materials.append(bpy.data.materials[m])
    for p in list(data.polygons)[:-2]:
        p.use_smooth = True
    return obj(n, Vector((x, -y, z)) * ft, parent, data)


def pendant(x, y):
    a = unit("Pendant", x, y, 7.35)
    revolve(a, "Cable", 0, 0, 0.9, [(0.025, 0), (0.025, 3.25)], ink)
    revolve(
        a,
        "Spun shade",
        0,
        0,
        0,
        [
            (0.88, 0),
            (0.88, 0.08),
            (0.41, 0.68),
            (0.24, 0.76),
            (0.14, 0.76),
            (0.14, 0.96),
        ],
        sage,
    )
    revolve(a, "Opal diffuser", 0, 0, -0.04, [(0.81, 0), (0.81, 0.04)], milk)
    light("Warm pool", x, y, 7.24, 2, 74, (1, 0.71, 0.44))


def mug(x, y, z, m=canvas, yaw=0):
    a = unit("PROP • Mug", x, y, z, yaw)
    revolve(
        a,
        "Stoneware",
        0,
        0,
        0,
        [(0.135, 0), (0.16, 0.04), (0.166, 0.36), (0.146, 0.36), (0.146, 0.315)],
        m,
    )
    revolve(a, "Coffee", 0, 0, 0.315, [(0.144, 0), (0.144, 0.003)], wood)
    for h in (0.075, 0.264):
        part(a, "Handle", 0.216, 0, h, 0.155, 0.06, 0.053, m, 0.024)
    part(a, "Grip", 0.28, 0, 0.078, 0.055, 0.06, 0.235, m, 0.025)


def lunch(x, y, z, yaw, m):
    a = unit("PROP • Lunch", x, y, z, yaw)
    part(a, "Container", 0, 0, 0, 0.79, 0.56, 0.255, canvas, 0.065)
    part(a, "Snap lid", 0, 0, 0.25, 0.81, 0.58, 0.069, m, 0.033)
    part(a, "Napkin", 0, 0.49, 0, 0.73, 0.27, 0.02, "Paper")
    part(a, "Utensil", 0, 0.49, 0.022, 0.58, 0.062, 0.03, steel)


# West wall. Keep the two coffee dispensers accessible from either end of the island.
box("Toe kick", 171.59, 145, 0.028, 2.33, 23.96, 0.3, ink)
box("Base units", 171.64, 145, 0.32, 2.68, 24, 2.54, sage)
for j in range(12):
    y = 134 + 2 * j
    box("Panel", 173.02, y, 0.34, 0.1, 1.96, 2.47, sage, 0.035)
    box("Pull", 173.13, y, 2.55, 0.11, 0.9, 0.07, brass)
    box("Glazed backsplash", 170.28, y, 3, 0.09, 1.98, 2.44, tile)
    box("Upper", 171, y, 5.42, 1.52, 1.98, 2.92, oak, 0.025)
    box("Finger pull", 171.78, y, 5.57, 0.06, 0.68, 0.059, iron)
    box("Work light", 171.54, y, 5.37, 0.29, 1.96, 0.055, milk)
for y, d in [(138, 10), (152, 10)]:
    box("Quartz", 171.78, y, 2.84, 2.99, d, 0.18, stone, 0.03)
for x, w in [(170.685, 0.8), (173.025, 0.51)]:
    box("Sink edge", x, 145, 2.84, w, 4, 0.18, stone)
box("Basin", 171.93, 145, 2.837, 1.7, 4, 0.025, steel)
box("Tap", 170.88, 145, 3.02, 0.11, 0.11, 1.24, steel)
box("Spout", 171.34, 145, 4.17, 1, 0.11, 0.1, steel)
box("Nozzle", 171.8, 145, 3.93, 0.12, 0.12, 0.26, steel)
for y in (134.55, 137.45):
    box("Microwave", 171.97, y, 3.02, 1.85, 2.61, 1.48, steel, 0.065)
    box("Door glass", 172.93, y - 0.21, 3.16, 0.08, 1.89, 1.2, ink)
    box("Keypad", 172.93, y + 1, 3.17, 0.081, 0.4, 1.15, iron)
    box("Display", 172.98, y + 1, 4.05, 0.04, 0.33, 0.18, milk)
for y in (139.82, 142):
    a = unit("MOVE • Brewer", 172, y, 3.02)
    part(a, "Body", 0, 0, 0, 1.2, 1.64, 1.94, ink, 0.085)
    part(a, "Header", 0.63, 0, 1.02, 0.8, 1.64, 0.91, iron, 0.06)
    part(a, "Touch panel", 1.046, 0, 1.29, 0.038, 0.98, 0.44, navy)
    part(a, "Readout", 1.07, 0, 1.48, 0.016, 0.54, 0.06, milk)
    part(a, "Head", 0.78, 0, 0.82, 0.4, 0.54, 0.22, steel)
    part(a, "Drip pan", 0.78, 0, 0, 0.62, 1.63, 0.085, steel)
    mug(172.8, y, 3.105, ochre if y == 142 else canvas, pi / 2)
for j in range(4):
    mug(172.13, 148 + j * 0.68, 3.02, (sage, canvas, rust, navy)[j], 0.75)
for y in (137, 145, 153):
    light("Counter wash", 172.36, y, 5.31, 2.5, 32, (1, 0.8, 0.59))
fixture("MOVE • Herb pot", "MOVE • Sofa plant", 171.98, 155, 0, 3.02).scale = (
    0.35,
) * 3
for x in (175.85, 179.67):
    box("Fridge", x, 132.07, 0.06, 3.72, 3.29, 7.2, iron, 0.08)
    for dx in (-0.911, 0.911):
        box("Fridge door", x + dx, 133.8, 2.06, 1.789, 0.24, 5.16, steel, 0.054)
        box("Grip", x + 0.21 * dx, 133.99, 2.46, 0.08, 0.17, 3.16, ink)
    box("Freezer", x, 133.81, 0.18, 3.62, 0.25, 1.82, steel, 0.05)
    box("Freezer pull", x, 134.02, 1.65, 2.89, 0.16, 0.09, ink)
for j, (x, z) in enumerate([(174.9, 5.34), (176.8, 4.39), (178.75, 5.15)]):
    box("Notice", x, 133.944, z, 0.86, 0.026, 1.07, "Paper")
    box("Magnet", x, 133.98, z + 0.98, 0.26, 0.063, 0.13, rust)
    for k in range(4):
        box("Line", x, 133.965, z + 0.34 + 0.12 * k, 0.59, 0.01, 0.024, slate)
# Island with a clear service side facing the brewers.
island = unit("MOVE • Coffee island", 181, 142)
part(island, "Foot", -0.45, 0, 0.03, 2.26, 7.25, 0.26, ink)
part(island, "Joinery", -0.45, 0, 0.28, 2.49, 7.67, 2.73, sage)
part(island, "Butcher block", 0, 0, 3, 3.88, 8, 0.24, oak, 0.06)
for dy in (-3.75, 3.75):
    part(island, "End panel", 0, dy, 0.04, 3.83, 0.18, 2.97, oak)
for y in (140, 144):
    pendant(181, y)
mug(180.19, 140.42, 3.24, rust)
mug(182.25, 143.75, 3.24, sage)
bowl = unit("PROP • Fruit", 181, 139.15, 3.24)
revolve(
    bowl, "Bowl", 0, 0, 0, [(0.32, 0), (0.64, 0.37), (0.61, 0.4), (0.21, 0.19)], canvas
)
for i in range(5):
    revolve(
        bowl,
        "Citrus",
        0.32 * sin(i * 1.257),
        0.32 * cos(i * 1.257),
        0.21,
        [(0.055, 0), (0.17, 0.09), (0.185, 0.21), (0.12, 0.34), (0.04, 0.36)],
        ochre if i % 2 else rust,
    )


def chair(x, y, yaw, high=False):
    a = unit("MOVE • Counter stool" if high else "MOVE • Dining chair", x, y, 0, yaw)
    z = 2.09 if high else 1.45
    for dx in (-0.61, 0.61):
        for dy in (-0.58, 0.58):
            part(a, "Leg", dx, dy, 0.03, 0.11, 0.11, z, iron)
        part(a, "Back support", dx, 0.67, z, 0.11, 0.11, 1.05, iron)
    if high:
        part(a, "Foot rail", 0, -0.58, 0.73, 1.33, 0.09, 0.085, steel)
    part(a, "Seat", 0, 0, z, 1.66, 1.56, 0.18, oak, 0.08)
    part(a, "Bentwood back", 0, 0.71, z + 0.75, 1.63, 0.17, 0.73, oak, 0.077)


for y in (139.5, 142, 144.5):
    chair(184.07, y, pi / 2, True)
mark("Coffee", "Floor 1", 178.22, 140.67, -2.33)
mark("Passing", "Floor 4", 184.13, 146.74, 0.78)
room = group("Lunch")


def table(name, x, y, w, d):
    a = unit("MOVE • " + name, x, y)
    part(a, "Top", 0, 0, 2.34, w, d, 0.17, wood, 0.063)
    for dx in [-w * 0.33, w * 0.33] if w > 6 else [0]:
        part(a, "Base", dx, 0, 0.027, 2.23, 2.36, 0.105, iron)
        part(a, "Post", dx, 0, 0.13, 0.41, 0.43, 2.22, iron)


table("Team table", 184, 153, 11.4, 3.6)
for side in (-1, 1):
    for x in (179.8, 182.6, 185.4, 188.2):
        chair(x, 153 + side * 2.84, 0 if side > 0 else pi)
for x in (181.3, 186.7):
    pendant(x, 153)
mark("Lunch A", "Support 02", 182.6, 155.84, 0)
mark("Lunch B", "Support 04", 182.6, 150.16, pi)
lunch(182.5, 154, 2.51, 0.13, navy)
lunch(182.62, 152, 2.51, pi - 0.13, rust)
mug(183.57, 154.1, 2.51, canvas)
mug(181.52, 151.68, 2.51, sage)
table("Four top", 200, 153, 5.65, 3.6)
for side in (-1, 1):
    for x in (198.6, 201.4):
        chair(x, 153 + side * 2.84, 0 if side > 0 else pi)
pendant(200, 153)
for x, y in [(175.1, 157.1), (206.85, 156.64), (207.29, 144.2)]:
    fixture("MOVE • Break plant", "MOVE • Sofa plant", x, y)
room = group("Booth")
table("Booth", 201.2, 136.56, 3.4, 5.98)
pendant(201.2, 136.56)
for sign in (-1, 1):
    x = 201.2 + sign * 3.03
    box("Booth base", x, 136.56, 0.03, 2.46, 6.72, 1.13, wood, 0.054)
    box("Upholstery", x, 136.56, 1.15, 2.48, 6.74, 0.5, rust, 0.14)
    box("Booth back", x + sign * 1.1, 136.56, 1.23, 0.45, 6.74, 3.24, rust, 0.14)
    for j in range(10):
        box(
            "Channel",
            x + sign * 0.82,
            133.55 + j * 0.667,
            1.65,
            0.24,
            0.663,
            2.72,
            rust,
            0.095,
        )
    mug(201.2 + sign, 137.43, 2.51, sage if sign == 1 else canvas)
    mark(
        "Booth " + str(sign),
        "North 01" if sign < 0 else "Support 03",
        x,
        137.52,
        sign * pi / 2,
    )
box("Pinboard", 201.2, 130.34, 3.32, 9.6, 0.24, 4.5, wood)
box("Cork", 201.2, 130.48, 3.41, 9.4, 0.07, 4.32, canvas)
for j in range(9):
    x = 197.53 + j % 5 * 1.81
    z = 4 + (j // 5) * 1.73 + 0.12 * sin(j * 3.2)
    box("Flyer", x, 130.54, z, 1.33, 0.023, 1.51, ("Paper", sage, stone, ochre)[j % 4])
    box("Pushpin", x, 130.58, z + 1.4, 0.12, 0.05, 0.11, rust)
    box(
        "Photo",
        x,
        130.56,
        z + 0.54,
        1.04,
        0.016,
        0.67,
        (navy, canvas, rust, tile)[j % 4],
    )
    for k in range(2):
        box("Print", x, 130.56, z + 0.22 + 0.12 * k, 0.92, 0.016, 0.042, iron)

wide = shot("104_Break", (194.6, 132.5, 5.25), (181.6, 146.9, 4), 24)
coffee = shot("105_Coffee", (190, 139.7, 5.18), (181, 144, 4.19), 26)
meal = shot("106_Lunch", (175.9, 153, 4.1), (183, 153, 3.66), 27)
booth = shot("107_Booth", (201, 146, 4.47), (201.2, 136, 3.78), 29)
doorway = shot("108_Entry", (190.61, 128.68, 5.23), (182.6, 152, 4.16), 30)
back = shot("109_Reverse", (192.6, 156.6, 5.26), (190, 132.8, 4.35), 24)
plan = shot("110_Plan", (190, 145, 90), (190, 145, 0), 32)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 57 * ft
plan.data.clip_start = 83.7 * ft
east = shot("111_East", (186, 142.5, 5.2), (202, 144, 3.65), 20)
s.camera = wide
cast.hide_render = cast.hide_viewport = True
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-Q.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 10
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam in [coffee, doorway, wide, east, plan, back, meal, booth]:
    if args and cam.name.split("_")[0] not in args:
        continue
    s.camera = cam
    cast.hide_render = cast.hide_viewport = cam == plan
    entry["Open"] = float(cam in (doorway, plan, back))
    entry.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + ".png"))
    bpy.ops.render.render(write_still=True)
