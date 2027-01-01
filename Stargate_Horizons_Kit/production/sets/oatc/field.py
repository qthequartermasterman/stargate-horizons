"""Stage the open bay behind the approved cluster without changing its desks."""

from math import radians
from pathlib import Path

import bpy
from mathutils import Vector

scene = bpy.context.scene
assert scene.camera.name == "35_Four", "Load OATC-Cluster.blend"
out = Path(__file__).resolve().parent / "build" / "F"
out.mkdir(exist_ok=True)
ft = 0.3048


def point(x, y, z=0):
    return Vector(((x - 105) * ft, (80 - y) * ft, z * ft))


def group(name):
    col = bpy.data.collections.new("F • " + name)
    scene.collection.children.link(col)
    return col


def add(col, name, data, loc):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.location = loc
    return o


cart = group("Field cart")
board = group("Route board")
cameras = group("Camera tests")
base = add(cart, "MOVE • Field cart", None, point(10.8, 94))
base.empty_display_size = 0.35
wood = bpy.data.materials["Oak veneer"]
metal = bpy.data.materials["Powder coat"]
black = bpy.data.materials["Charcoal polymer"]
rubber = bpy.data.materials["Rubber"]
chrome = bpy.data.materials["Chrome"]
tan = bpy.data.materials["Kraft"]
fabric = bpy.data.materials["Upholstery"]
blue = bpy.data.materials["Navy"]
green = bpy.data.materials["Indicator"]


def block(name, x, y, z, w, d, h, mat, r=0.018):
    data = bpy.data.meshes.new(name)
    data.from_pydata(
        [
            (i * w * ft / 2, j * d * ft / 2, k * h * ft / 2)
            for i in (-1, 1)
            for j in (-1, 1)
            for k in (-1, 1)
        ],
        [],
        [
            (0, 1, 3, 2),
            (4, 6, 7, 5),
            (0, 4, 5, 1),
            (2, 3, 7, 6),
            (0, 2, 6, 4),
            (1, 5, 7, 3),
        ],
    )
    data.materials.append(mat)
    o = add(cart, name, data, Vector((x, -y, z + h / 2)) * ft)
    o.parent = base
    bevel = o.modifiers.new("Edges", "BEVEL")
    bevel.width = r * ft
    bevel.segments = 3
    bevel.harden_normals = True
    return o


block("Packing surface", 0, 0, 2.93, 8, 2.85, 0.18, wood, 0.04)
block("Frame", 0, 0, 2.75, 7.76, 2.65, 0.18, metal)
block("Shelf", 0, 0, 0.5, 7.76, 2.65, 0.16, metal)
for x in (-3.77, 3.77):
    for y in (-1.22, 1.22):
        block("Upright", x, y, 0.32, 0.14, 0.14, 2.48, metal)
        wheel = scene.objects["Locking caster"].copy()
        cart.objects.link(wheel)
        wheel.parent = base
        wheel.location = Vector((x, -y, 0.23)) * ft
# Four separate cases with tape IDs. Keep the center of the worktop free.
for i, x in enumerate([-2.8, -0.94, 0.94, 2.8]):
    block("Field kit", x, 0, 0.66, 1.72, 2.25, 1.38, black, 0.093)
    block("Weather seal", x, 0, 2.04, 1.73, 2.26, 0.09, rubber)
    block("Cap", x, 0, 2.13, 1.72, 2.25, 0.32, black, 0.06)
    for side in [-1, 1]:
        for dx in [-0.6, 0.6]:
            block("Latch", x + dx, side * 1.16, 1.89, 0.2, 0.1, 0.38, chrome)
        block(
            "Tape ID",
            x,
            side * 1.143,
            1.82,
            0.63,
            0.046,
            0.17,
            [tan, blue, chrome, tan][i],
        )
        block("Grip", x, side * 1.18, 1.28, 0.84, 0.16, 0.21, rubber)
        for j in range(i + 1):
            block(
                "Index", x - 0.19 + 0.11 * j, side * 1.17, 1.84, 0.05, 0.02, 0.12, black
            )
block("Charging cradle", -2.94, 0.15, 3.11, 1.39, 1.07, 0.19, black)
for i in range(4):
    x = -3.42 + 0.32 * i
    block("Battery", x, 0.15, 3.3, 0.26, 0.66, 0.37, metal)
    block("Charge light", x, -0.394, 3.245, 0.11, 0.036, 0.013, green, 0.003)
block("Canvas bag", 2.54, 0.12, 3.11, 2.09, 1.23, 1.05, fabric, 0.19)
for side in [-1, 1]:
    block("Pocket", 2.54, 0.12 + side * 0.6, 3.18, 1.01, 0.17, 0.66, blue, 0.065)
    for dx in [-0.61, 0.61]:
        block(
            "Webbing", 2.54 + dx, 0.12 + side * 0.608, 3.17, 0.126, 0.064, 0.95, black
        )
        block(
            "Handle riser", 2.54 + dx, 0.12 + side * 0.18, 4.1, 0.13, 0.12, 0.34, black
        )
    block("Handle", 2.54, 0.12 + side * 0.18, 4.36, 1.32, 0.13, 0.11, black)
block("Patch", 2.54, -0.574, 3.45, 0.58, 0.026, 0.24, tan)
# Reuse the mobile board's own local coordinate system and packed graphics.
source = scene.objects["MOVE • Board 78"]
root = add(board, "MOVE • Route board", None, point(19.1, 96.7))
root.rotation_euler.z = radians(-80)
for child in source.children:
    o = child.copy()
    board.objects.link(o)
    o.parent = root
    if child.name.startswith("Insert • map"):
        o.data = child.data.copy()
        o.data.materials[0] = bpy.data.materials["Print • map"]


def shot(name, eye, look, lens):
    data = bpy.data.cameras.new(name)
    o = add(cameras, name, data, point(*eye))
    o.rotation_euler = (point(*look) - o.location).to_track_quat("-Z", "Y").to_euler()
    data.clip_end = 170000
    data.lens = lens
    return o


overview = shot("37_Bay", (32, 86, 9.22), (14, 86, 2.95), 18)
detail = shot("38_Kit", (23.8, 86.8, 5.45), (13.7, 94, 3.28), 26)
reverse = shot("39_Reverse", (25.3, 69.3, 7.2), (14, 86, 3.35), 24)
scene.camera = overview
figures = bpy.data.collections["15 • Scale figures"]
figures.hide_render = True
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-F.blend"))
scene.render.resolution_percentage = 50
scene.cycles.samples = 10
for cam in (overview, detail, reverse, scene.objects["36_Conversation"]):
    scene.camera = cam
    figures.hide_render = cam == detail
    for enabled in [True, False] if cam in [overview, reverse] else [True]:
        cart.hide_render = board.hide_render = not enabled
        scene.render.filepath = str(
            out / (cam.name + ("" if enabled else "-empty") + ".png")
        )
        bpy.ops.render.render(write_still=True)
