"""Blender 5 • OATC Revision D. Plan coordinates in feet, scene in metres."""

import json
import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

root = Path(__file__).resolve().parent / "build"
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
option = args[0] if args and args[0] in ("door", "window", "wide") else None
layout = option or "wide"
out = root / "D"
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.render.engine = "CYCLES"
scene.cycles.samples = 6
scene.cycles.max_bounces = 3
scene.cycles.use_denoising = True
scene.cycles.sample_clamp_indirect = 4
scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
scene.render.resolution_percentage = 50
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Denver daylight")
scene.world.use_nodes = True
scene.world.node_tree.nodes.get("Background").inputs[0].default_value = (
    0.68,
    0.84,
    1,
    1,
)
scene.world.node_tree.nodes.get("Background").inputs[1].default_value = 1.8
bpy.context.preferences.filepaths.save_version = 0
groups = {}


def group(name):
    global current
    if name not in groups:
        groups[name] = bpy.data.collections.new(name)
        scene.collection.children.link(groups[name])
    current = groups[name]


def obj(name, data):
    o = bpy.data.objects.new(name, data)
    current.objects.link(o)
    return o


def mat(name, rgb, emit=0):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*rgb, 1)
    bs.inputs["Roughness"].default_value = 0.65
    if emit:
        bs.inputs["Emission Color"].default_value = (*rgb, 1)
        bs.inputs["Emission Strength"].default_value = emit
    return m


white = mat("Plaster", (0.78, 0.755, 0.68))
slate = mat("Core", (0.22, 0.31, 0.33))
black = mat("Graphite", (0.04, 0.062, 0.078))
metal = mat("Aluminium", (0.37, 0.43, 0.46))
oak = mat("Ash", (0.57, 0.32, 0.16))
rug = mat("Carpet", (0.17, 0.22, 0.24))
floor = mat("Stone", (0.44, 0.47, 0.46))
blue = mat("Display", (0.08, 0.23, 0.30), 0.55)
light = mat("Practical", (1, 0.88, 0.71), 5)
amber = mat("Blocking • team", (0.82, 0.31, 0.086))
teal = mat("Blocking • staff", (0.085, 0.37, 0.38))
glass = mat("Clear proxy", (0.85, 0.94, 0.96))
nt = glass.node_tree
tr = nt.nodes.new("ShaderNodeBsdfTransparent")
tr.inputs[0].default_value = (0.91, 0.975, 0.99, 1)
nt.links.new(tr.outputs[0], nt.nodes.get("Material Output").inputs[0])
ft = 0.3048


def pos(x, y, z):
    return Vector(((x - 105) * ft, (80 - y) * ft, z * ft))


def mesh(name, v, f):
    data = bpy.data.meshes.new(name)
    data.from_pydata(v, [], f)
    data.update()
    return data


cube = mesh(
    "Unit block",
    [(x, y, z) for x in (-0.5, 0.5) for y in (-0.5, 0.5) for z in (-0.5, 0.5)],
    [
        (0, 1, 3, 2),
        (4, 6, 7, 5),
        (0, 4, 5, 1),
        (2, 3, 7, 6),
        (0, 2, 6, 4),
        (1, 5, 7, 3),
    ],
)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10)
sphere = bpy.context.object.data
for p in sphere.polygons:
    p.use_smooth = True
bpy.data.objects.remove(bpy.context.object, do_unlink=True)
for data in (cube, sphere):
    data.materials.append(white)


def part(name, location, scale, m, data=cube):
    o = obj(name, data)
    o.location = location
    o.scale = scale
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m
    if m == glass:
        o.display_type = "WIRE"
    return o


def box(name, x, y, z, w, d, h, m=white):
    return part(name, pos(x, y, z + h / 2), (w * ft, d * ft, h * ft), m)


def segment(name, x, y, X, Y, z, h, m, width=0.4):
    return box(
        name,
        (x + X) / 2,
        (y + Y) / 2,
        z,
        abs(X - x) or width,
        abs(Y - y) or width,
        h,
        m,
    )


H = 11.5


def wall(x, y, X, Y, doors=(), m=white, name="Partition"):
    horizontal = y == Y

    def span(a, b, z, h, material, label):
        if b > a:
            if horizontal:
                return segment(label, a, y, b, y, z, h, material)
            return segment(label, x, a, x, b, z, h, material)

    start, end = (x, X) if horizontal else (y, Y)
    for center in doors:
        a, b = center - 2, center + 2
        assert start <= a < b <= end
        span(start, a, 0, H, m, name)
        span(a, b, 8, H - 8, m, "Lintel")
        for edge in [a, b - 0.12]:
            span(edge, edge + 0.12, 0, 8, black, "Jamb")
        start = b
    span(start, end, 0, H, m, name)


group("01 • Shell")
box("Level 20", 105, 80, -0.5, 210, 160, 0.5, floor)
for x, y, w, d in [
    (33, 80, 66, 80),
    (54, 145, 108, 30),
    (45, 15, 90, 30),
    (179, 80, 62, 80),
]:
    box("Carpet", x, y, 0, w, d, 0.018, rug)
for x in (28, 68):
    for y in (44, 71, 114):
        box("Pier", x, y, 0, 2, 2, H)
for x in (0, 210):
    for y in range(0, 161, 20):
        box("Pier", x, y, 0, 2, 2, H)
for y in (0, 160):
    for x in range(30, 210, 30):
        box("Pier", x, y, 0, 2, 2, H)


walnut = mat("Director • walnut", (0.24, 0.098, 0.046))
linen = mat("Roll shade", (0.57, 0.53, 0.43))
felt = mat("Upholstery", (0.08, 0.22, 0.21))
shade_mesh = cube.copy()
for v in shade_mesh.vertices:
    v.co.z -= 0.5


def shade(a, b, u, v, zone, dx, dy, top=H, sill=0):
    key = "Blinds • " + zone
    if key not in scene:
        scene[key] = 0.0
        scene.id_properties_ui(key).update(
            min=0.0, max=1.0, description="0 open / 1 lowered"
        )
    w, d = abs(u - a) or 0.055, abs(v - b) or 0.055
    x, y = (a + u) / 2 + dx, (b + v) / 2 + dy
    box("Cassette • " + zone, x, y, top - 0.54, max(0.35, w), max(0.35, d), 0.48, metal)
    o = part(key, pos(x, y, top - 0.4), (w * ft, d * ft, 0.1 * ft), linen, shade_mesh)
    drv = o.driver_add("scale", 2).driver
    var = drv.variables.new()
    var.name = "drop"
    var.targets[0].id_type = "SCENE"
    var.targets[0].id = scene
    var.targets[0].data_path = f'["{key}"]'
    drv.expression = f"{ft}*(0.14+{top - sill - 0.56}*drop)"


def glazing(x, y, X, Y, count, door=-1):
    for i in range(count):
        a = x + (X - x) * i / count
        b = y + (Y - y) * i / count
        u = x + (X - x) * (i + 1) / count
        v = y + (Y - y) * (i + 1) / count
        if x == X and x in (0, 210):
            zone = (
                ("Whitaker" if b < 19 else "Executive reception" if b < 30 else "West")
                if x == 0
                else "East"
            )
            if x == 0 and b < 30 < v:
                shade(a, b, u, 30, "Executive reception", 0.43, 0)
                shade(a, 30, u, v, "West", 0.43, 0)
            elif x == 0 and b < 19 < v:
                shade(a, b, u, 19, "Whitaker", 0.43, 0)
                shade(a, 19, u, v, "Executive reception", 0.43, 0)
            else:
                shade(a, b, u, v, zone, 0.43 if x == 0 else -0.43, 0)
        elif y == Y and y in (0, 160):
            zone = (
                "South"
                if y
                else "Whitaker"
                if a < 29
                else "Barrett"
                if a < 52
                else "Meetings"
                if a < 90
                else "North"
            )
            if y == 0 and a < 29 < u:
                shade(a, b, 29, v, "Whitaker", 0, 0.43)
                shade(29, b, u, v, "Barrett", 0, 0.43)
            elif y == 0 and a < 52 < u:
                shade(a, b, 52, v, "Barrett", 0, 0.43)
                shade(52, b, u, v, "Meetings", 0, 0.43)
            else:
                shade(a, b, u, v, zone, 0, 0.43 if y == 0 else -0.43)
        else:
            shade(
                a,
                b,
                u,
                v,
                "Conference",
                0.4 if x == X == 32 else -0.4 if x == X else 0,
                0.4 if y == Y == 40 else -0.4 if y == Y else 0,
            )
        box("Mullion", a, b, 0, 0.23, 0.23, H, black)
        segment("Transom", a, b, u, v, 8.9, 0.14, black, 0.16)
        if i != door:
            segment("Glazing", a, b, u, v, 0.22, H - 0.22, glass, 0.04)
            segment("Sill", a, b, u, v, 0, 0.22, black, 0.25)
        else:
            segment("Closed glass door", a, b, u, v, 0, 8.9, glass, 0.06)
            segment("Door head", a, b, u, v, 8.95, H - 8.95, glass, 0.04)


for side, x in [("West", 0), ("East", 210)]:
    group("02 • " + side)
    glazing(x, 0, x, 160, 24)
for side, y in [("North", 0), ("South", 160)]:
    group("02 • " + side)
    glazing(0, y, 210, y, 35)


def reception_window(y, left, right, finish, zone, sill=2.8, head=8.5):
    width = right - left
    x = (left + right) / 2
    box("Dado", x, y, 0, width, 0.4, sill, finish)
    box("Lintel • reception", x, y, head, width, 0.4, H - head, finish)
    box("Interior glass", x, y, sill, width, 0.06, head - sill, glass)
    for edge in (left + 0.065, right - 0.065):
        box("Reveal", edge, y, sill, 0.13, 0.46, head - sill, black)
    box("Walnut sill", x, y, sill, width, 0.85, 0.16, oak)
    shade(left, y, right, y, zone, 0, -0.32, top=head + 0.4, sill=sill)


group("03 • North rooms")
# Leave the bay centered on x=12 clear of posts on the director's seated axis.
wall(0, 30, 1.25, 30)
for left, right in [
    (1.25, 8.25),
    (8.25, 15.75),
    (15.75, 18.75),
    (23.25, 28.5),
    (28.5, 38.75),
]:
    reception_window(30, left, right, white, "Gallery", sill=1.75, head=9.5)
wall(18.75, 30, 23.25, 30, [21], walnut)
files_x = {"window": 45, "wide": 52}.get(layout, 39)
if layout in ("window", "wide"):
    reception_window(30, 38.75, 44.75, white, "Gallery", sill=1.75, head=9.5)
if layout == "wide":
    reception_window(30, 44.75, 51.75, white, "Gallery", sill=1.75, head=9.5)
wall(files_x - 0.25, 30, 165, 30, [65, 84, 99, 117, 145])
wall(165, 30, 210, 30, [175])
for x in [52, 71, 90, 108, 126, 165, 186]:
    wall(x, 0, x, 30, [15] if x >= 165 else [])
group("03 • Executive suite")
# One open reception across both offices. Offset office doors from the lobby entry.
wall(29, 0, 29, 19)
wall(0, 19, 9.5, 19, m=walnut)
reception_window(19, 9.5, 14.75, walnut, "Director interior")
entry = {"window": 42, "wide": 48 if option else 47.55}.get(layout, 35.5)
if layout in ("window", "wide"):
    right = 45.5 if layout == "wide" else entry - 2.5
    wall(14.75, 19, 32.5, 19, [17], walnut)
    reception_window(19, 32.5, right, walnut, "Barrett interior")
    wall(right, 19, 52, 19, [entry], walnut)
else:
    wall(14.75, 19, 52, 19, [17, entry], walnut)
if files_x < 52:
    wall(files_x, 19, files_x, 30, [25])
    box("File room door", files_x, 25, 0, 0.18, 3.8, 8, walnut)
for x in [17, entry, 21]:
    y = 30 if x == 21 else 19
    if layout == "door" and x == entry:
        box("Vision panel", x, y, 2.6, 3.8, 0.08, 5.4, glass)
        box("Kick panel", x, y, 0, 3.8, 0.18, 2.6, oak)
        shade(x - 1.9, y, x + 1.9, y, "Barrett interior", 0, -0.3, top=8.4, sill=2.6)
    else:
        box("Executive door", x, y, 0, 3.8, 0.18, 8, oak)
    box("Lever", x + 1.3, y, 3.2, 0.6, 0.5, 0.14, metal)
for sign, owner in [(-1, "Whitaker"), (1, "Barrett")]:
    outside = 29 + sign * 7
    for y in (5, 13):
        wall(min(29, outside), y, max(29, outside), y, [], walnut)
    wall(outside, 5, outside, 13, [9], walnut)
    box(owner + " • WC door", outside, 9, 0, 0.18, 3.8, 8, walnut)
    box("Flush pull", outside + sign * 0.105, 10.45, 3, 0.055, 0.23, 0.52, metal)
    box("WC floor", 29 + 3.5 * sign, 9, 0.02, 6.6, 7.6, 0.04, floor)
    box("Basin", 29 + 4.7 * sign, 6.25, 0.08, 3, 1.9, 2.8, white)
    box("WC", 29 + 1.6 * sign, 10.6, 0.08, 2.7, 1.6, 1.45, white)
    box("Cistern", 29 + 0.6 * sign, 10.6, 1.5, 0.7, 1.7, 1.4, white)
    box(owner + " • built-in wardrobe", 29 + sign * 1.55, 16, 0.02, 2.7, 5.6, 9, walnut)
    for dy in [-1.4, 1.4]:
        box("Wardrobe front", 29 + sign * 2.97, 16 + dy, 0.16, 0.14, 2.73, 8.7, oak)
        box("Pull", 29 + sign * 3.1, 16 + dy * 0.22, 3, 0.1, 0.09, 1.8, metal)
    box("Built-in shelves", 29 + sign * 1.3, 2.85, 0, 2, 3.9, 8, walnut)
group("04 • Briefing glass")
glazing(32, 40, 66, 40, 6)
glazing(32, 40, 32, 66, 5)
glazing(66, 40, 66, 66, 5)
glazing(32, 66, 66, 66, 6, 1)
box("Post", 66, 66, 0, 0.23, 0.23, H, black)
box("Carpet", 49, 53, 0.018, 34, 26, 0.018, slate)

group("05 • Core")
wall(76, 40, 76, 120, [51, 69.5, 87.5, 109], slate)
wall(76, 40, 134, 40, [118], slate)
wall(76, 120, 134, 120, [118], slate)
for y in [62, 98]:
    wall(76, y, 134, y, [], slate)
wall(76, 77, 103, 77, [], slate)
wall(103, 40, 103, 120, [], slate)
for a, b in [(40, 62), (98, 120)]:
    wall(134, a, 134, b, [], slate)
for a, b in [(62, 72), (88, 98)]:
    for x in [113, 123, 133]:
        wall(x, a, x, b)
    y = 72 if a == 62 else 88
    wall(103, y, 133, y, [108, 118, 128], slate)
    for x in [108, 118, 128]:
        for dx in [-0.96, 0.96]:
            box("Lift leaf", x + dx, y, 0, 1.88, 0.18, 8, metal)
group("06 • Reception and interviews")
for y in [40, 120]:
    wall(134, y, 210, y, [140])
for a, b, y in [(40, 62, 62), (98, 120, 98)]:
    for x in [148, 169, 190]:
        wall(x, a, x, b)
    wall(148, y, 210, y, [158, 179, 200])
group("07 • South rooms")
wall(108, 130, 210, 130, [120, 142, 161, 190])
for x in [108, 132, 152, 170]:
    wall(x, 130, x, 160)

group("08 • Fly ceiling")
box("Ceiling", 105, 80, H, 210, 160, 0.4)
# Position fixtures between partitions where practical.
for y in range(5, 160, 10):
    box("Service rail", 105, y, H - 0.28, 210, 0.22, 0.28, metal)
    for x in range(7, 210, 15):
        box("Suspended LED", x, y, H - 0.5, 9, 0.42, 0.22, light)


def desk(x, y, w=6, d=2.7, m=white, h=2.5, name="Desk"):
    box(name, x, y, h - 0.18, w, d, 0.18, m)
    for i in (-1, 1):
        box("End support", x + i * (w / 2 - 0.45), y, 0, 0.21, d - 0.4, h - 0.18, black)


def chair(x, y, dx=0, dy=-1):
    box("Base", x, y, 0.1, 1.6, 1.6, 0.16, black)
    box("Gas lift", x, y, 0.26, 0.28, 0.28, 1.1, metal)
    box("Seat", x, y, 1.35, 1.8, 1.8, 0.22, black)
    box(
        "Back",
        x - dx * 0.87,
        y - dy * 0.87,
        1.52,
        0.17 if dx else 1.8,
        0.17 if dy else 1.8,
        1.78,
        black,
    )


def computer(x, y, sign=1):
    box("Stand", x, y, 2.5, 0.23, 0.24, 0.9, black)
    box("Monitor", x, y, 3.05, 2.2, 0.18, 1.3, black)
    box("Screen", x, y + sign * 0.1, 3.12, 2.06, 0.03, 1.16, blue)
    box("Keyboard", x, y + sign * 1.15, 2.51, 1.55, 0.5, 0.06, black)


def meeting(x, y, n):
    desk(x, y, 4, 4 * n, oak)
    for i in [-1, 1]:
        chair(x, y + i * (2 * n + 1.45), 0, -i)
        for j in range(n):
            chair(x + i * 3.4, y - 2 * n + 2 + 4 * j, -i, 0)


def board(x, y, across=False):
    for i in [-1, 1]:
        a, b = (x + 3 * i, y) if across else (x, y + 3 * i)
        box("Foot", a, b, 0.18, 0.3 if across else 2, 2 if across else 0.3, 0.22, black)
        box("Frame", a, b, 0.4, 0.15, 0.15, 6.2, metal)
    box("Case board", x, y, 2.6, 7 if across else 0.18, 0.18 if across else 7, 4)


def settee(x, y, width, side=1):
    box("Sofa", x, y, 0.2, 3, width, 1.25, felt)
    box("Sofa back", x - side * 1.25, y, 1.4, 0.55, width, 1.5, felt)
    for sign in [-1, 1]:
        box("Arm", x, y + sign * (width / 2 - 0.22), 1.4, 3, 0.44, 0.77, felt)


group("10 • Investigation")
# Keep the west line across the review table open.
for x in (9, 18):
    for y in (49, 54):
        desk(x, y, 7, 2.8)
        sign = 1 if y == 54 else -1
        chair(x, y + sign * 2.65, 0, -sign)
        computer(x, y - sign * 0.55, sign)
    box("File pedestal", x, 51.5, 0, 7, 2, 3, slate)
settee(5, 106, 7)
settee(15, 106, 4, -1)
desk(10, 106, 3, 5, oak, 1.35)
for x in [23, 27, 31]:
    box("Team lockers", x, 100, 0, 3.9, 2.25, 3.25, oak)
for x in (9, 18):
    box("Shared reference shelf", x, 63, 0, 8, 2, 3.35, oak)

for x, y, name in [
    (10, 72, "Marcus"),
    (19, 72, "Maya"),
    (10, 84, "Elena"),
    (19, 84, "Owen"),
]:
    desk(x, y, 8, 3, oak, name=name)
    chair(x, y + 2.6)
    computer(x, y - 0.55)
desk(22, 88.5, 2, 6, h=2.5, name="Owen • soldering return")
box("ESD mat", 22, 88, 2.51, 1.9, 3, 0.04, teal)
box("Station", 22, 87, 2.55, 1.1, 0.75, 0.7, black)
box("Forms", 12.5, 72, 2.51, 1.3, 1, 0.29)
desk(36.5, 79.5, 13, 5, metal, 3, "Review table")
for x in [32, 41]:
    box("Case", x, 79, 0.1, 2.8, 3, 1.7, black)
for y in [78, 89]:
    board(49, y)
for x, y in [(33, 78.5), (37, 80.7), (38, 78.8)]:
    box("File", x, y, 3.01, 1.5, 1, 0.08, oak)
box("Sample bin", 40.9, 79.8, 3.01, 2, 1.5, 0.86, slate)
group("11 • Conference")
meeting(54, 53, 3)
board(54, 63, True)
group("12 • Offices and lab")
group("12 • Shared reception")
desk(27, 25, 8, 3, oak)
computer(29, 25.4, -1)
chair(27, 22.2, 0, 1)
settee(5, 24.5, 6)
settee(13, 24.5, 3.3, -1)
desk(9, 24.5, 2.5, 4, walnut, 1.3)
if layout != "wide":
    box("Copier", 48.5 if layout == "window" else 45, 21, 0, 4, 2.8, 3.5, metal)
    box(
        "Files",
        48.5 if layout == "window" else 45,
        28.5,
        0,
        5 if layout == "window" else 8,
        2,
        5,
        slate,
    )
if files_x == 39:
    box("Records", 50.5, 24.5, 0, 2.1, 8, 3.2, walnut)
box("Rug", 9, 24.5, 0.03, 12, 8, 0.04, slate)


def executive_lounge():
    # Keep the seating south of the route from the secretary to Barrett's door.
    group("12 • Executive lounge")
    hide = mat("Cognac leather", (0.38, 0.135, 0.052))
    edge = mat("Brushed brass", (0.48, 0.29, 0.11))
    ceramic = mat("Cream enamel", (0.88, 0.81, 0.69))

    def rounded(name, x, y, z, w, d, h, m, r=0.04):
        o = box(name, x, y, z, w, d, h, m)
        o.data = o.data.copy()
        for v in o.data.vertices:
            v.co.x *= o.scale.x
            v.co.y *= o.scale.y
            v.co.z *= o.scale.z
        o.scale = (1, 1, 1)
        bevel = o.modifiers.new("Soft edge", "BEVEL")
        bevel.width = r * ft
        bevel.segments = 3
        return o

    def drum(name, x, y, z, r, h, m):
        vertices = [
            (r * cos(i * pi / 20) * ft, r * sin(i * pi / 20) * ft, level * ft)
            for level in (0, h)
            for i in range(40)
        ]
        faces = [(i, (i + 1) % 40, (i + 1) % 40 + 40, i + 40) for i in range(40)]
        faces.extend([tuple(reversed(range(40))), tuple(range(40, 80))])
        data = mesh(name, vertices, faces)
        data.materials.append(m)
        o = obj(name, data)
        o.location = pos(x, y, z)
        bevel = o.modifiers.new("Rim", "BEVEL")
        bevel.width = 0.012 * ft
        bevel.segments = 2

    box("Woven rug", 39.7, 26.6, 0.022, 10.9, 5.45, 0.045, felt)
    for y in (24.2, 29):
        box("Selvedge", 39.7, y, 0.068, 10.7, 0.055, 0.01, linen)
    for x, sign in [(36.2, 1), (43.2, -1)]:
        for dx in (-1, 1):
            for dy in (-1, 1):
                box(
                    "Chair foot",
                    x + dx * 1.03,
                    26.6 + dy * 1.1,
                    0.07,
                    0.14,
                    0.14,
                    0.82,
                    walnut,
                )
        rounded("Club chair • base", x, 26.6, 0.77, 2.8, 2.86, 0.32, walnut)
        rounded(
            "Club chair • seat",
            x + 0.18 * sign,
            26.6,
            1.08,
            2.22,
            2.39,
            0.5,
            hide,
            0.14,
        )
        rounded(
            "Club chair • back", x - 1.12 * sign, 26.6, 1, 0.58, 2.92, 2.04, hide, 0.16
        )
        for y in (25.3, 27.9):
            rounded("Club chair • arm", x, y, 1, 2.65, 0.4, 1.1, hide, 0.12)
    drum("Table foot", 39.7, 26.6, 0.07, 0.87, 0.09, black)
    drum("Table stem", 39.7, 26.6, 0.16, 0.23, 1.12, edge)
    drum("Walnut coffee table", 39.7, 26.6, 1.28, 1.46, 0.17, walnut)

    # Appliances face west. The copier stands apart from the food counter.
    group("12 • Coffee counter")
    box("Plinth", 50.82, 22.9, 0.02, 1.8, 6.35, 0.22, black)
    box("Cabinet", 50.75, 22.9, 0.24, 2.04, 6.36, 2.62, walnut)
    rounded("Quartz counter", 50.68, 22.9, 2.86, 2.22, 6.52, 0.15, ceramic)
    for y in (20.3, 21.36, 24.44, 25.5):
        box("Oak door", 49.69, y, 0.24, 0.1, 1.02, 2.56, oak)
        box("Pull", 49.6, y, 2.49, 0.08, 0.52, 0.055, metal)
    rounded("Mini fridge", 49.6, 22.9, 0.18, 0.24, 1.98, 2.63, metal)
    box("Fridge handle", 49.43, 22.9, 2.51, 0.105, 1.68, 0.105, black)
    rounded("Microwave", 50.58, 20.9, 3.01, 1.48, 1.95, 1.09, black)
    box("Microwave glass", 49.827, 20.69, 3.15, 0.032, 1.34, 0.79, slate)
    box("Microwave pull", 49.76, 21.43, 3.14, 0.09, 0.065, 0.82, metal)
    box("Timer", 49.82, 21.65, 3.86, 0.045, 0.31, 0.115, blue)
    for i in range(4):
        box("Keypad", 49.82, 21.65, 3.22 + i * 0.14, 0.04, 0.25, 0.045, metal)
    rounded("Coffee machine", 50.83, 25, 3.01, 1.09, 1.27, 1.67, black, 0.08)
    rounded("Brew head", 50.19, 25, 3.96, 0.95, 1.25, 0.66, metal)
    box("Coffee display", 49.7, 25, 4.21, 0.05, 0.62, 0.23, black)
    box("Spout", 50.01, 25, 3.77, 0.16, 0.19, 0.2, black)
    rounded("Drip tray", 50.15, 25, 3.01, 1, 1.25, 0.12, black)
    for x, y, z in [(50.01, 25, 3.13), (39, 26.7, 1.45), (40.45, 26.3, 1.45)]:
        drum("Cup", x, y, z, 0.155, 0.315, ceramic)
        drum("Coffee", x, y, z + 0.315, 0.134, 0.006, walnut)
    for y in (22.45, 23.05):
        drum("Coffee tin", 51.1, y, 3.01, 0.23, 0.58, slate)
        drum("Lid", 51.1, y, 3.59, 0.24, 0.07, oak)
    group("12 • Copier")
    rounded("Copy machine", 50.52, 28, 0.08, 2.25, 2.49, 2.48, white)
    for z in (0.24, 0.78, 1.32):
        box("Paper drawer", 49.37, 28, z, 0.08, 2.33, 0.5, metal)
        box("Drawer pull", 49.31, 28, z + 0.28, 0.055, 0.73, 0.09, black)
    box("Output slot", 49.35, 28, 1.92, 0.13, 2.12, 0.46, black)
    box("Paper", 49.1, 28, 1.95, 0.74, 1.2, 0.055, white)
    rounded("Flatbed", 50.45, 28, 2.56, 2.47, 2.61, 0.29, black)
    rounded("Scanner lid", 50.45, 28, 2.85, 2.4, 2.55, 0.25, white)
    rounded("Feeder", 50.65, 27.71, 3.1, 1.73, 1.7, 0.45, metal)
    box("Document tray", 50.65, 28.64, 3.38, 1.6, 1.13, 0.08, black)
    rounded("Control panel", 49.03, 28.57, 2.61, 0.52, 0.97, 0.36, black)
    box("Touchscreen", 49.03, 28.57, 2.97, 0.4, 0.8, 0.025, blue)

    # Small framed, original mountain studies until production photography is selected.
    for j, y in enumerate((21.6, 24.55, 27.5)):
        box("Gallery frame", 51.71, y, 5.35, 0.15, 2.58, 2.1, walnut)
        box("Mat board", 51.62, y, 5.44, 0.05, 2.4, 1.92, white)
        box("Sky", 51.58, y, 5.63, 0.05, 2.06, 1.54, metal)
        for i, color in enumerate((slate, black)):
            vertices = [
                pos(51.53 - 0.02 * i, y - 1.03, 5.63),
                pos(51.53 - 0.02 * i, y + 1.03, 5.63),
            ]
            for n in range(21):
                vertices.append(
                    pos(
                        51.53 - 0.02 * i,
                        y + 1.03 - n * 0.103,
                        6.55
                        - 0.44 * i
                        + 0.16 * sin(n * 0.5 + j * 2 + i)
                        + 0.04 * cos(n * 3),
                    )
                )
            data = mesh("Ridge", vertices, [tuple(range(len(vertices)))])
            data.materials.append(color)
            obj("Front Range study", data)


if not option:
    executive_lounge()
    group("05 • Central records")
    # Existing Plan A records room. Leave the west entrance and center aisle clear.
    for x in (80, 84, 88, 92, 96, 100):
        for y in (79, 96):
            box("Records cabinet", x, y, 0.05, 3.9, 2.2, 5.5, slate)
            for z in (1, 2, 3, 4, 5):
                box(
                    "Drawer pull",
                    x,
                    y + (1.14 if y == 79 else -1.14),
                    z,
                    1,
                    0.1,
                    0.12,
                    metal,
                )


group("12 • Leadership")
box("Inlaid rug", 11, 10, 0.02, 15, 12, 0.035, felt)
for x in (3.25, 7.25, 21.25):
    box("Director library", x, 18, 0.04, 3.95, 1.4, 6, walnut)
    box("Library light", x, 17.1, 5.86, 3.85, 0.17, 0.1, light)
    for j in range(6):
        box(
            "Briefing binder",
            x - 1.6 + j * 0.32,
            17.05,
            2.6,
            0.28,
            0.42,
            1.1,
            slate if j % 3 else black,
        )
    for z in (1, 2.5, 4, 5.5):
        box("Shelf", x, 17.18, z, 3.9, 0.25, 0.09, oak)
for x in [11, 42]:
    desk(x, 9.5, 8, 3, walnut if x == 11 else oak)
    computer(8.5 if x == 11 else x + 2, 10, -1)
    chair(x, 6.5, 0, 1)
    for dx in [-2, 2]:
        chair(x + dx, 14)
    box("Storage", x, 1.8, 0, 12, 2.4, 3, oak)
for x in [61.5, 80.5]:
    meeting(x, 12, 2)
for x in [132, 145, 158]:
    for y in [8, 21]:
        desk(x, y, 7, 4, metal, 3)
for x in [170, 182, 190, 198, 206]:
    box("Storage", x, 8, 0, 3, 12, 7, metal)
group("13 • Division")
for x, y, n in [(34, 107, 4)] + [(x, y, 5) for x in [4, 39, 74] for y in [134, 151]]:
    for i in range(n):
        for sign in [-1, 1]:
            a = x + i * 6 + 3
            b = y + 2.7 + sign * 1.35
            desk(a, b)
            chair(a, b + sign * 2.5, 0, -sign)
            computer(a, b - sign * 0.6, sign)
group("14 • Visitor and break")
desk(152, 80, 4, 22, oak, 3.5)
for y in [75, 85]:
    box("Sofa", 203, y, 0, 3, 9, 1.6, slate)
    box("Back", 204, y, 1.6, 1, 9, 1.6, slate)
    desk(195, y, 4, 6, oak, 1.5)
for x in [158, 179, 200]:
    for y in [51, 109]:
        meeting(x, y, 1)
meeting(120, 145, 3)
for x in [178, 190, 202]:
    meeting(x, 150, 1)
box("Counter", 172, 145, 0, 3, 24, 3, oak)

group("15 • Scale figures")


def figure(name, x, y, angle=0, seated=False, m=amber):
    # Local forward is north. Approximate clothed volumes for eye lines.
    def point(u, v, w):
        return pos(
            x + u * cos(angle) + v * sin(angle), y + u * sin(angle) - v * cos(angle), w
        )

    def limb(a, b, r):
        p, q = point(*a), point(*b)
        o = part(
            name, (p + q) * 0.5, (r * ft, r * ft, (q - p).length * 0.62), m, sphere
        )
        o.rotation_euler = (q - p).to_track_quat("Z", "Y").to_euler()

    h = 1.84 if seated else 3.05
    limb((0, 0, h - 0.16), (0, 0, h + 1.75), 0.59)
    limb((0, 0, h + 1.55), (0, 0, h + 2.28), 0.215)
    limb((0, 0, h + 1.95), (0, 0.06, h + 2.8), 0.355)
    for i in [-1, 1]:
        knee = (i * 0.36, 1.37 if seated else 0.12, h - 0.18 if seated else 1.63)
        ankle = (i * 0.4, 1.35 if seated else i * 0.23, 0.18)
        limb((i * 0.28, 0, h), knee, 0.28)
        limb(knee, ankle, 0.21)
        limb(ankle, (ankle[0], ankle[1] + 0.59, 0.15), 0.16)
        elbow = (i * 0.78, 0.15, h + 0.73)
        limb((i * 0.54, 0, h + 1.57), elbow, 0.21)
        limb(
            elbow,
            (i * 0.65, 0.95, h + 0.82)
            if seated or i == 1
            else (i * 0.68, 0.22, h - 0.18),
            0.16,
        )


scene.cycles.transparent_max_bounces = 24
if option:
    figure("Crossing", 16, 60, pi / 2)
figure("Investigator", 34, 75.2, pi)
figure("Analyst", 39, 83.8, -0.4, False, teal)
figure("Secretary", 27, 22.2, pi, True, teal)
figure("Support", 9, 46.35, pi, True, teal)
figure("Marcus", 10, 74.6, 0, True)
figure("Owen", 19, 86.6, 0, True)
figure("Briefing", 54, 45.55, pi, True)
figure("Presenter", 50, 59, -0.1)
figure("Attendee", 57.4, 53, -pi / 2, True, teal)
figure("Director", 11, 6.5, pi, True)
figure("Visitor", 9, 14, 0, True, teal)
figure("Walking", 70, 54, 0.15, False, teal)
figure("Reception", 156, 79, -pi / 2)
for x in [13, 48, 83]:
    figure("Staff", x, 132, pi, True, teal)

group("20 • Denver")
blocks, terrain, elevation = json.loads((root / "geo.json").read_text())
scene["site"] = "B | 39.7451 N 104.964 W"
scene["floor_m"] = elevation
sky = mat("Distant blue", (0.29, 0.43, 0.55), 0.5)
facades = [
    mat(f"Denver {i}", (0.085 + 0.034 * i, 0.15 + 0.034 * i, 0.20 + 0.034 * i), 0.45)
    for i in range(5)
]
verts = []
faces = []
indices = []
for ring, g, z, ident in blocks:
    n = len(ring)
    k = len(verts)
    verts.extend((x, y, h) for h in (g - 12, z) for x, y in ring)
    for i in range(n):
        j = (i + 1) % n
        faces.append((k + i, k + j, k + j + n, k + i + n))
    faces.append(tuple(range(k + n, k + 2 * n)))
    indices.extend([ident % 5] * (n + 1))
city = mesh("DRCOG 2024 roof sections", verts, faces)
for m in facades:
    city.materials.append(m)
city.polygons.foreach_set("material_index", indices)
obj("Downtown massing", city)
n = len(terrain[0])
land = mesh(
    "Mapzen terrain",
    [p for row in terrain for p in row],
    [
        (i, i + n, i + n + 1, i + 1)
        for i in range(len(terrain) * n - n)
        if i % n != n - 1
    ],
)
land.materials.append(sky)
obj("Front Range", land)
group("21 • Lighting")


def lamp(name, kind, location, power):
    data = bpy.data.lights.new(name, kind)
    data.energy = power
    o = obj(name, data)
    o.location = location
    return o


sun = lamp("Afternoon", "SUN", (0, 0, 20), 4)
sun.rotation_euler = Vector((1, 0.42, -0.56)).to_track_quat("-Z", "Y").to_euler()
sun.data.angle = 0.08
sun.data.color = (1, 0.82, 0.63)
for x in range(10, 210, 20):
    for y in range(10, 160, 20):
        o = lamp("Soft fill", "AREA", pos(x, y, 10.8), 145)
        o.data.size = 4
        o.data.color = (1, 0.88, 0.74)
group("30 • Cameras")
cams = {}


def camera(name, eye, target, lens):
    data = bpy.data.cameras.new(name)
    o = obj(name, data)
    o.location = pos(*eye)
    o.rotation_euler = (pos(*target) - o.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = lens
    data.clip_end = 170000
    data.clip_start = 0.06
    data.passepartout_alpha = 1
    cams[name] = o


camera("01_Bullpen", (41, 102, 5.25), (26, 74, 4.25), 24)
camera("02_Review", (47, 80, 5.25), (18, 80, 3.5), 30)
camera("03_Briefing", (64, 43, 5.2), (50, 54, 4.1), 23)
camera("04_Whitaker", (24, 15.5, 5.1), (10, 9.5, 4), 26)
camera("05_West", (11, 76.6, 5.25), (0, 76.6, 5.25), 40)
camera("06_Overview", (105, 80, 240), (105, 80, 0), 40)
cams["06_Overview"].data.type = "ORTHO"
cams["06_Overview"].data.ortho_scale = 92
camera("07_Arrivals", (107, 80, 5.25), (159, 80, 4.5), 32)
camera("08_Desks", (12, 106, 5.3), (18, 78, 3.7), 26)
camera("09_City", (1.4, 77, 5.25), (-100, 77, 5.25), 65)
camera("10_Cutaway", (-36, 140, 94), (32, 68, 0), 40)
cams["10_Cutaway"].data.type = "ORTHO"
cams["10_Cutaway"].data.ortho_scale = 52
camera("11_Suite", (26, 15, 130), (26, 15, 0), 35)
cams["11_Suite"].data.type = "ORTHO"
cams["11_Suite"].data.ortho_scale = 18.4
camera("12_Secretary", (37.5, 28.6, 5.1), (22, 23, 4.1), 23)
camera("13_Director", (3, 4, 5.2), (16, 14, 4), 24)
camera("14_Barrett", (49, 17, 5.2), (39, 9, 4), 24)
camera("15_DeskView", (11, 7.1, 4.27), (13, 25, 4.35), 42)
camera("16_FromFloor", (15, 43, 5.25), (11, 7, 4.3), 63)
camera("17_Library", (12, 3.6, 5.45), (12, 19, 4.45), 22)
camera("18_Gallery", (36, 39, 5.2), (19, 29, 4.4), 22)
camera("19_Front", (21, 46, 5.15), (20, 30, 4.6), 16)
camera("20_Desk", (42, 6.5, 4.27), (36.8, 19, 4.27), 32)
camera("21_Lounge", (30.1, 20.4, 5.15), (42.5, 26.3, 2.85), 21)
camera("22_Appliances", (41.9, 24.6, 4.9), (51, 24.6, 3.55), 20)
scene.camera = cams["21_Lounge"]
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.overlay.show_overlays = False
        area.spaces.active.shading.color_type = "MATERIAL"
scene.render.resolution_percentage = 100
if option:
    # Only render comparison frames. Do not replace the approved design or its previews.
    out = root / "barrett"
    out.mkdir(exist_ok=True)
    cams = {"20_" + option: cams["20_Desk"], "11_" + option: cams["11_Suite"]}
    args = []
else:
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-D.blend"))
scene.render.resolution_percentage = 50
for key, o in cams.items():
    if args and key[:2] not in args:
        continue
    overview = key.startswith(("06", "10", "11"))
    groups["02 • West"].hide_render = key.startswith("10")
    for name in ["08 • Fly ceiling", "20 • Denver"]:
        groups[name].hide_render = overview
    for fixture in groups["21 • Lighting"].objects:
        if fixture.data.type == "AREA":
            fixture.hide_render = overview
    # Expose circulation in plan views, including the two private toilet doors.
    for item in scene.objects:
        if (
            item.name.startswith(
                ("Lintel", "Executive door", "File room door", "Lever", "Flush pull")
            )
            or "WC door" in item.name
        ):
            item.hide_render = key.startswith(("06", "11"))
    sun.data.energy = 1 if overview else 4
    scene.camera = o
    scene.render.filepath = str(out / (key + ".png"))
    bpy.ops.render.render(write_still=True)
    # Separate privacy checks. The saved scene always opens with raised blinds.
    tests = {
        "03": "Conference",
        "04": "Whitaker",
        "15": "Director interior",
        "16": "Director interior",
        "18": "Gallery",
        "19": "Gallery",
        "20": "Barrett interior",
    }
    if key[:2] in tests:
        prop = "Blinds • " + tests[key[:2]]
        for value in (1.0, 0.0):
            scene[prop] = value
            scene.update_tag()
            bpy.context.view_layer.update()
            if value:
                scene.render.filepath = str(out / (key + "-privacy.png"))
                bpy.ops.render.render(write_still=True)
