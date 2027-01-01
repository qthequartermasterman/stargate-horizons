"""Compare two mobile case board positions on the approved G floor."""

from math import pi, radians
from pathlib import Path

import bpy
from mathutils import Vector

scene = bpy.context.scene
assert (
    "G • Displays" in bpy.data.collections and "H • Marks" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "H"
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(name):
    c = bpy.data.collections.new("H • " + name)
    scene.collection.children.link(c)
    return c


marks = group("Marks")
cams = group("Coverage")


def add(col, name, xyz, data=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.location = pos(*xyz)
    return o


fig = bpy.data.collections["15 • Scale figures"]
fig.hide_render = fig.hide_viewport = True
# Copy the neutral standing mannequin, keeping the seated marks available in G.
for who, x, y, angle in [
    ("Marcus", 32.4, 75.55, -144),
    ("Maya", 38.2, 75.55, -138),
    ("Elena", 34.8, 83.45, -44),
    ("Owen", 40.6, 83.45, -39),
]:
    root = add(marks, "MARK • " + who, (x, y, 0.022))
    root.empty_display_size = 0.15
    root.rotation_euler.z = radians(angle) - pi
    for src in fig.objects:
        if src.name.split(".")[0] != "Investigator":
            continue
        o = src.copy()
        o.name = "Stand-in • " + who
        marks.objects.link(o)
        o.parent = root
        o.location = src.location - pos(34, 75.2)
    assert root.children
boards = []
for i, y in enumerate([78, 89]):
    b = scene.objects["MOVE • Board " + str(y)]
    boards.append(b)
    panel = next(
        o for o in b.children if o.name.startswith(("Insert • map", "Insert • sample"))
    )
    panel.data = panel.data.copy()
    m = panel.data.materials[0].copy()
    m.name = ["H • Timeline", "H • Inventory"][i]
    panel.data.materials[0] = m
    nodes = m.node_tree.nodes
    tex = next(n for n in nodes if n.type == "TEX_IMAGE")
    tex.image = bpy.data.images.load(str(out / f"board{i}.png"))
    tex.image.pack()
    nodes.get("Principled BSDF").inputs["Emission Strength"].default_value = 0


def camera(name, eye, aim, lens):
    d = bpy.data.cameras.new(name)
    d.lens = lens
    d.clip_end = 170000
    o = add(cams, name, eye, d)
    o.rotation_euler = (pos(*aim) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


wide = camera("43_Floor", (24.5, 88, 9.4), (39.7, 79.6, 3.3), 22)
reverse = camera("44_Denver", (55, 79.5, 5.25), (36, 79.5, 4), 32)
board = camera("45_Boards", (36, 79.5, 5.35), (50, 79.5, 4.05), 23)
side = camera("46_Table", (46, 87.6, 5.2), (36, 79, 3.8), 25)
clean = camera("47_Inserts", (41, 79.5, 5.1), (50.5, 74, 4.55), 44)


def render(cam, suffix=""):
    scene.camera = cam
    scene.render.resolution_percentage = 50
    scene.cycles.samples = 10
    scene.render.filepath = str(out / (cam.name + suffix + ".png"))
    bpy.ops.render.render(write_still=True)


for cam in (reverse, wide, board):
    render(cam, "-original")
for b, y, angle in zip(boards, [74, 85], [18, -18]):
    b.location = pos(50.5, y)
    b.rotation_euler.z = radians(angle)
scene.camera = reverse
scene.render.filepath = "//frame_"
scene.render.resolution_percentage = 100
scene.cycles.samples = 24
marks.hide_render = True
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-H.blend"))
marks.hide_render = False
for cam in (reverse, wide, board, side):
    render(cam)
marks.hide_render = True
for cam in (clean, reverse):
    render(cam, "-clear")
