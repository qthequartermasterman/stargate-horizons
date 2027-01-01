"""Check animated clearances and export synchronized floor positions for review."""

import json
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

s = bpy.context.scene
ft = 0.3048
frames = range(1, s.frame_end + 1)


def sample(name, path="location"):
    a = s.objects[name].animation_data
    curves = a.action.layers[0].strips[0].channelbag(a.action_slot).fcurves
    lines = sorted(
        (c for c in curves if c.data_path == path), key=lambda c: c.array_index
    )
    assert lines, name
    return np.array([[c.evaluate(f) for c in lines] for f in frames])


def positions(name):
    return sample("T • " + name) / [ft, -ft, ft] + [105, 80, 0]


cam = positions("Arrival camera")
marcus = positions("Marcus coat")
sarah = positions("Whitaker coat")
owen = positions("Owen knit")
q = sample(s.camera.name, "rotation_quaternion")
q /= np.linalg.norm(q, axis=1)[:, None]
angles = 2 * np.degrees(np.arccos(np.abs((q[1:] * q[:-1]).sum(axis=1)).clip(0, 1)))
print(
    "Peak camera turn per frame",
    round(angles.max(), 2),
    "at",
    angles.argmax() + 1,
    flush=True,
)
assert np.max(angles) < 5
for door, y in [("SLIDE • S3", 88), ("OPEN • Staff", 40)]:
    opened = sample(door, '["Open"]')[:, 0]
    for who, track in [("camera", cam), ("Marcus", marcus)]:
        close = np.abs(track[:, 1] - y) < 0.9
        close &= np.abs(track[:, 0] - (128 if y == 88 else 140)) < 2
        assert close.any() and opened[close].min() > 0.995, (door, who, opened[close])
        print(door, who, np.where(close)[0][0] + 1)
# Test the lens and the two walking paths against static bounding boxes.
visible = {o.as_pointer() for o in bpy.context.view_layer.objects if not o.hide_render}
boxes = []
names = []
for o in bpy.context.evaluated_depsgraph_get().objects:
    if o.type != "MESH" or o.original.as_pointer() not in visible:
        continue
    if o.name.startswith(("T •", "Downtown massing", "Front Range")):
        continue
    if o.parent and o.parent.name == "OPEN • Staff":
        continue
    p = o.matrix_world.translation / ft
    if not (-110 < p.x < 60 and -20 < p.y < 60 and 0 < p.z < 13):
        continue
    if (
        o.name.startswith("Lift leaf")
        and abs(105 + p.x - 128) < 2
        and abs(80 - p.y - 88) < 0.1
    ):
        continue
    pts = [o.matrix_world @ Vector(c) / ft for c in o.bound_box]
    if min(v.z for v in pts) > 6 or max(v.z for v in pts) < 0.25:
        continue
    pts = np.array(pts) * [1, -1, 1] + [105, 80, 0]
    boxes.append([pts.min(axis=0), pts.max(axis=0)])
    names.append(o.name)
bounds = np.array(boxes)
issues = []
for name, track, width in [
    ("lens", cam, 0.18),
    ("Marcus", marcus, 0.85),
    ("Whitaker", sarah, 0.81),
]:
    for f, (x, y, z) in enumerate(track):
        close = (
            (bounds[:, 0, 0] < x + width)
            & (bounds[:, 1, 0] > x - width)
            & (bounds[:, 0, 1] < y + width)
            & (bounds[:, 1, 1] > y - width)
        )
        if name == "lens":
            close &= (bounds[:, 0, 2] < z + width) & (bounds[:, 1, 2] > z - width)
        if close.any():
            issues.append((name, f + 1, [names[i] for i in np.flatnonzero(close)[:4]]))
print("Static clearance flags", len(issues), issues[:3], issues[-3:], flush=True)
data = np.column_stack([t[:, :2] for t in (cam, marcus, sarah, owen)])
path = Path(__file__).resolve().parent / "build/T/path.js"
path.write_text(
    "const tracks="
    + json.dumps(np.round(data, 3).tolist(), separators=(",", ":"))
    + ";\n"
)
assert not issues
