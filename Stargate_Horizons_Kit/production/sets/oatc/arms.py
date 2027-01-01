"""Build the monitor blocking study from the approved F scene."""

from math import cos, pi, radians, sin
from pathlib import Path

import bpy
from mathutils import Vector

scene = bpy.context.scene
assert (
    "MOVE • Field cart" in scene.objects and "G • Displays" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "G"
out.mkdir(exist_ok=True)
ft = 0.3048
col = bpy.data.collections.new("G • Displays")
scene.collection.children.link(col)


def item(name, parent, loc, data=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.location = Vector(loc) * ft
    if not data:
        o.empty_display_size = 0.045
    return o


def rod(parent, a, b, r, mat="Powder coat"):
    a, b = Vector(a), Vector(b)
    n = 20
    mesh = bpy.data.meshes.new("Machined tube")
    mesh.from_pydata(
        [
            (r * ft * cos(2 * pi * i / n), r * ft * sin(2 * pi * i / n), z * ft)
            for z in (0, (b - a).length)
            for i in range(n)
        ],
        [],
        [tuple(reversed(range(n))), tuple(range(n, n * 2))]
        + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)],
    )
    mesh.materials.append(bpy.data.materials[mat])
    o = item("Arm • " + mat, parent, a, mesh)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    bevel = o.modifiers.new("Mill", "BEVEL")
    bevel.width = 0.002
    bevel.segments = 2
    return o


def equip(who):
    return list(bpy.data.collections["E • Desk equipment • " + who].objects)


template = equip("Marcus")
panel, screen, led = [o.data for o in template[2:5]]
images = {}
for who in ("Marcus", "Maya", "Elena", "Owen"):
    parts = (
        equip(who)
        if who != "Owen"
        else list(bpy.data.collections["E • Owen • hardware"].objects)
    )
    if who == "Elena":
        start = next(i for i, o in enumerate(parts) if o.name.startswith("Task lamp"))
        for o in parts[start : start + 9]:
            o.location.y -= 1.12 * ft
    if who == "Maya":
        for o in parts:
            if o.name.split(".")[0] in ("Binder", "Spine", "Index"):
                o.location.x -= 4.25 * ft
            if o.name.split(".")[0] in ("Calculator", "Button", "LCD"):
                o.location.x -= 0.73 * ft
                o.location.y += 0.24 * ft
    if who == "Owen":
        # Keep the original pole display and shift the entire silver unit beside it.
        for o in parts[12:17]:
            o.location.x -= 3.12 * ft
        for p in list(parts[17].data.splines[0].bezier_points)[:4]:
            p.co.x -= 3.12 * ft
        parts = parts[6:12]
    else:
        parts = parts[: 12 if who == "Maya" else 6]
    for o in parts:
        if o.name.startswith("Insert • "):
            images[o.name.split(" • ")[1].split(".")[0]] = o.data.materials[0]
        bpy.data.objects.remove(o, do_unlink=True)


def display(parent, key):
    body = item("Panel • " + key, parent, (0, -0.12, 0), panel)
    mod = body.modifiers.new("Rim", "BEVEL")
    mod.width = 0.007
    mod.segments = 3
    data = screen.copy()
    data.materials[0] = images[key]
    face = item("Insert • " + key, parent, (0, -0.191, -0.01), data)
    face.rotation_euler.x = pi / 2
    item("Status", parent, (0.968, -0.192, -0.665), led)


for who, x, north, side, key in [
    ("Marcus", 10, True, 1, "notes"),
    ("Elena", 10, False, -1, "sample"),
    ("Maya", 19, True, -1, "ledger"),
    ("Owen", 19, False, 1, "links"),
]:
    root = item("Mount • " + who, None, (x - 105, 3.75 if north else 0.25, 0))
    root.rotation_euler.z = pi if north else 0
    s = side
    # Vertical pivots in desk space, feet. Stagger opposing bases along the rear edge.
    bx = (3.64 if north else 3.21) * s
    rod(root, (bx, 1.34, 2.5), (bx, 1.34, 2.59), 0.154, "Charcoal polymer")
    rod(root, (bx, 1.34, 2.58), (bx, 1.34, 3.18), 0.071, "Chrome")
    rod(root, (bx, 1.34, 3.06), (bx, 1.34, 3.26), 0.106)
    shoulder = item("SWING • " + who, root, (bx, 1.34, 3.16))
    ex = 2.51 * s
    rod(shoulder, (0, 0, 0), (ex - bx, -0.16, 0), 0.086)
    elbow = item("ELBOW • " + who, shoulder, (ex - bx, -0.16, 0))
    rod(elbow, (0, 0, -0.11), (0, 0, 0.16), 0.115, "Charcoal polymer")
    dx = (1.45 if who == "Maya" else 1.66) * s
    for dz in (0, 0.125):
        rod(elbow, (0, 0, dz), (dx - ex, -0.26, 0.54 + dz), 0.054)
    rod(
        elbow, (dx - ex, -0.26, 0.46), (dx - ex, -0.26, 0.74), 0.095, "Charcoal polymer"
    )
    head = item("TURN • " + who, elbow, (dx - ex, -0.26, 0.6))
    head.rotation_euler.z = radians(-19 * s)
    display(head, key)
    if who == "Maya":
        extra = item("MOVE • Maya map", root, (-3.19, -0.57, 2.5))
        extra.rotation_euler.z = radians(56)
        rod(extra, (0, 0, 0), (0, 0, 0.06), 0.31, "Charcoal polymer")
        rod(extra, (0, 0, 0.06), (0, 0, 1.19), 0.066)
        display(item("Map swivel", extra, (0, 0, 1.16)), "map")


def camera(name, eye, target, lens):
    data = bpy.data.cameras.new(name)
    data.lens = lens
    data.clip_end = 170000
    cam = item(name, None, (eye[0] - 105, 80 - eye[1], eye[2]), data)
    cam.rotation_euler = (
        (Vector((target[0] - 105, 80 - target[1], target[2])) * ft - cam.location)
        .to_track_quat("-Z", "Y")
        .to_euler()
    )
    return cam


cams = [
    camera("40_Maya", (17, 71, 5.7), (19.8, 76.4, 3.24), 28),
    camera("41_Owen", (20.1, 85, 5.5), (19, 79.5, 3.18), 25),
    camera("42_Arms", (14.5, 78, 9.6), (14.5, 78, 2.5), 13),
]
scene.camera = scene.objects["36_Conversation"]
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-G.blend"))
fig = bpy.data.collections["15 • Scale figures"]
scene.render.resolution_percentage = 50
scene.cycles.samples = 12


def render(cam):
    scene.camera = cam
    scene.render.filepath = str(out / (cam.name + ".png"))
    bpy.ops.render.render(write_still=True)


fig.hide_render = False
for name, x, north in [
    ("Marcus", 10, True),
    ("Maya", 19, True),
    ("Elena", 10, False),
    ("Owen", 19, False),
]:
    for o in fig.objects:
        o.hide_render = o.name.split(".")[0] == name
    render(
        camera(
            "From-" + name,
            (x, 73.95 if north else 82.05, 4.27),
            (x, 82.05 if north else 73.95, 3.9055),
            40,
        )
    )
for o in fig.objects:
    o.hide_render = False
render(scene.objects["36_Conversation"])
fig.hide_render = True
for cam in cams:
    render(cam)
