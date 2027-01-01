"""Route 1 rehearsal. Run from I. Pass -- preview for framing samples."""

import sys
from math import cos, floor, pi, sin, sqrt
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

s = bpy.context.scene
assert "I • Controls" in bpy.data.collections
out = Path(__file__).resolve().parent / "build" / "J"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z):
    return Vector((x - 105, 80 - y, z)) * ft


def collection(name):
    c = bpy.data.collections.new("J • " + name)
    s.collection.children.link(c)
    return c


unit = collection("Route 1")


def empty(name, xyz):
    o = bpy.data.objects.new(name, None)
    unit.objects.link(o)
    o.location = pos(*xyz)
    o.empty_display_size = 0.15
    return o


bay = list(bpy.data.collections["E • West bay"].objects)
i = next(
    i
    for i, o in enumerate(bay)
    if o.name.startswith("Planter") and abs(o.location.x - pos(26, 57, 0).x) < 0.01
)
pot = empty("MOVE • Gallery plant", (26, 57, 0))
for o in bay[i : i + 58]:
    assert o.name.split(".")[0] in ("Planter", "Soil", "Stem", "Leaf")
    o.parent = pot
    o.location -= pot.location
pot.location = pos(29.65, 62.1, 0)
# Preserve the G desk poses without duplicating the original review table stand-ins.
fig = bpy.data.collections["15 • Scale figures"]
fig.hide_render = fig.hide_viewport = False
for o in fig.objects:
    o.hide_render = o.hide_viewport = o.name.split(".")[0] not in (
        "Marcus",
        "Elena",
        "Maya",
        "Owen",
        "Support",
        "Secretary",
    )
mesh = next(o.data for o in fig.objects if o.name.startswith("Marcus"))


def pigment(name, rgb):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1)

    m.node_tree.nodes.get("Principled BSDF").inputs[
        "Base Color"
    ].default_value = m.diffuse_color
    return m


suit = [
    pigment("Walk • Petrol", (0.035, 0.32, 0.34)),
    pigment("Walk • Ochre", (0.61, 0.25, 0.046)),
]
skin = pigment("Walk • Birch", (0.75, 0.56, 0.34))
dark = pigment("Walk • Graphite", (0.048, 0.057, 0.076))


def smooth(v):
    v = min(max(v, 0), 1)
    return v * v * (3 - 2 * v)


def pier_offset(t):
    return 0.5 * smooth((t - 2) / 1.15) * (1 - smooth((t - 4.3) / 1.25))


def path(t, k):
    # Ease to rest over the last two steps.
    t = max(-1, min(14, t))
    travel = t if t < 11.6 else 11.6 + (t - 11.6) * (1 - (t - 11.6) / 4.8)
    u = travel / 12.8
    x = 21.1 + 2.6 * smooth(t / 3) if not k else 26.6 - 0.65 * smooth(t / 3)
    x -= 0.26 * smooth((t - 7) / 3) + (2.15 if not k else 0.97) * smooth((t - 11) / 2.7)
    # Drift around the first pier together, leaving the camera on its own track.
    x -= pier_offset(t)
    return Vector((x, 32.1 + 40.1 * u + 0.54 * k - 1.2 * k * smooth((t - 9) / 3), 0))


def key(o, frame):
    for attr in ("location", "rotation_quaternion", "scale"):
        o.keyframe_insert(attr, frame=frame)


def build(k):
    name = ["Whitaker", "Barrett"][k]
    col = collection(name)
    pieces = {}

    def form(label, a, b, w, d, m):
        if label not in pieces:
            o = bpy.data.objects.new(label, mesh)
            col.objects.link(o)
            o.material_slots[0].link = "OBJECT"
            o.material_slots[0].material = m
            o.rotation_mode = "QUATERNION"
            pieces[label] = o
        o = pieces[label]
        v = Vector(b) - Vector(a)
        center = (Vector(b) + Vector(a)) * 0.5
        o.location = pos(*center)
        o.rotation_quaternion = (Vector((v.x, -v.y, v.z))).to_track_quat("Z", "Y")
        o.scale = Vector((w, d, v.length * 0.5 + 0.05)) * ft
        key(o, f)

    def blob(label, c, w, d, h, m, yaw=0):
        form(label, c - Vector((0, 0, h - 0.05)), c + Vector((0, 0, h - 0.05)), w, d, m)
        o = pieces[label]
        o.rotation_quaternion = Quaternion((0, 0, 1), yaw)
        o.keyframe_insert("rotation_quaternion", frame=f)

    for f in range(1, 337):
        t = (f - 1) / 24
        cycle = 1.14 + 0.06 * k
        phase = t / cycle + 0.37 * k
        amp = 1 - smooth((t - 11.6) / 2.4)
        c = path(t, k)
        c.x += 0.06 * sin(phase * 2 * pi) * amp
        pelvis = 2.87 + 0.13 * k + 0.145 * (1 - amp) - 0.055 * cos(phase * 4 * pi) * amp
        look = (-1 if k else 1) * (
            0.49 * smooth((t - 0.4) / 1.2) * (1 - smooth((t - 3.9) / 0.8))
            + 0.53 * smooth((t - 6) / 0.9) * (1 - smooth((t - 8.8) / 1.2))
        ) - 1.14 * smooth((t - 9.7 - 0.75 * k) / 1.38)
        yaw = -0.64 * smooth((t - 11) / 2.5) + 0.10 * sin(phase * 2 * pi) * amp
        mid = c + Vector((0, 0.06, pelvis + 0.77))
        blob("Jacket", mid, 0.67 + 0.06 * k, 0.395, 1.04, suit[k], yaw)
        blob("Hips", c + Vector((0, 0, pelvis)), 0.53, 0.36, 0.38, dark, yaw)
        head = mid + Vector((0, 0.06, 1.42 + 0.1 * k))
        form("Neck", mid + Vector((0, 0, 0.81)), head, 0.21, 0.2, skin)
        blob("Head", head, 0.326, 0.385, 0.472, skin, look)
        blob(
            "Face direction",
            head + Vector((sin(look) * 0.382, cos(look) * 0.382, -0.032)),
            0.069,
            0.071,
            0.088,
            skin,
        )
        for j, side in enumerate((-1, 1)):
            tag = str(j)
            u = phase + 0.5 * j
            step = u - floor(u)
            plant = (floor(u) + 0.29 - 0.5 * j - 0.37 * k) * cycle
            a = path(plant, k)
            b = path(plant + cycle, k)
            swing = max(0, (step - 0.58) / 0.42)
            ankle = a.lerp(b, smooth(swing)) + Vector(
                (0.3 * side, 0, 0.217 + 0.32 * sin(pi * swing) * amp)
            )
            hip = c + Vector((0.29 * side, 0, pelvis))
            v = ankle - hip
            forward = Vector((-0.45 * (1 - amp), 1, 0))
            normal = (forward - forward.project(v)).normalized()
            knee = (hip + ankle) / 2 + normal * sqrt(
                max(0, (1.435 + 0.066 * k) ** 2 - v.length_squared / 4)
            )
            form("Thigh" + tag, hip, knee, 0.245, 0.26, dark)
            form("Calf" + tag, knee, ankle, 0.172, 0.18, dark)
            blob(
                "Shoe" + tag,
                ankle + Vector((-0.09 * (1 - amp), 0.17, -0.03)),
                0.181,
                0.415,
                0.163,
                dark,
                -0.6 * (1 - amp),
            )
            shoulder = mid + Vector(
                (side * 0.605 * cos(yaw), -side * 0.605 * sin(yaw), 0.51)
            )
            arm = 0.44 * sin((u - 0.29) * 2 * pi) * amp
            elbow = shoulder + Vector((side * 0.115, arm - 0.05, -0.86))
            hand = elbow + Vector((side * -0.08, 0.34 + arm * 0.74, -0.69))
            form("Sleeve" + tag, shoulder, elbow, 0.211, 0.21, suit[k])
            form("Cuff" + tag, elbow, hand, 0.157, 0.16, suit[k])
            blob("Hand" + tag, hand, 0.126, 0.142, 0.21, skin)


for k in (0, 1):
    build(k)
data = bpy.data.cameras.new("Track • 32 mm")
cam = bpy.data.objects.new("52_Gallery", data)
unit.objects.link(cam)
s.camera = cam
data.lens = 32
data.clip_end = 170000
cam.rotation_mode = "QUATERNION"
for f in range(1, 337):
    t = (f - 1) / 24
    a, b = path(t, 0), path(t, 1)
    center = (a + b) / 2
    reveal = smooth((t - 10.85) / 3.15)
    x = 24 + 1.14 * smooth(t / 4) + 7.55 * smooth((t - 11.5) / 2.5)
    y = 42 + min(t, 11) * 3.22 + 6.15 * sin(min(1, max(0, (t - 11) / 3)) * pi / 2)
    cam.location = pos(x, y, 5.03 + 0.83 * reveal)
    target = pos(
        center.x + pier_offset(t) - 3.7 * reveal,
        center.y + 3.0 * reveal,
        4.14 - 0.68 * reveal,
    )
    cam.rotation_quaternion = (target - cam.location).to_track_quat("-Z", "Y")
    key(cam, f)
s.frame_start = 1
s.frame_end = 360
s.render.fps = 24
s.frame_set(1)
s.render.filepath = "//walk_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-J.blend"))
s.render.resolution_percentage = 100
s.render.resolution_x = 640
s.render.resolution_y = 360
s.render.use_persistent_data = True
s.cycles.samples = 2
s.cycles.max_bounces = 2
frames = (
    [1, 245, 266, 285, 299, 310, 325, 336] if "preview" in sys.argv else range(1, 337)
)
for f in frames:
    s.frame_set(f)
    s.render.filepath = str(out / f"walk_{f:04}.png")
    bpy.ops.render.render(write_still=True)
