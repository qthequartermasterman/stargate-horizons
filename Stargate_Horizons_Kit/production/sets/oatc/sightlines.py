"""Check seated visibility in the approved F layout without saving changes."""

from pathlib import Path

import bpy
from mathutils import Vector

scene = bpy.context.scene
assert "MOVE • Field cart" in scene.objects, "Load OATC-F.blend"
figures = bpy.data.collections["15 • Scale figures"]
figures.hide_render = False
scene.render.resolution_percentage = 50
scene.cycles.samples = 12
out = Path(__file__).resolve().parent / "build" / "F"


def render(camera):
    scene.camera = camera
    scene.render.filepath = str(out / (camera.name + ".png"))
    bpy.ops.render.render(write_still=True)


for name, x in [("Marcus", 10), ("Maya", 19)]:
    data = bpy.data.cameras.new(name)
    data.lens = 40
    data.clip_end = 170000
    cam = bpy.data.objects.new("From-" + name, data)
    scene.collection.objects.link(cam)
    cam.location = Vector((x - 105, 80 - 73.95, 4.27)) * 0.3048
    cam.rotation_euler = Vector((0, -1, -0.045)).to_track_quat("-Z", "Y").to_euler()
    for part in figures.objects:
        part.hide_render = part.name.split(".")[0] == name
    render(cam)

for part in figures.objects:
    part.hide_render = False
for name in ("15_DeskView", "20_Desk"):
    render(scene.objects[name])
