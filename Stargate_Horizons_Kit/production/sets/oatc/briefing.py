"""R • Operations briefing. Build from Q."""

import sys
from math import pi
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "Q • Kitchen" in bpy.data.collections
    and "R • Presentation" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "R"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("R • " + n)
    s.collection.children.link(c)
    return c


room = group("Presentation")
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
    m = bpy.data.materials.new("R • " + name)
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


# Replace only the 8-seat placeholder meeting in the southeast staff strip.
for o in bpy.data.collections["14 • Visitor and break"].objects:
    if 108 < 105 + o.location.x / ft < 132 and 130 < 80 - o.location.y / ft < 160:
        o.hide_render = o.hide_viewport = True
entry = door(120, 130, 1, "Briefing")
shade = "Blinds • Operations briefing"
s[shade] = 0.0
s.id_properties_ui(shade).update(min=0.0, max=1.0)
for o in bpy.data.collections["02 • South"].objects:
    if o.name.startswith("Blinds") and 108 < 105 + o.location.x / ft < 132:
        o.animation_data.drivers[0].driver.variables[0].targets[
            0
        ].data_path = f'["{shade}"]'
        o.name = shade
felt = finish("Acoustic felt", (0.065, 0.125, 0.15))
carpet = finish("Carpet", (0.095, 0.115, 0.125))
trim = finish("Satin trim", (0.24, 0.305, 0.32))
fabric = finish("Textile", (0.052, 0.092, 0.115))
glow = finish("Cove", (0.95, 0.69, 0.4), 2)
box("Carpet", 120, 145, 0.002, 23.6, 29.45, 0.02, carpet)
# The west wall reads from the corridor side of the room as well as the windows.
box("Acoustic backing", 108.33, 145, 0.03, 0.23, 29.39, 11.33, felt)
for y in (135.8, 155.8):
    for i in range(15):
        box(
            "Walnut fin",
            108.56,
            y - 2.17 + i * 0.31,
            0.11,
            0.19,
            0.128,
            10.91,
            wood,
            0.015,
        )
    box(
        "Reveal",
        108.65,
        y + (2.37 if y < 145 else -2.37),
        0.19,
        0.08,
        0.06,
        10.72,
        glow,
    )
box("Display surround", 108.64, 145.8, 3.32, 0.29, 12.56, 7.15, ink, 0.075)
src = s.objects["INSERT • Conference"]
display = obj("INSERT • Operations", pos(108.795, 145.8, 6.895), data=src.data.copy())
display.rotation_euler = (pi / 2, 0, pi / 2)
display.scale = src.scale * 1.52
feed = src.data.materials[0].copy()
feed.name = "R • Operations feed"
display.data.materials[0] = feed
box("Camera bar", 108.82, 145.8, 10.49, 0.23, 1.65, 0.22, iron)
box("Low console", 109.18, 145.8, 0.21, 1.52, 13.7, 2.1, wood, 0.045)
box("Recess", 109.18, 145.8, 0.025, 1.23, 13.43, 0.19, ink)
for i in range(6):
    y = 140.15 + 2.26 * i
    box("Console face", 109.98, y, 0.28, 0.088, 2.23, 1.96, wood)
    box("Tab", 110.05, y, 2, 0.07, 0.6, 0.05, brass)
for y in [139, 146, 153]:
    light("Speaker wash", 111.8, y, 10.68, 5, 78, (1, 0.855, 0.7))
# Off-axis movable cart keeps the speaker free to walk the center aisle.
cart = unit("MOVE • Presenter cart", 111.9, 152.54, 0, -0.19)
part(cart, "Top", 0, 0, 3.28, 1.98, 3.48, 0.15, wood, 0.055)
part(cart, "Post", 0, 0, 0.29, 0.49, 1.13, 3, iron)
part(cart, "Plinth", 0, 0, 0.17, 1.68, 2.94, 0.13, iron)
for dx in (-0.65, 0.65):
    for dy in (-1.3, 1.3):
        part(cart, "Caster", dx, dy, 0.025, 0.21, 0.19, 0.152, ink, 0.051)
part(cart, "Control pad", 0, 0.64, 3.43, 0.77, 1.33, 0.053, ink)
part(cart, "Cue screen", 0, 0.64, 3.485, 0.68, 1.22, 0.011, navy, 0)
part(cart, "Remote", 0, -0.72, 3.43, 0.5, 0.16, 0.083, iron)
# Rear write-up wall with independently removable case cards.
for i in range(9):
    y = 133.2 + i * 2.93
    box("Rear baffle", 131.66, y, 1.12, 0.19, 2.85, 8.82, felt, 0.05)
for y in (140.4, 151.2):
    box("Frame", 131.5, y, 3.12, 0.18, 10.5, 4.7, trim)
    box("Magnetic surface", 131.38, y, 3.18, 0.08, 10.36, 4.56, "Stone")
    box("Tray", 131.16, y, 3.12, 0.49, 7.5, 0.08, iron)
    for j in range(3):
        box(
            "Marker",
            131.12,
            y - 3 + j * 0.75,
            3.205,
            0.077,
            0.6,
            0.076,
            (navy, iron, "Cognac leather")[j],
        )
for j in range(5):
    a = unit("PROP • Briefing card", 131.31, 136.65 + 1.72 * j, 5.24 + (j % 2) * 0.18)
    part(a, "Print", 0, 0, 0, 0.022, 1.37, 1.8, "Paper")
    part(a, "Image", -0.016, 0, 0.64, 0.015, 1.24, 0.92, (navy, trim, carpet)[j % 3])
    part(a, "Magnet", -0.035, 0, 1.65, 0.085, 0.16, 0.12, brass)
# Two banks, paired writing tables. Positive local Y faces west after a quarter turn.
room = group("Seating")
people = [
    o.name[7:]
    for o in s.objects
    if o.name.startswith(("CAST • North ", "CAST • Support ", "CAST • South "))
]
assert len(people) >= 32


def dressing(table, *args):
    prop = fixture(*args)
    prop.parent = table
    prop.location -= table.location
    return prop


marks = []
for row in range(4):
    x = 116.95 + row * 3.76
    offset = 0.42 if row % 2 else -0.42
    for bank in range(2):
        for pair in range(2):
            y = 136.775 + bank * 13.55 + pair * 4.5 + offset * (1 if bank == 0 else -1)
            code = f"{'ABCD'[row]}{bank * 2 + pair + 1}"
            a = unit("MOVE • Briefing table " + code, x - 1.5, y)
            part(a, "Top", 0, 0, 2.38, 1.42, 4.46, 0.13, "Ash", 0.04)
            part(a, "Cable tray", -0.59, 0, 1.68, 0.09, 4.23, 0.69, felt)
            for side in (-1, 1):
                dy = side * 2.04
                part(a, "Foot", 0, dy, 0.032, 1.27, 0.12, 0.1, iron)
                part(a, "Trestle", -0.21, dy, 0.126, 0.14, 0.12, 2.26, iron)
                v = y + side * 1.125
                seat = unit("MOVE • Seat " + code + ("L" if side < 0 else "R"), x, v)
                for dx in (-0.61, 0.61):
                    for sy in (-0.63, 0.63):
                        part(seat, "Tube", dx, sy, 0.04, 0.085, 0.089, 1.51, iron)
                part(seat, "Cushion", 0, 0, 1.35, 1.63, 1.77, 0.238, fabric, 0.09)
                part(seat, "Mesh back", 0.74, 0, 1.49, 0.15, 1.73, 1.72, fabric, 0.072)
                part(seat, "Chair rail", 0.82, 0, 2.88, 0.085, 1.64, 0.083, trim)
                idx = len(marks)
                marks.append(mark(f"Audience {idx + 1:02}", people[idx], x, v, pi / 2))
                if idx % 3 != 1:
                    dressing(
                        a,
                        "PROP • Notes",
                        "PROP • Brief 1",
                        x - 1.48,
                        v,
                        pi / 2 + 0.045 * (idx % 5 - 2),
                        2.51,
                    ).scale = (0.87,) * 3
                if idx % 4 == 1:
                    dressing(
                        a, "PROP • Coffee", "PROP • Cup 1", x - 1.69, v + 0.64, 0, 2.51
                    )
presenter = mark("Presenter", "Floor 1", 111.95, 141.12, -pi / 2 - 0.25)
late = mark("Arrival", "Floor 3", 119.84, 131.58, -pi + 0.34)
wide = shot("112_Briefing", (130.64, 145.8, 5.48), (109, 145.8, 5.06), 22)
speaker = shot("113_Speaker", (119.22, 145.55, 4.46), (111.7, 141.46, 4.69), 44)
reverse = shot("114_Audience", (109.21, 145.85, 5.42), (123, 145.8, 4.02), 18)
window = shot("115_Windows", (111.25, 133, 5.65), (120, 148, 3.94), 25)
rear = shot("116_Seated", (127.77, 148.78, 4.25), (109, 145.8, 6.18), 33)
arrival = shot("117_Late", (114.6, 143.83, 5.2), (120, 131.78, 4.24), 38)
plan = shot("118_Plan", (120, 145, 90), (120, 145, 0), 32)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 55.4 * ft
plan.data.clip_start = 83.24 * ft
reaction = shot("119_Reaction", (111.42, 143.54, 4.48), (116.85, 140.94, 3.73), 39)
s.camera = wide
cast.hide_render = cast.hide_viewport = True
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-R.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 10
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam, variant in [
    (rear, ""),
    (reaction, ""),
    (wide, ""),
    (reverse, ""),
    (arrival, ""),
    (speaker, ""),
    (window, ""),
    (window, "-shaded"),
    (plan, ""),
    (wide, "-empty"),
]:
    if args and cam.name.split("_")[0] not in args:
        continue
    s.camera = cam
    cast.hide_render = cast.hide_viewport = cam == plan or variant == "-empty"
    for o in late.children_recursive:
        o.hide_render = cam != arrival
    for o in marks[28].children_recursive:
        o.hide_render = cam == rear
    s[shade] = float(variant == "-shaded")
    s.update_tag()
    entry["Open"] = float(cam in (arrival, plan))
    entry.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + variant + ".png"))
    bpy.ops.render.render(write_still=True)
