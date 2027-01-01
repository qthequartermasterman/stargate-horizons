"""Headless checks for the S stage. Run on a freshly generated scene without saving."""

from math import pi

import bpy
from mathutils import Vector

s = bpy.context.scene
ft = 0.3048
controls = [
    o
    for o in s.objects
    if "Open" in o and any(c.name.startswith("S •") for c in o.users_collection)
]
assert len(controls) == 26
for a in [*controls, s.objects["OPEN • Staff"], s.objects["OPEN • Staff.001"]]:
    assert a["Open"] == 0
    a["Open"] = 1.0
    a.update_tag()
bpy.context.view_layer.update()
for a in controls:
    if a.name.startswith("OPEN"):
        assert abs(abs(a.rotation_euler.z) - pi / 2) < 0.001, a.name
sliders = [o for o in s.objects if o.name.startswith(("Lift leaf", "Freight slider"))]
assert len(sliders) == 14
for o in sliders:
    x = 105 + o.location.x / ft
    assert min(abs(x - i) for i in (108, 118, 128)) > 2.84, (o.name, x)
# Conservative bounding boxes along straight blocking lines, measured in feet.
# Test with doors swung clear. This is a staging check, not a code compliance test.
paths = [
    (4, 35, 206, 35),
    (4, 125, 206, 125),
    (71, 35, 71, 125),
    (140, 35, 140, 125),
    (105, 80, 149, 80),
    (76, 69.5, 93, 69.5),
    (76, 87.5, 83, 87.5),
    (117, 30, 117, 18),
    (118, 35, 118, 47),
    (118, 125, 118, 102),
    (118, 80, 118, 65),
    (84, 35, 84, 21),
    (99, 35, 99, 24),
    (142, 125, 142, 136),
    (161, 125, 161, 143),
    (76, 51, 80.5, 51),
    (76, 109, 80.5, 109),
]
boxes = []
visible = {c.name for c in bpy.data.collections if not c.hide_render}
for o in s.objects:
    # Exterior mesh bounds span the tower even though the surfaces are outside.
    if o.name in {"Downtown massing", "Front Range"}:
        continue
    if o.type != "MESH" or o.hide_render:
        continue
    p = o.matrix_world.translation / ft
    if not (-120 < p.x < 120 and -90 < p.y < 90 and -10 < p.z < 20):
        continue
    pts = [o.matrix_world @ Vector(v) / ft for v in o.bound_box]
    if min(v.z for v in pts) > 6 or max(v.z for v in pts) < 0.21:
        continue
    xs = [105 + v.x for v in pts]
    ys = [80 - v.y for v in pts]
    boxes.append((min(xs), max(xs), min(ys), max(ys), o))
errors = []
for x, y, u, v in paths:
    hits = [
        o.name
        for a, b, c, d, o in boxes
        if a < max(x, u) + 0.95
        and b > min(x, u) - 0.95
        and c < max(y, v) + 0.95
        and d > min(y, v) - 0.95
        and any(col.name in visible for col in o.users_collection)
    ]
    if hits:
        errors.append(((x, y, u, v), hits[:8]))
assert not errors, errors
print("26 controls, 14 sliding leaves and 17 clear path segments verified")
