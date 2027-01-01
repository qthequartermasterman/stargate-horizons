"""Dress the H boards and rig episode props. All local dimensions in feet."""

from math import cos, radians, sin
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "H • Coverage" in bpy.data.collections
    and "I • Controls" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "I"
ft = 0.3048
rng = Random(45)


def group(name):
    c = bpy.data.collections.new("I • " + name)
    s.collection.children.link(c)
    return c


controls = group("Controls")
smart = group("Smart board")
writing = group("Marker strokes")


def add(name, parent, xyz, data=None, col=controls):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    o.location = Vector(xyz) * ft
    if not data:
        o.empty_display_size = 0.066
    return o


def attach(o, parent):
    world = o.matrix_world.copy()
    o.parent = parent
    o.matrix_world = world


def bundle(parent, name, anchor, parts):
    handle = add("PROP • " + name, parent, anchor.location / ft)
    bpy.context.view_layer.update()
    for o in parts:
        attach(o, handle)
    return handle


table = s.objects["MOVE • Review table"]
loose = [o for o in table.children if o.location.z > 3 * ft]
bins = [o for o in loose if o.name.startswith("Evidence bin")]
folders = [o for o in loose if o.name.startswith("Folder")]
markers = [o for o in loose if o.name.startswith("Marker")]
assert (len(bins), len(folders), len(markers)) == (2, 4, 3)
for i, o in enumerate(markers):
    bundle(table, "Marker " + str(i + 1), o, [o])
for i, o in enumerate(folders):
    parts = [p for p in loose if (p.location - o.location).xy.length < 0.05 * ft]
    assert len(parts) == 3
    h = bundle(table, "Folder " + str(i + 1), o, parts)
    bpy.context.view_layer.update()
    report = next(p for p in parts if p.name.startswith("Report"))
    bundle(h, "Report " + str(i + 1), report, [p for p in parts if p != o])
for i, o in enumerate(bins):
    parts = [
        p
        for p in loose
        if abs(p.location.x - o.location.x) < 1.2 * ft and p.parent == table
    ]
    assert len(parts) == 30
    h = bundle(table, "Bin " + str(i + 1), o, parts)
    bpy.context.view_layer.update()
    lid = next(p for p in parts if p.name.startswith("Lid"))
    bundle(
        h,
        "Lid " + str(i + 1),
        lid,
        [p for p in parts if p.name.startswith(("Lid", "Seal"))],
    )
assert all(p.parent != table for p in loose)
boards = [s.objects["MOVE • Board " + str(y)] for y in [78, 89]]
device = add("MOVE • Smart board", None, (-56, -14, 0), col=smart)
device.rotation_euler.z = radians(-34)
for o in boards[0].children:
    if o.name.startswith(("Mobile frame", "Rail", "Foot", "Rod")):
        copy = o.copy()
        smart.objects.link(copy)
        copy.parent = device
        if o.name.startswith("Mobile"):
            copy.data = o.data.copy()
            copy.data.materials[0] = bpy.data.materials["Charcoal polymer"]


def image_node(m):
    return next(n for n in m.node_tree.nodes if n.type == "TEX_IMAGE")


panel = next(o for o in boards[0].children if o.name.startswith("Insert • map"))
screen = panel.copy()
screen.data = panel.data.copy()
smart.objects.link(screen)
screen.parent = device
screen.name = "Touch display"
screen.location = Vector((-0.101, 0, 4.59)) * ft
screen.scale = (6.94 / 4.33, 3.9 / 2.49, 1)
mat = bpy.data.materials["Print • map"].copy()
mat.name = "I • Map and signal"
screen.data.materials[0] = mat
nt = mat.node_tree
first = image_node(mat)
second = nt.nodes.new("ShaderNodeTexImage")
second.image = image_node(bpy.data.materials["Print • sample"]).image
mix = nt.nodes.new("ShaderNodeMixRGB")
for i, n in enumerate([first, second]):
    nt.links.new(n.outputs[0], mix.inputs[i + 1])
bs = nt.nodes.get("Principled BSDF")
for key in ["Base Color", "Emission Color"]:
    nt.links.new(mix.outputs[0], bs.inputs[key])
device["Signal view"] = 0.0
device.id_properties_ui("Signal view").update(
    min=0, max=1, description="0 map, 1 signal plot"
)
driver = mix.inputs[0].driver_add("default_value").driver
driver.type = "AVERAGE"
v = driver.variables.new()
v.type = "SINGLE_PROP"
v.targets[0].id = device
v.targets[0].data_path = '["Signal view"]'
# Pen paths use a 4 by 6 grid, from the top left.
glyph = {
    "W": "0016233640",
    "A": "062046 1444",
    "B": "060030413224 243445362606",
    "C": "4130100105163645",
    "D": "06003041453606",
    "E": "40000646 0333",
    "F": "400006 0333",
    "G": "41301001051636454333",
    "H": "0006 4046 0343",
    "I": "0040 2026 0646",
    "K": "0006 400346",
    "L": "000646",
    "M": "0600234046",
    "N": "06004640",
    "O": "103041453616050110",
    "P": "06003041423303",
    "R": "06003041423303 2346",
    "S": "413010010213334445361605",
    "T": "0040 2026",
    "U": "000516364540",
    "V": "002640",
    "Y": "002340 2326",
    "0": "103041453616050110",
    "1": "022026",
    "2": "0110304142230646",
    "3": "0030414233233344453606",
    "4": "3036 300444",
    "8": "103041422304051636454423020110",
    "9": "36454130100112033342",
    "?": "01103041422324 2526",
    ":": "1112 1415",
    "-": "0343",
}


def stroke(parent, pts, color="Navy"):
    data = bpy.data.curves.new("Dry marker", "CURVE")
    data.dimensions = "3D"
    data.bevel_depth = 0.012 * ft
    data.bevel_resolution = 1
    data.materials.append(bpy.data.materials[color])
    line = data.splines.new("POLY")
    line.points.add(len(pts) - 1)
    for p, (x, z) in zip(line.points, pts):
        p.co = (0, -x * ft, z * ft, 1)
    add("Ink", parent, (0, 0, 0), data, writing)


def words(parent, x, z, text, h, color="Navy"):
    for ch in text:
        if ch != " ":
            dz = rng.uniform(-0.018, 0.018)
            for path in glyph[ch].split():
                stroke(
                    parent,
                    [
                        (
                            x + (int(a) + 0.13 * (6 - int(b))) * h / 6,
                            z + dz - int(b) * h / 6,
                        )
                        for a, b in zip(path[::2], path[1::2])
                    ],
                    color,
                )
        x += h * 0.99


for i, b in enumerate(boards):
    items = list(b.children)
    old = next(
        o for o in items if o.name.startswith(("Insert • map", "Insert • sample"))
    )
    items.remove(old)
    bpy.data.objects.remove(old, do_unlink=True)
    for j, o in enumerate(
        sorted(
            (q for q in items if q.name.startswith("Insert • form")),
            key=lambda q: q.name,
        )
    ):
        magnet = min(
            (q for q in items if q.name.startswith("Magnet")),
            key=lambda q: (q.location - o.location - Vector((0, 0, 0.55 * ft))).length,
        )
        if j in (1, 2):
            o.data = o.data.copy()
            m = o.data.materials[0].copy()
            m.name = f"Print • Still {i}-{j}"
            tex = image_node(m)
            tex.image = bpy.data.images.load(str(out / f"Print{2 * i + j - 1}.png"))
            tex.image.pack()
            o.data.materials[0] = m
            o.name = f"Photo {i}-{j}"
        h = bundle(b, f"Board {i + 1} card {j + 1}", o, [o, magnet])
        h.rotation_euler.x = radians([2, -3, 2, -1][j])
    ink = add("MOVE • Writing " + str(i + 1), b, (-0.145, 0, 0), col=writing)
    words(ink, -0.89, 6.17, ["DOCK 2", "RELAY ?"][i], 0.4)
    stroke(ink, [(-0.91, 5.62), (0.8, 5.65), (2.96, 5.6)])
    words(ink, -0.8, 5.26, ["08:12", "POWER"][i], 0.29)
    words(ink, 1.69, 5.26, ["09:03", "OK"][i], 0.29)
    stroke(ink, [(0.72, 5.12), (1.45, 5.08), (1.29, 5.21), (1.45, 5.08), (1.28, 4.97)])
    words(ink, -0.52, 4.49, ["PICKUP ?", "SIGNAL ?"][i], 0.36, "Red seal")
    stroke(
        ink,
        [
            (
                0.95 + 1.95 * cos(t * 0.1),
                4.28 + 0.55 * sin(t * 0.1) + 0.04 * cos(t * 0.3),
            )
            for t in range(65)
        ],
        "Red seal",
    )
    words(ink, -0.68, 3.61, ["CALL DRIVER", "CHECK LOG"][i], 0.25)


def shot(name, eye, aim, lens):
    d = bpy.data.cameras.new(name)
    d.lens = lens
    d.clip_end = 170000
    cam = add(name, None, (eye[0] - 105, 80 - eye[1], eye[2]), d, controls)
    cam.rotation_euler = (
        (Vector((aim[0] - 105, 80 - aim[1], aim[2])) * ft - cam.location)
        .to_track_quat("-Z", "Y")
        .to_euler()
    )
    return cam


wide = shot("48_All", (29, 79, 6.55), (49, 84, 4), 22)
left = shot("49_Dock", (41, 77.1, 5.1), (50.5, 74, 4.55), 42)
right = shot("50_Relay", (41, 81.9, 5.1), (50.5, 85, 4.55), 42)
detail = shot("51_Smart", (41, 88.5, 5.1), (49, 94, 4.5), 39)
s.camera = wide
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-I.blend"))
s.render.resolution_percentage = 50
s.cycles.samples = 10
for cam, signal in [
    (left, 0),
    (right, 0),
    (wide, 0),
    (detail, 0),
    (s.objects["44_Denver"], 0),
    (detail, 1),
]:
    s.camera = cam
    bpy.data.collections["H • Marks"].hide_render = cam.name != "44_Denver"
    device["Signal view"] = float(signal)
    device.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + ("-signal" if signal else "") + ".png"))
    bpy.ops.render.render(write_still=True)
