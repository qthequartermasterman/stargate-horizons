"""Export a disposable, static framing model from OATC-X with simple finish groups."""

import json
from pathlib import Path

import bpy
import numpy as np
from mathutils import Vector

out = Path(__file__).resolve().parent / "Saved"
out.mkdir(exist_ok=True)
origin = Vector((-27.5844, 0.6096, 0))


def camera(name):
    cam = bpy.context.scene.objects[name]
    return {
        "position": list(cam.matrix_world.translation - origin),
        "forward": list(cam.matrix_world.to_quaternion() @ Vector((0, 0, -1))),
        "lens": cam.data.lens,
        "width": cam.data.sensor_width,
    }


cams = {
    k: camera(v) for k, v in [("Cluster", "147 • Cluster"), ("Marcus", "149 • Marcus")]
}
verts = []
tris = []
slots = []
count = 0


def finish(name):
    name = name.lower()
    for index, keys in enumerate(
        [
            ("worktop", "oak", "maple", "veneer", "walnut", "timber"),
            ("paper", "stock", "ivory", "silkscreen", "white", "cream"),
            ("lcd", "display", "screen", "petrol", "blue"),
            ("steel", "alloy", "stainless", "silver", "aluminium", "chrome"),
            ("red", "copper", "brass", "leather", "plating", "orange"),
            ("grey", "gray", "resin", "fabric", "mesh"),
        ],
        1,
    ):
        if any(k in name for k in keys):
            return index
    return 0


dg = bpy.context.evaluated_depsgraph_get()
for i in dg.object_instances:
    o = i.object
    mat = i.matrix_world.copy()
    mat.translation -= origin
    x, y, z = mat.translation
    if (
        o.type != "MESH"
        or o.hide_render
        or abs(x) > 2.84
        or abs(y) > 1.85
        or not 0 < z < 2.1
    ):
        continue
    m = o.data
    if not len(m.polygons):
        continue
    xyz = np.empty(len(m.vertices) * 3, dtype="f")
    m.vertices.foreach_get("co", xyz)
    world = xyz.reshape(-1, 3) @ np.array(mat.to_3x3()).T + np.array(mat.translation)
    if np.ptp(world, axis=0).max() > 3.5:
        continue
    m.calc_loop_triangles()
    idx = np.empty(len(m.loop_triangles) * 3, dtype="i")
    m.loop_triangles.foreach_get("vertices", idx)
    faces = idx.reshape(-1, 3)
    if mat.is_negative:
        faces = faces[:, ::-1]
    verts.append(world)
    tris.append(faces + count)
    count += len(world)
    group = finish(o.name + " " + (o.active_material.name if o.active_material else ""))
    slots.append(np.full(len(faces), group, dtype="i"))
v = np.concatenate(verts).astype("f")
t = np.concatenate(tris)
print("Transfer", len(verts), len(t), v.min(0), v.max(0), flush=True)
payload = {
    "cameras": cams,
    "parts": len(verts),
    "triangles": len(t),
    "bounds": [v.min(0).tolist(), v.max(0).tolist()],
}
(out / "cluster.json").write_text(json.dumps(payload, indent=2))
bpy.ops.wm.read_factory_settings(use_empty=True)
mesh = bpy.data.meshes.new("Desks")
mesh.vertices.add(len(v))
mesh.vertices.foreach_set("co", v.ravel())
mesh.loops.add(t.size)
mesh.loops.foreach_set("vertex_index", t.ravel())
mesh.polygons.add(len(t))
mesh.polygons.foreach_set("loop_start", np.arange(0, t.size, 3, dtype="i"))
for name, col in {
    "Graphite": (0.035, 0.044, 0.055),
    "Wood": (0.39, 0.224, 0.105),
    "Paper": (0.81, 0.79, 0.73),
    "Display": (0.052, 0.21, 0.32),
    "Steel": (0.36, 0.41, 0.44),
    "Rust": (0.46, 0.09, 0.036),
    "Slate": (0.16, 0.18, 0.21),
}.items():
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*col, 1)
    material.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (*col, 1)
    mesh.materials.append(material)
mesh.polygons.foreach_set("material_index", np.concatenate(slots))
mesh.validate()
mesh.update()
obj = bpy.data.objects.new("Desks", mesh)
bpy.context.scene.collection.objects.link(obj)
bpy.ops.export_scene.fbx(
    filepath=str(out / "Desks.fbx"),
    object_types={"MESH"},
    bake_anim=False,
    axis_forward="-Y",
    axis_up="Z",
    mesh_smooth_type="FACE",
)
