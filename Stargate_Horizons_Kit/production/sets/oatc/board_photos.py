"""Render four original, temporary case photographs from H without saving the scene."""

from pathlib import Path

import bpy
from mathutils import Vector

scene = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "I"
out.mkdir(exist_ok=True)


def point(x, y, z):
    return Vector((x - 105, 80 - y, z)) * 0.3048


data = bpy.data.cameras.new("Print camera")
cam = bpy.data.objects.new("Print camera", data)
scene.collection.objects.link(cam)
scene.camera = cam
data.lens = 47
scene.cycles.samples = 14
scene.render.resolution_percentage = 100
scene.render.resolution_x = 392
scene.render.resolution_y = 508
scene.view_settings.exposure += 0.8
for i, (eye, aim) in enumerate(
    [
        ((44, 82, 6.2), (41.21, 78.5, 3.55)),
        ((18, 92, 6), (13.34, 94, 3.55)),
        ((21.1, 84.8, 4.68), (21.75, 84.15, 2.65)),
        ((18.3, 81.7, 4.25), (18.49, 79.3, 3.52)),
    ]
):
    cam.location = point(*eye)
    cam.rotation_euler = (
        (point(*aim) - cam.location).to_track_quat("-Z", "Y").to_euler()
    )
    scene.render.filepath = str(out / f"Print{i}.png")
    bpy.ops.render.render(write_still=True)
