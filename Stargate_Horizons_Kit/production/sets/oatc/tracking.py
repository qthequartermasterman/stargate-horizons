"""T • Arrival. Bake a separate 24 fps shot from the S master."""

from bisect import bisect_right
from itertools import pairwise
from math import atan2, cos, floor, pi, sin, sqrt
from pathlib import Path

import bpy
from mathutils import Quaternion, Vector

s = bpy.context.scene
assert (
    "S • Coverage" in bpy.data.collections and "T • Arrival" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "T"
out.mkdir(exist_ok=True)
ft = 0.3048
fps = 24
C = bpy.data.collections.new("T • Arrival")
s.collection.children.link(C)
sphere = s.objects["Owen.003"].data


def v(x, y, z=0):
    return Vector((x, y, z))


def world(p):
    return v(p.x - 105, 80 - p.y, p.z) * ft


def ease(t):
    t = min(1, max(0, t))
    return t * t * (3 - 2 * t)


def mat(n, rgb):
    m = bpy.data.materials.new("T • " + n)
    m.diffuse_color = (*rgb, 1)
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*rgb, 1)
    return m


blue = mat("Marcus", (0.053, 0.132, 0.25))
teal = mat("Whitaker", (0.024, 0.31, 0.29))
ochre = mat("Owen", (0.58, 0.232, 0.04))
slate = mat("Trousers", (0.055, 0.069, 0.091))
skin = mat("Birch", (0.65, 0.406, 0.25))
hair = mat("Espresso", (0.064, 0.033, 0.024))
shoe = mat("Leather", (0.046, 0.033, 0.025))


def obj(n, data=None):
    a = bpy.data.objects.new("T • " + n, data)
    C.objects.link(a)
    a.rotation_mode = "QUATERNION"
    return a


# Rounded route parameterized by feet, so feet and camera can sample different distances.
def route(nodes):
    pts = [v(*nodes[0][:2])]
    for prev, node, nxt in zip(nodes, nodes[1:], nodes[2:]):
        p = v(*node[:2])
        a = p + (v(*prev[:2]) - p).normalized() * node[2]
        b = p + (v(*nxt[:2]) - p).normalized() * node[2]
        for k in range(41):
            u = k / 40
            pts.append(a.lerp(p, u).lerp(p.lerp(b, u), u))
    pts.append(v(*nodes[-1][:2]))
    dist = [0.0]
    for a, b in pairwise(pts):
        dist.append(dist[-1] + (b - a).length)

    def at(d):
        d = max(0, min(dist[-1], d))
        i = min(len(pts) - 2, bisect_right(dist, d) - 1)
        return pts[i].lerp(pts[i + 1], (d - dist[i]) / (dist[i + 1] - dist[i]))

    return at, dist[-1]


walk, length = route(
    [
        (128, 91.9),
        (128, 79, 5.5),
        (146, 79, 6),
        (146, 62, 4),
        (140, 51, 4),
        (140, 35.7, 4.65),
        (24.55, 35.7, 9),
        (24.55, 85.55),
    ]
)
speed = 4.95
start = 0.86
stop = start + length / speed + 1.28
frames = round((stop + 4.35) * fps)


def travel(t):
    t = max(0, min(stop - start, t - start))
    a = 0.92
    b = 1.64
    if t < a:
        return speed * t * t / (2 * a)
    if t > stop - start - b:
        return length - speed * (stop - start - t) ** 2 / (2 * b)
    return speed * (t - a / 2)


follow, follow_length = route(
    [(7, 35.3), (24.55, 35.3, 5.4), (24.55, 66.1, 3), (24.15, 73.8)]
)
join = stop - 9.4


def pose(t, k):
    if k == 0:
        d = travel(t)
        fwd = (walk(d + 0.48) - walk(d - 0.48)).normalized()
        turn = ease((t - stop + 1.75) / 1.83)
        fwd = fwd.lerp(v(-0.89, -0.455), turn).normalized()
        return walk(d), fwd
    # Whitaker joins the gallery well behind the camera.
    d = follow_length * max(0, t - join) / 13.8
    return follow(d), (follow(d + 0.54) - follow(d - 0.54)).normalized()


def key(a, f, attrs=("location", "rotation_quaternion", "scale")):
    for attr in attrs:
        a.keyframe_insert(attr, frame=f)


bodies = {}


def blob(label, p, scale, m, rot=0):
    if label not in bodies:
        a = obj(label, sphere)
        a.material_slots[0].link = "OBJECT"
        a.material_slots[0].material = m
        bodies[label] = a
    a = bodies[label]
    a.location = world(p)
    a.scale = v(*scale) * ft
    q = rot if isinstance(rot, Quaternion) else Quaternion((0, 0, 1), rot)
    if q.dot(a.rotation_quaternion) < 0:
        q.negate()
    a.rotation_quaternion = q
    key(a, frame)


def link(n, a, b, r, m):
    d = b - a
    blob(
        n,
        (a + b) / 2,
        (r, r, d.length * 0.5 + 0.055),
        m,
        v(d.x, -d.y, d.z).to_track_quat("Z", "Y"),
    )


def yaw(d):
    return atan2(d.x, d.y)


def right(d):
    return v(d.y, -d.x)


def z(h):
    return v(0, 0, h)


def head(n, p, d, k):
    angle = yaw(d)
    blob(n + " face", p, (0.333, 0.38, 0.47), skin, angle)
    blob(n + " hair", p + z(0.22) - d * 0.073, (0.355, 0.389, 0.314), hair, angle)
    if k == 1:
        blob(n + " bun", p - d * 0.386 + z(0.12), (0.2, 0.19, 0.21), hair, angle)
    if k == 2:
        blob(n + " fringe", p + z(0.296) + d * 0.16, (0.33, 0.245, 0.217), hair, angle)
    blob(n + " nose", p + d * 0.377 - z(0.032), (0.06, 0.071, 0.078), skin, angle)


def person(t, k):
    n = ("Marcus", "Whitaker")[k]
    suit = (blue, teal)[k]
    p, d = pose(t, k)
    r = right(d)
    phase = (t - (join if k else start)) / (1.08 if k else 0.958)
    amp = (
        ease((t - join) / 0.35)
        if k
        else ease((t - start) / 0.6) * ease((stop - t) / 1.48)
    )
    p += r * (0.043 * sin(2 * pi * phase) * amp)
    height = 2.98 - 0.12 * k + (0.04 - 0.068 * cos(phase * 4 * pi)) * amp
    hips = p + z(height)
    chest = hips + z(0.74) + d * 0.07
    angle = yaw(d)
    blob(n + " coat", chest, (0.65 - 0.07 * k, 0.398, 1.03), suit, angle)
    blob(n + " belt", hips, (0.525, 0.353, 0.37), slate, angle)
    look = d
    if k == 0:
        # A glance to reception, then look toward Owen before slowing.
        for when, dur, aim in ((4.2, 2.3, v(156, 77)), (stop - 4.1, 3.8, v(19, 82.6))):
            look = look.lerp(
                (aim - p).normalized(),
                0.78 * ease((t - when) / 0.75) * ease((when + dur - t) / 0.68),
            ).normalized()
    else:
        look = (v(19, 83) - p).normalized()
    top = chest + z(1.46) + look * 0.09
    link(n + " neck", chest + z(0.76), top, 0.21, skin)
    head(n, top, look, k)
    for j, side in enumerate((-1, 1)):
        tag = n + str(j)
        u = phase + 0.5 * j
        step = u - floor(u)
        plant = (floor(u) + 0.28 - 0.5 * j) * (1.08 if k else 0.958) + (
            join if k else start
        )

        def foot(t0, side=side):
            a, b = pose(t0, k)
            return a + right(b) * (0.305 * side)

        swing = max(0, (step - 0.56) / 0.44)
        ankle = foot(plant).lerp(foot(plant + (1.08 if k else 0.958)), ease(swing)) + z(
            0.218 + 0.33 * sin(pi * swing) * amp
        )
        hip = hips + r * (0.29 * side)
        delta = ankle - hip
        knee = (hip + ankle) / 2 + (d - d.project(delta)).normalized() * sqrt(
            max(0.018, (1.48 - 0.055 * k) ** 2 - delta.length_squared / 4)
        )
        link(tag + " thigh", hip, knee, 0.227, slate)
        link(tag + " shin", knee, ankle, 0.176, slate)
        blob(
            tag + " shoe",
            ankle + d * 0.15 - z(0.026),
            (0.173, 0.416, 0.166),
            shoe,
            angle,
        )
        shoulder = chest + r * ((0.58 - 0.05 * k) * side) + z(0.54)
        arm = 0.47 * sin((u - 0.28) * 2 * pi) * amp
        elbow = shoulder + r * (0.125 * side) + d * (arm - 0.09) - z(0.85)
        hand = elbow - r * (0.069 * side) + d * (0.24 + 0.78 * arm) - z(0.74)
        link(tag + " sleeve", shoulder, elbow, 0.217, suit)
        link(tag + " cuff", elbow, hand, 0.17, suit)
        blob(tag + " hand", hand, (0.139, 0.14, 0.21), skin, angle)


chair = s.objects["MOVE • Chair • Owen"]


def seated(t):
    # Owen types, swivels toward the interruption and raises his gaze.
    move = ease((t - stop + 0.95) / 1.65)
    a = move * 1.78
    p = v(19.02, 82.52 + 0.36 * move)
    f = v(sin(a), -cos(a))
    r = right(f)
    chest = p + z(2.64) + f * (0.17 - 0.16 * move)
    blob("Owen knit", chest, (0.637, 0.389, 0.986), ochre, yaw(f))
    look = ease((t - stop + 1.25) / 1.65) * 2.26
    gaze = v(sin(look), -cos(look))
    h = chest + z(1.36 + 0.135 * move) + gaze * 0.127
    link("Owen neck", chest + z(0.77), h, 0.2, skin)
    head("Owen", h, gaze, 2)
    chair.location = world(p)
    chair.rotation_euler.z = -a
    key(chair, frame, ("location", "rotation_euler"))
    for j, side in enumerate((-1, 1)):
        n = "Owen " + str(j)
        shoulder = chest + r * (side * 0.56) + z(0.54)
        elbow = shoulder + r * side * 0.13 + f * 0.18 - z(0.77)
        hand = (
            p + f * 1.6 + r * side * 0.39 + z(2.71 + 0.05 * sin(t * 16 + j * pi))
        ).lerp(p + f * 0.92 + r * side * 0.43 + z(2.14), move)
        link(n + " sleeve", shoulder, elbow, 0.193, ochre)
        link(n + " arm", elbow, hand, 0.144, ochre)
        blob(n + " hands", hand, (0.145, 0.16, 0.114), skin)
        knee = p + f * 1.32 + r * 0.385 * side + z(1.61)
        ankle = knee - z(1.4) + f * 0.11
        link(n + " thigh", p + z(1.81) + r * 0.34 * side, knee, 0.238, slate)
        link(n + " leg", knee, ankle, 0.17, slate)
        blob(n + " foot", ankle + f * 0.18, (0.18, 0.37, 0.17), shoe, yaw(f))


# Include the receptionist without bringing in the interview marks.
def copy_group(source, parent=None):
    a = source.copy()
    C.objects.link(a)
    a.parent = parent
    for child in source.children:
        copy_group(child, a)


copy_group(s.objects["MARK • Receptionist"])
cam = obj("Arrival camera", bpy.data.cameras.new("T • Tracking"))
s.camera = cam
cam.data.lens = 24
cam.data.clip_end = 170000
cam.data.clip_start = 0.055


def lens_path(t):
    p, d = pose(t, 0)
    dist = travel(t)
    lag = (
        7.6
        + 1.45 * ease((dist - 28) / 10)
        - 2.7 * ease((dist - 92) / 26)
        + 1.65 * ease((dist - 170) / 16)
    )
    back = dist - lag
    eye = walk(back) if back >= 0 else v(128, 91.9 - 0.52 * back)
    eye.x += 1.1 * ease((back - 7) / 5) * (1 - ease((back - 17) / 6))
    eye.y -= 3.35 * ease((back - 81) / 20) * (1 - ease((back - 168) / 18))
    eye.x += 1.25 * ease((back - length + 42) / 12)
    eye.z = 5.27
    if t > stop - 3.15:
        # Carry the dolly past the soldering return and settle on Owen.
        u = t - stop
        eye.y += 13.85 * ease((u + 3.15) / 5.25)
        eye.x += 2.4 * ease((u + 3.15) / 2.26) - 5.4 * ease((u + 0.74) / 3.76)
        eye.z += 0.58 * ease((u + 3.15) / 2.45) - 0.87 * ease((u + 0.48) / 3.18)
    target = p + z(4.24) + d * 0.84
    target = target.lerp(v(19, 82.5, 3.96), ease((t - stop + 2.95) / 2.66))
    target = target.lerp(v(21.86, 82.24, 4.42), ease((t - stop - 0.19) / 2.7))
    return eye, target


def control(n, value):
    a = s.objects[n]
    a["Open"] = value
    a.keyframe_insert('["Open"]', frame=frame)


cross = (
    min(
        range(frames),
        key=lambda f: abs(pose(f / fps, 0)[0].y - 40) if f / fps < 19 else 1000,
    )
    / fps
)
print("Travel", length, stop, frames, cross, flush=True)
s.frame_start = 1
s.frame_end = frames
s.render.fps = fps
s.render.fps_base = 1
s.timeline_markers.clear()
for sec, title in [
    (0, "Doors"),
    (4, "Reception"),
    (cross, "Staff"),
    (stop - 13, "Glass room"),
    (stop - 3, "Handoff"),
    (stop + 1, "Whitaker"),
]:
    s.timeline_markers.new(title, frame=round(sec * fps) + 1)
for frame in list(range(1, frames, 2)) + [frames]:
    t = (frame - 1) / fps
    person(t, 0)
    if t > join - 1 or frame == 1:
        person(t, 1)
    if t > stop - 10 or frame == 1:
        seated(t)
    control("SLIDE • S3", ease((t - 0.18) / 1.13) * (1 - ease((t - 4.34) / 1.18)))
    control(
        "OPEN • Staff",
        ease((t - cross + 2.1) / 1.54) * (1 - ease((t - cross - 2.52) / 1.55)),
    )
    pairs = [lens_path(t + j / 15) for j in range(-6, 7)]
    eye, aim = [sum(group, v(0, 0)) / len(group) for group in zip(*pairs)]
    cam.location = world(eye)
    q = (world(aim) - cam.location).to_track_quat("-Z", "Y")
    if cam.rotation_quaternion.dot(q) < 0:
        q.negate()
    cam.rotation_quaternion = q
    key(cam, frame, ("location", "rotation_quaternion"))
s.frame_set(1)
s.render.filepath = "//take_"
s.render.resolution_x = 1920
s.render.resolution_y = 1080
s.render.resolution_percentage = 100
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-T.blend"))
