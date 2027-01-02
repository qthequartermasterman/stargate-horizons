"""Exercise the packed file in a fresh Blender process. Never save test poses."""

import bpy
import numpy as np
from mathutils import Quaternion

s = bpy.context.scene
r = s.objects["Marcus.RIG"]
for img in bpy.data.images:
    if img.source == "FILE" and img.users:
        assert img.packed_file, img.name


def coords(name):
    dg = bpy.context.evaluated_depsgraph_get()
    verts = s.objects[name].evaluated_get(dg).data.vertices
    a = np.empty(len(verts) * 3, dtype=np.float32)
    verts.foreach_get("co", a)
    return a.reshape(-1, 3)[::17]


body = "Marcus Reed"
for bone, move, meshes in [
    ("head", 0.18, [body, "Reed • coils", "Reed • beard"]),
    ("jaw_master", 0.15, [body, "Reed • beard", body + ".teeth_base"]),
    ("eye_common", (0.013, 0, 0), [body + ".low-poly"]),
    ("lid.T.L.002", (0, -0.003, 0), [body]),
    ("brow.T.L.002", (0, 0.004, 0), [body]),
    ("upper_arm_fk.L", 0.22, [body, body + ".male_casualsuit05"]),
    ("f_index.01.R", 0.45, [body]),
    ("foot_ik.L", (0, -0.09, 0.03), [body + ".shoes04"]),
]:
    pb = r.pose.bones[bone]
    old = pb.matrix_basis.copy()
    before = [coords(m) for m in meshes]
    if isinstance(move, tuple):
        pb.location[:] = move
    else:
        pb.matrix_basis = old @ Quaternion((1, 0, 0), move).to_matrix().to_4x4()
    bpy.context.view_layer.update()
    for name, initial in zip(meshes, before):
        mm = np.linalg.norm(coords(name) - initial, axis=1).max() * 1000
        print("TEST", bone, name, round(float(mm), 2), "mm")
        assert mm > 0.05, (bone, name)
    pb.matrix_basis = old
    bpy.context.view_layer.update()
