"""Compare parallel, opposed and close pairs without overwriting the E master."""

import math
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

scene = bpy.context.scene
assert scene.camera.name == "23_Team", "Open the original OATC-E.blend first"
out = Path(__file__).resolve().parent / "build" / "facing"
out.mkdir(exist_ok=True)
ft = 0.3048


def xyz(x, y, z=0):
    return Vector(((x - 105) * ft, (80 - y) * ft, z * ft))


def camera(name, eye, aim, lens):
    data = bpy.data.cameras.new(name)
    cam = bpy.data.objects.new(name, data)
    scene.collection.objects.link(cam)
    cam.location = xyz(*eye)
    cam.rotation_euler = (xyz(*aim) - cam.location).to_track_quat("-Z", "Y").to_euler()
    data.clip_end = 170000
    data.lens = lens
    return cam


wide = camera("35_Four", (30, 82, 9.1), (14.5, 78, 2.8), 21)
blocking = camera("36_Conversation", (32, 84, 7.3), (14.5, 78, 3.1), 21)
figures = bpy.data.collections["15 • Scale figures"]
figures.hide_viewport = False
# Use identical seated marks for both comparisons, duplicating only the scale figures.
for original, copy in [("Marcus", "Maya"), ("Owen", "Elena")]:
    for part in list(figures.objects):
        if part.name.split(".")[0] == original:
            other = part.copy()
            other.name = copy
            figures.objects.link(other)
            other.location.x += (9 if copy == "Maya" else -9) * ft
bpy.context.view_layer.update()
desks = {}
for name, x, y in [
    ("Marcus", 10, 72),
    ("Maya", 19, 72),
    ("Elena", 10, 84),
    ("Owen", 19, 84),
]:
    groups = ["Desk • " + name, "Desk equipment • " + name, "Chair • " + name]
    if name == "Owen":
        groups.append("Owen • hardware")
    parts = [
        o
        for group in groups
        for o in bpy.data.collections["E • " + group].objects
        if o.parent is None
    ]
    parts.extend(o for o in figures.objects if o.name.split(".")[0] == name)
    desks[name] = (x, y, [(o, o.matrix_basis.copy()) for o in parts])


def layout(facing, gap):
    for x, y, parts in desks.values():
        offset = (gap + 3) / 2
        center = 78 + (-offset if y == 72 else offset)
        turn = math.pi if facing and y == 72 else 0
        transform = (
            Matrix.Translation(xyz(x, center))
            @ Matrix.Rotation(turn, 4, "Z")
            @ Matrix.Translation(-xyz(x, y))
        )
        for part, original in parts:
            part.matrix_basis = transform @ original
    bpy.context.view_layer.update()


def render(label, cam, scale=False):
    scene.camera = cam
    figures.hide_render = not scale
    scene.render.resolution_percentage = 50
    scene.cycles.samples = 9
    scene.render.filepath = str(out / (label + "-" + cam.name + ".png"))
    bpy.ops.render.render(write_still=True)


bpy.context.preferences.filepaths.save_version = 0
for label, gap in [("Facing", 9), ("Cluster", 0.5), ("Parallel", 9)]:
    layout(label != "Parallel", gap)
    scene.camera = wide
    scene.render.resolution_percentage = 100
    scene.render.filepath = "//frame_"
    scene.cycles.samples = 24
    figures.hide_render = True
    if label != "Parallel":
        bpy.ops.wm.save_as_mainfile(filepath=str(out / ("OATC-" + label + ".blend")))
    render(label, wide)
    render(label, blocking, True)
    if label != "Parallel":
        render(label, scene.objects["23_Team"])
