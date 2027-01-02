"""Confirm a packed study, matched camera, prop movement and surface contact."""

import bpy
from mathutils import Vector

s = bpy.context.scene
assert s.camera.name == "146 • Worktop" and s.camera.data.lens == 53
assert s.render.resolution_percentage == 100
assert all(im.packed_file for im in bpy.data.images if im.source == "FILE" and im.users)
assert not bpy.data.libraries
for name in ["Stationery", "Pocket binder", "Measurements", "Mechanical keyboard"]:
    root = s.objects["MOVE • " + name]
    parts = [o for o in root.children if not o.hide_render]
    before = [o.matrix_world.translation.copy() for o in parts]
    delta = Vector((0, 0, 0.04))
    root.location += delta
    bpy.context.view_layer.update()
    assert parts and all(
        (o.matrix_world.translation - b - delta).length < 0.00001
        for o, b in zip(parts, before)
    )
    root.location -= delta
    bpy.context.view_layer.update()
    print(name, len(parts))
cover = s.objects["binder_notebook_closed"]
pen = s.objects["stationery_supplies_pencil_used"]
gaps = []
for v in pen.data.vertices:
    pt = cover.matrix_world.inverted() @ pen.matrix_world @ v.co
    hit, loc, _, _ = cover.ray_cast(pt + Vector((0, 0, 0.02)), Vector((0, 0, -1)))
    if hit:
        gaps.append(pt.z - loc.z)
print("Closest pencil vertex to cover in mm", min(gaps) * 1000)
assert abs(min(gaps)) < 0.00005
