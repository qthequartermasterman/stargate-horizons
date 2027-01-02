"""Validate the saved study in a separate Blender process, without resaving."""

import bpy
from mathutils import Vector

s = bpy.context.scene
old = s.objects["141 • Bench"]
assert s.camera.name == "142 • Owen"
error = max(abs(v) for row in (old.matrix_world - s.camera.matrix_world) for v in row)
print("Max camera transform difference", error)
assert error < 1e-6 and old.data.lens == s.camera.data.lens
assert all(i.packed_file for i in bpy.data.images if i.source == "FILE")
for name in ["142 • Owen", "143 • Diagnostics"]:
    c = s.objects[name]
    assert c.data.dof.use_dof and c.data.dof.focus_distance > 1
    print(name, c.data.dof.focus_distance)
for name in [
    "Mechanical keyboard",
    "Mouse",
    "Rework station",
    "Acquisition card",
    "Log entries",
    "Stoneware",
    "Filter",
    "Loose parts",
    "Chair • Owen",
]:
    root = s.objects["MOVE • " + name]
    child = next(o for o in root.children if not o.hide_render)
    pos = child.matrix_world.translation.copy()
    delta = Vector((0, 0, 0.05))
    root.location += delta
    bpy.context.view_layer.update()
    assert (child.matrix_world.translation - pos - delta).length < 0.0001
    root.location -= delta
    print(name, len(root.children))
assert s.objects["TURN • Owen"].children
print("Checked cameras, packed images and controls")
