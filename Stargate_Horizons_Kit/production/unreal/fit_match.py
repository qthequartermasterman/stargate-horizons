"""Measure an existing Unreal preview mesh with Photo Match, without changing its shape."""

import json
import sys
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

root = Path(__file__).resolve().parent
out = root / "Saved/fitting"
sys.path.insert(0, str(out / "mfb/addon"))
import mfb
from mfb.blender import photo_match as pm
from mfb.core import photo

bpy.ops.wm.read_factory_settings(use_empty=True)
mfb.register()
bpy.ops.import_scene.fbx(filepath=str(out / "reed.fbx"), use_anim=False)
s = bpy.context.scene
source = next(o for o in s.objects if o.type == "MESH")
m = source.data
faces = [tuple(p.vertices) for p in m.polygons if p.material_index == 0]
indices = {i for f in faces for i in f}
print("TOPOLOGY", len(indices), min(indices), max(indices))
if indices != set(range(photo.HEAD_VERTICES)):
    raise RuntimeError("Expected the 24,049 vertex LOD0 head first")
mesh = bpy.data.meshes.new("Reed03 LOD0")
xyz = [source.matrix_world @ m.vertices[i].co for i in range(photo.HEAD_VERTICES)]
mesh.from_pydata(xyz, [], faces)
mesh.update()
for obj in list(s.objects):
    bpy.data.objects.remove(obj, do_unlink=True)
head = bpy.data.objects.new("head_lod0_mesh", mesh)
s.collection.objects.link(head)
for face in mesh.polygons:
    face.use_smooth = True
bpy.context.view_layer.update()
s.render.engine = "CYCLES"
s.cycles.samples = 6
s.render.film_transparent = True
s.render.resolution_percentage = 100
s.world = bpy.data.worlds.new("Ambient")
s.world.color = (0.36, 0.36, 0.36)
for loc, power in [((-1, -1.25, 2.9), 50), ((1, -0.4, 2.1), 15)]:
    lamp = bpy.data.lights.new("Study", "AREA")
    lamp.energy = power
    lamp.size = 1
    ob = bpy.data.objects.new("Study", lamp)
    s.collection.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (
        (Vector((0, 0, 1.7)) - ob.location).to_track_quat("-Z", "Y").to_euler()
    )
result = {}
for name, record in json.loads((root / "marks.json").read_text()).items():
    path = (
        root.parent.parent / "references/characters/marcus/portrait.png"
        if name == "portrait"
        else out / "three_quarter.png"
    )
    cam = pm.add_photo(bpy.context, str(path), head)
    w, h = pm.photo_size(cam)
    marks = {
        k: [v * w / record["width"] for v in xy] for k, xy in record["points"].items()
    }
    pm.set_points(cam, marks)
    for key in ["SOLVE", "KEEP"]:
        s.mfb_photo.lens = key
        if key == "KEEP":
            cam.data.lens = 85
        print(name, key, pm.solve(bpy.context, cam))
        bpy.context.view_layer.update()

        def pixel(point, cam=cam, w=w, h=h):
            a = world_to_camera_view(s, cam, point)
            return [round(a.x * w, 2), round((1 - a.y) * h, 2)]

        projected = {k: pixel(xyz[photo.VERTEX[k]]) for k in marks}
        fit = cam[pm.PROP_FIT]
        result[name + key] = {
            "width": w,
            "height": h,
            "px": fit["error_px"],
            "worst": fit["worst"],
            "lens": cam.data.lens,
            "projected": projected,
            "marks": marks,
            "matrix": [list(row) for row in cam.matrix_world],
        }
        print(
            "DELTA",
            [
                (k, *(round(a - b) for a, b in zip(projected[k], marks[k])))
                for k in marks
            ],
        )
    s.render.filepath = str(out / (name + "-clay.png"))
    bpy.ops.render.render(write_still=True)
(out / "results.json").write_text(json.dumps(result, indent=2))
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "Reed03-photo-match.blend"))
