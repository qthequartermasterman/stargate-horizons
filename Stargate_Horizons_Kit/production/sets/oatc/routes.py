"""Render a registered overhead plate for the route study without saving changes."""
from pathlib import Path
import bpy

s = bpy.context.scene
assert "MOVE • Smart board" in s.objects
cam = s.objects["06_Overview"]
s.camera = cam
cam.data.ortho_scale = 216 * 0.3048
cam.data.clip_start = (240 - 7.3) * 0.3048
s.render.resolution_x, s.render.resolution_y = 1944, 1494
s.render.resolution_percentage = 100
s.cycles.samples = 5
s.render.filepath = str(Path(__file__).resolve().parent / "build/I/Routes.png")
bpy.ops.render.render(write_still=True)
