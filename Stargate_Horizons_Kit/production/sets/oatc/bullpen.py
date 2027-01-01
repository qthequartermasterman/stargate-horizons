"""Dress the Plan D west bullpen. Run in Blender 5.3 with D loaded."""

import math
import random
import sys
from pathlib import Path

import bpy
from mathutils import Vector

S = bpy.context.scene
root = Path(__file__).resolve().parent / "build"
out = root / "E"
assert S.camera.name == "21_Lounge" and (out / "map.png").exists(), (
    "Load OATC-D.blend and generate the graphics first"
)
rng = random.Random(47)
ft = 0.3048


def p(x, y, z):
    return Vector(((x - 105) * ft, (80 - y) * ft, z * ft))


def group(name):
    global col
    col = bpy.data.collections.new("E • " + name)
    S.collection.children.link(col)


def make(name, data, xyz):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.location = xyz
    return o


def mesh(name, verts, faces, m):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.materials.append(m)
    data.update()
    return data


def material(name, rgb, rough=0.5, metal=0, emit=0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.diffuse_color = (*rgb, 1)
    s = m.node_tree.nodes.get("Principled BSDF").inputs
    s["Base Color"].default_value = (*rgb, 1)
    s["Roughness"].default_value = rough
    s["Metallic"].default_value = metal
    if emit:
        s["Emission Color"].default_value = (*rgb, 1)
        s["Emission Strength"].default_value = emit
    return m


def surface(name, dark, bright, scale, rough=0.5, metal=0):
    m = material(name, dark, rough, metal)
    nt = m.node_tree
    bs = nt.nodes.get("Principled BSDF")
    coord = nt.nodes.new("ShaderNodeTexCoord")
    stretch = nt.nodes.new("ShaderNodeVectorMath")
    stretch.operation = "MULTIPLY"
    stretch.inputs[1].default_value = scale
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 1
    noise.inputs["Detail"].default_value = 5
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    for el, c, v in zip(ramp.color_ramp.elements, [dark, bright], [0.28, 0.74]):
        el.color = (*c, 1)
        el.position = v
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.23
    bump.inputs["Distance"].default_value = 0.0008
    for a, b in [
        (coord.outputs["Object"], stretch.inputs[0]),
        (stretch.outputs[0], noise.inputs["Vector"]),
        (noise.outputs[0], ramp.inputs[0]),
        (ramp.outputs[0], bs.inputs["Base Color"]),
        (noise.outputs[0], bump.inputs["Height"]),
        (bump.outputs[0], bs.inputs["Normal"]),
    ]:
        nt.links.new(a, b)
    return m


ink = material("Charcoal polymer", (0.015, 0.019, 0.024), 0.42)
rubber = material("Rubber", (0.007, 0.009, 0.011), 0.78)
grey = material("Powder coat", (0.105, 0.119, 0.127), 0.4, 0.32)
ceramic = material("Porcelain", (0.8, 0.75, 0.64), 0.25)
steel = material("Chrome", (0.4, 0.43, 0.45), 0.25, 0.85)
blue = material("Navy", (0.035, 0.09, 0.145))
red = material("Red seal", (0.56, 0.03, 0.012))
manila = material("Kraft", (0.63, 0.39, 0.19))
brass = material("Brass", (0.59, 0.29, 0.089), 0.32, 0.65)
yellow = material("Note", (0.89, 0.68, 0.17))
paper = material("Paper", (0.88, 0.855, 0.79))
teal = material("ESD", (0.028, 0.235, 0.21))
warm = material("Task light", (1, 0.72, 0.42), emit=8)
green = material("Indicator", (0.12, 0.75, 0.56), emit=2)
wood = surface(
    "Oak veneer", (0.17, 0.073, 0.032), (0.49, 0.28, 0.135), (3, 84, 45), 0.37
)
alloy = surface(
    "Brushed steel", (0.23, 0.24, 0.25), (0.56, 0.56, 0.56), (2, 480, 125), 0.31, 0.8
)
fabric = surface(
    "Upholstery", (0.013, 0.014, 0.018), (0.077, 0.085, 0.09), (290, 200, 245), 0.85
)
leaves = [
    material("Foliage", c)
    for c in [(0.036, 0.12, 0.037), (0.125, 0.24, 0.043), (0.02, 0.071, 0.03)]
]


def texture(key):
    m = material("Print • " + key, (0.15, 0.24, 0.33), 0.4)
    nt = m.node_tree
    node = nt.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(str(out / (key + ".png")))
    node.image.pack()
    bs = nt.nodes.get("Principled BSDF").inputs
    nt.links.new(node.outputs[0], bs["Base Color"])
    if not key.startswith("form"):
        bs["Emission Strength"].default_value = 1.4
        nt.links.new(node.outputs[0], bs["Emission Color"])
    return m


prints = {
    k: texture(k)
    for k in ["map", "sample", "ledger", "notes", "trace"]
    + [f"form{i}" for i in range(5)]
}
cache = {}


def solid(name, x, y, z, w, d, h, m, r=0.0, angle=0):
    key = (w, d, h, m)
    if key not in cache:
        cache[key] = mesh(
            name,
            [
                (i * w * ft / 2, j * d * ft / 2, k * h * ft / 2)
                for i in (-1, 1)
                for j in (-1, 1)
                for k in (-1, 1)
            ],
            [
                (0, 1, 3, 2),
                (4, 6, 7, 5),
                (0, 4, 5, 1),
                (2, 3, 7, 6),
                (0, 2, 6, 4),
                (1, 5, 7, 3),
            ],
            m,
        )
    o = make(name, cache[key], p(x, y, z + h / 2))
    o.rotation_euler.z = angle
    if r:
        mod = o.modifiers.new("Roundover", "BEVEL")
        mod.width = r * ft
        mod.segments = 3
        mod.harden_normals = True
    return o


def rod(a, b, r, m, name="Rod", top=1):
    key = ("round", top, m)
    if key not in cache:
        v = [
            (math.cos(i * math.pi / 16) * rr, math.sin(i * math.pi / 16) * rr, z)
            for z, rr in [(-0.5, 1), (0.5, top)]
            for i in range(32)
        ]
        faces = [(i, (i + 1) % 32, (i + 1) % 32 + 32, i + 32) for i in range(32)] + [
            tuple(reversed(range(32))),
            tuple(range(32, 64)),
        ]
        data = cache[key] = mesh(name, v, faces, m)
        for poly in list(data.polygons)[:32]:
            poly.use_smooth = True
    u, v = p(*a), p(*b)
    o = make(name, cache[key], (u + v) * 0.5)
    o.rotation_euler = (v - u).to_track_quat("Z", "Y").to_euler()
    o.scale = (r * ft, r * ft, (v - u).length)
    return o


def cable(points, r=0.012, m=rubber):
    c = bpy.data.curves.new("Flex", "CURVE")
    c.dimensions = "3D"
    c.bevel_depth = r * ft
    c.bevel_resolution = 2
    spl = c.splines.new("BEZIER")
    spl.bezier_points.add(len(points) - 1)
    for bp, xyz in zip(spl.bezier_points, points):
        bp.co = p(*xyz)
        bp.handle_right_type = bp.handle_left_type = "AUTO"
    c.materials.append(m)
    make("Flex", c, (0, 0, 0))


def graphic(key, x, y, z, w, h, plane="front", angle=0):
    # Local XY plane, with the printed side facing the camera or the ceiling.
    v = [
        (i * w * ft / 2, j * h * ft / 2, 0)
        for i, j in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]
    data = mesh(key, v, [(0, 1, 2, 3)], prints[key])
    uv = data.uv_layers.new()
    for pt, co in zip(uv.data, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        pt.uv = co
    o = make("Insert • " + key, data, p(x, y, z))
    o.rotation_euler = (0 if plane == "top" else math.pi / 2, 0, angle)
    return o


def file(x, y, z, i=0, h=0.06, angle=0):
    solid("Folder", x, y, z, 0.86, 1.07, h, manila, 0.006, angle)
    solid("Report", x, y, z + h, 0.73, 0.94, 0.019, paper, 0.003, angle)
    graphic("form" + str(i), x, y, z + h + 0.021, 0.72, 0.93, "top", angle)


def cup(x, y, z, m=ceramic):
    rod((x, y, z), (x, y, z + 0.34), 0.14, m, "Mug", 1.12)
    rod((x, y, z + 0.341), (x, y, z + 0.344), 0.137, rubber, "Coffee")
    cable(
        [(x + 0.13, y, z + 0.04), (x + 0.258, y, z + 0.17), (x + 0.14, y, z + 0.29)],
        0.025,
        m,
    )


def plant(x, y, z, size):
    rod((x, y, z), (x, y, z + 0.21 * size), 0.087 * size, grey, "Planter", 1.22)
    rod((x, y, z + 0.21 * size), (x, y, z + 0.211 * size), 0.102 * size, rubber, "Soil")
    for i in range(28):
        a = i * 2.4
        h = rng.uniform(0.33, 0.96)
        u, v = math.cos(a) * size, math.sin(a) * size
        r = 0.33 * (1.25 - h)
        rod(
            (x, y, z + 0.2 * size),
            (x + u * r, y + v * r, z + size * h),
            0.004 * size,
            leaves[0],
            "Stem",
        )
        verts = []
        for j in range(7):
            t = j / 6
            for side in (-1, 0, 1):
                d = r + t * 0.2
                q = math.sin(math.pi * t)
                verts.append(
                    p(
                        x + u * d + side * 0.047 * q * v,
                        y + v * d - side * 0.047 * q * u,
                        z + size * (h + 0.068 * q - 0.09 * t + 0.017 * abs(side) * q),
                    )
                )
        face = [(i, i + 1, i + 4, i + 3) for i in range(17) if i % 3 != 2]
        make("Leaf", mesh("Leaf", verts, face, rng.choice(leaves)), (0, 0, 0))


def lamp(x, y, z):
    rod((x, y, z), (x, y, z + 0.065), 0.34, ink, "Task lamp")
    a = (x, y, z + 0.065)
    b = (x - 0.28, y, z + 1.12)
    c = (x + 0.54, y, z + 1.67)
    for u, v in [(a, b), (b, c)]:
        rod(u, v, 0.035, grey)
        rod((v[0], v[1] - 0.085, v[2]), (v[0], v[1] + 0.085, v[2]), 0.078, brass)
    end = (x + 0.68, y, z + 1.35)
    rod(c, end, 0.111, ink, "Shade", 2.65)
    rod(end, (x + 0.689, y, z + 1.33), 0.255, warm)
    data = bpy.data.lights.new("Reading light", "AREA")
    data.energy = 4
    data.size = 0.17
    data.color = (1, 0.72, 0.45)
    make("Reading light", data, p(x + 0.7, y, z + 1.29))


def pivot(name, x, y):
    # Keep the drawing coordinates intact while moving each assembly as one object.
    items = list(col.objects)
    parent = make("MOVE • " + name, None, p(x, y, 0))
    parent.empty_display_size = 0.25
    for o in items:
        o.parent = parent
        o.location -= parent.location


def swivel(x, y):
    rod((x, y, 0.28), (x, y, 1.34), 0.092, steel, "Gas lift")
    for k in range(5):
        a = k * 2 * math.pi / 5
        xx, yy = x + math.cos(a), y + math.sin(a)
        rod((x, y, 0.48), (xx, yy, 0.31), 0.07, grey)
        rod((xx - 0.1, yy, 0.17), (xx + 0.1, yy, 0.17), 0.15, ink, "Caster")
    solid("Seat", x, y, 1.29, 1.74, 1.7, 0.29, fabric, 0.13)
    solid(
        "Lumbar", x, y + 0.87, 1.56, 1.65, 0.21, 1.91, fabric, 0.10
    ).rotation_euler.x = 0.11
    for i in [-1, 1]:
        rod((x + i * 0.83, y, 1.32), (x + i * 0.92, y, 2.23), 0.052, grey)
        solid("Arm pad", x + i * 0.92, y, 2.18, 0.21, 0.84, 0.104, ink, 0.05)
        cable(
            [
                (x, y, 1.3),
                (x + i * 0.36, y + 1, 1.43),
                (x + i * 0.61, y + 1.03, 2.6),
                (x + i * 0.65, y + 1.09, 3.26),
            ],
            0.057,
            ink,
        )
    solid("Back rail", x, y + 1.1, 3.22, 1.38, 0.09, 0.12, ink, 0.035)


def monitor(x, y, key, w=2.2):
    h = w * 9 / 16
    solid("Foot", x, y, 2.5, 0.83, 0.58, 0.046, ink, 0.018)
    solid("VESA", x, y - 0.08, 2.54, 0.16, 0.13, 1.24, grey, 0.029)
    solid(
        "Panel", x, y + 0.07, 3.74 - h / 2 - 0.05, w + 0.09, 0.136, h + 0.12, ink, 0.038
    )
    graphic(key, x, y + 0.141, 3.74, w, h)
    solid(
        "Status",
        x + w * 0.44,
        y + 0.142,
        3.74 - h / 2 - 0.035,
        0.045,
        0.008,
        0.012,
        green,
    )
    cable(
        [
            (x, y - 0.06, 3.55),
            (x + 0.23, y - 0.24, 2.74),
            (x + 0.35, y - 1, 2.39),
            (x + 0.38, y - 1, 1.68),
        ]
    )


def station(x, y, name, keys):
    group("Desk • " + name)
    solid(name + " • worktop", x, y, 2.35, 8, 3, 0.15, wood, 0.029)
    solid("Cable trough", x, y - 1.12, 1.57, 7.7, 0.23, 0.77, grey, 0.03)
    for dx in (-3.75, 3.75):
        for dy in (-1.22, 1.22):
            solid("Steel post", x + dx, y + dy, 0.03, 0.16, 0.16, 2.32, grey, 0.019)
    solid("Drawer unit", x - 2.74, y + 0.18, 0.13, 1.62, 2.31, 2.18, grey, 0.035)
    for z, h in [(0.16, 1.01), (1.21, 0.51), (1.76, 0.51)]:
        solid("Drawer", x - 2.74, y + 1.37, z, 1.56, 0.087, h, grey, 0.02)
        solid(
            "Handle", x - 2.74, y + 1.426, z + h - 0.15, 0.64, 0.04, 0.074, ink, 0.009
        )
    group("Chair • " + name)
    swivel(x + 0.03, y + 2.76)
    pivot("Chair • " + name, x + 0.03, y + 2.76)
    group("Desk equipment • " + name)
    for j, key in enumerate(keys):
        monitor(x + (j - (len(keys) - 1) / 2) * 2.38, y - 0.61, key)
    solid("Desk pad", x, y + 0.75, 2.5, 3.26, 1.3, 0.018, ink, 0.008)
    solid("Keyboard", x, y + 0.74, 2.52, 1.58, 0.56, 0.045, grey, 0.017)
    for j in range(5):
        for i in range(15):
            if j == 4 and 4 <= i <= 9:
                continue
            solid(
                "Key",
                x + (i - 7) * 0.102,
                y + 0.74 + (j - 2) * 0.103,
                2.565,
                0.089,
                0.088,
                0.023,
                ink,
            )
    solid("Space", x - 0.05, y + 0.946, 2.565, 0.59, 0.088, 0.023, ink)
    solid("Mouse", x + 1.17, y + 0.74, 2.52, 0.25, 0.405, 0.15, grey, 0.074)
    rod((x - 1.75, y + 0.24, 2.5), (x - 1.75, y + 0.24, 2.88), 0.138, ink, "Pen cup")
    for i in range(5):
        rod(
            (x - 1.75, y + 0.24, 2.8),
            (
                x - 1.75 + rng.uniform(-0.14, 0.14),
                y + 0.24 + rng.uniform(-0.14, 0.14),
                3.1 + rng.random() * 0.16,
            ),
            0.018,
            rng.choice([yellow, blue, red, grey]),
        )


# Replace only the hero bay placeholders in the local D scene.
for o in list(bpy.data.collections["10 • Investigation"].objects):
    y = 80 - o.location.y / ft
    if 65 < y < 97:
        bpy.data.objects.remove(o, do_unlink=True)
figures = bpy.data.collections["15 • Scale figures"]
figures.hide_render = True
figures.hide_viewport = True

station(10, 72, "Marcus", ["notes"])
lamp(6.75, 71.23, 2.5)
cup(8.05, 73, 2.5, blue)
for i in range(4):
    file(
        12.94 + 0.048 * i,
        72.4 + 0.035 * i,
        2.5 + i * 0.103,
        i % 2,
        0.082,
        rng.uniform(-0.17, 0.17),
    )
file(12.03, 71.32, 2.5, 0, 0.026, 0.14)
solid("To sign", 11, 73.16, 2.522, 0.32, 0.32, 0.012, yellow, angle=0.17)
# Framed mountain keepsake, no invented family portraits.
solid(
    "Personal frame",
    8.28,
    71.15,
    2.5,
    0.82,
    0.14,
    0.62,
    walnut := material("Walnut", (0.155, 0.056, 0.026)),
    0.024,
)
solid("Mat", 8.28, 71.23, 2.55, 0.72, 0.022, 0.52, paper)
solid("Dusk", 8.28, 71.245, 2.61, 0.63, 0.012, 0.4, blue)
for i in range(2):
    v = [p(7.97, 71.26 + i * 0.01, 2.61), p(8.59, 71.26 + i * 0.01, 2.61)]
    v.extend(
        p(
            8.59 - j * 0.031,
            71.26 + i * 0.01,
            2.83 - 0.1 * i + 0.06 * math.sin(0.49 * j + i) + rng.random() * 0.028,
        )
        for j in range(21)
    )
    make(
        "Ridgeline",
        mesh("Ridgeline", v, [tuple(range(len(v)))], (grey, ink)[i]),
        (0, 0, 0),
    )
for i in range(3):
    rod(
        (7.36 + i * 0.22, 72.22, 2.5),
        (7.36 + i * 0.22, 72.22, 2.54),
        0.093,
        brass,
        "Challenge coin",
    )

station(19, 72, "Maya", ["ledger", "map"])
for i in range(5):
    x = 15.54 + 0.288 * i
    solid("Binder", x, 71.37, 2.5, 0.268, 1.004, 1.17, (blue, ink)[i % 2], 0.014)
    solid("Spine", x, 71.879, 2.98, 0.21, 0.018, 0.57, paper)
    solid("Index", x, 71.89, 3.39, 0.21, 0.014, 0.092, [red, brass, teal, blue, ink][i])
for i in range(2):
    file(21.38 + i * 0.94, 72.42, 2.5, 1, 0.04)
plant(22.45, 71, 2.5, 1.55)
solid("Calculator", 16.15, 72.68, 2.5, 0.55, 0.8, 0.055, ink, 0.02)
for i in range(4):
    for j in range(5):
        solid(
            "Button",
            15.96 + i * 0.122,
            72.54 + j * 0.105,
            2.558,
            0.084,
            0.079,
            0.026,
            steel if j < 4 else blue,
        )
solid("LCD", 16.15, 72.39, 2.557, 0.44, 0.14, 0.008, teal)

station(10, 84, "Elena", ["sample"])
lamp(6.78, 83.05, 2.5)
file(7.44, 84.85, 2.5, 2, 0.11, -0.15)
solid("Sample rack", 12.32, 84.9, 2.5, 1.12, 0.48, 0.12, grey, 0.018)
for i in range(5):
    x = 11.9 + 0.21 * i
    rod((x, 84.9, 2.62), (x, 84.9, 2.92), 0.082, ceramic, "Specimen")
    rod((x, 84.9, 2.92), (x, 84.9, 3), 0.09, blue if i < 3 else red)
solid("Inspection stage", 12.55, 83.42, 2.5, 1.42, 1.05, 0.125, ink, 0.032)
rod((13, 83.18, 2.62), (13, 83.18, 4), 0.048, steel)
solid("Optical arm", 12.77, 83.21, 3.76, 0.62, 0.17, 0.14, ceramic, 0.024)
rod((12.51, 83.23, 3.16), (12.51, 83.23, 3.95), 0.165, ceramic, "Digital microscope")
rod((12.51, 83.23, 3.02), (12.51, 83.23, 3.24), 0.116, ink)
rod((12.51, 83.23, 2.63), (12.51, 83.23, 2.79), 0.22, brass)
cable(
    [
        (12.51, 83.23, 3.94),
        (12.85, 82.96, 4.15),
        (13.27, 82.9, 3.64),
        (13.3, 82.88, 2.52),
    ]
)
for i in range(3):
    solid(
        "Journal",
        8.06,
        83.25,
        2.5 + i * 0.115,
        0.84,
        1.07,
        0.111,
        [blue, manila, grey][i],
        0.012,
        0.07 * i,
    )

station(19, 84, "Owen", [])
group("Owen • hardware")
for key in ("session", "links", "signal"):
    prints[key] = texture(key)
# The portrait display is pole mounted. The older 4:3 panel is still on its own foot.
for key, x, y, z, w, h, rim, case in [
    ("session", 16.78, 83.46, 3.86, 1.12, 2, 0.055, grey),
    ("links", 19, 83.24, 3.74, 2.96, 1.27, 0.031, ink),
    ("signal", 21.61, 83.54, 3.52, 1.75, 1.31, 0.111, steel),
]:
    if key == "session":
        rod((x, y - 0.18, 2.51), (x, y - 0.18, 4.28), 0.053, steel)
        solid("Clamp", x, y - 0.2, 2.5, 0.42, 0.3, 0.11, ink, 0.02)
    else:
        solid("Display foot", x, y - 0.04, 2.5, 1.1, 0.66, 0.058, case, 0.022)
        solid("Column", x, y - 0.13, 2.55, 0.24, 0.17, 1.13, case, 0.025)
    solid(
        key + " • display",
        x,
        y,
        z - h / 2 - rim,
        w + 2 * rim,
        0.17,
        h + 2 * rim,
        case,
        0.024,
    )
    graphic(key, x, y + 0.087, z, w, h)
    solid(
        "Power",
        x + w * 0.43,
        y + 0.09,
        z - h / 2 - rim * 0.66,
        0.036,
        0.012,
        0.017,
        green,
    )
    cable(
        [
            (x, y - 0.1, z),
            (x - 0.19, 82.66, 2.63),
            (x + 0.11, 82.38, 2.47),
            (x + 0.17, 82.46, 1.87),
            (20.84, 82.61, 1.18),
        ],
        0.017,
    )
# Active field laptop, left of the keyboard.
solid("Open laptop • base", 15.92, 84.82, 2.501, 1.39, 0.96, 0.077, grey, 0.026)
solid("Open laptop • lid", 15.92, 84.36, 2.56, 1.39, 0.055, 0.87, ink, 0.021)
graphic("trace", 15.92, 84.39, 3, 1.31, 0.738)
solid("Touchpad", 15.92, 85.12, 2.58, 0.46, 0.26, 0.008, ink)
for j in range(5):
    for i in range(13):
        solid(
            "Laptop key",
            15.92 + (i - 6) * 0.092,
            84.51 + 0.089 * j,
            2.58,
            0.082,
            0.075,
            0.015,
            ink,
        )
cable(
    [
        (15.23, 84.61, 2.55),
        (15.06, 84.55, 2.55),
        (14.93, 83.99, 2.27),
        (15.3, 83.32, 1.2),
    ],
    0.014,
)
# Spare with worn asset tags, beside the return.
solid("Closed laptop • base", 21.78, 84.8, 2.5, 1.39, 0.97, 0.082, ink, 0.03)
solid("Closed laptop • lid", 21.78, 84.8, 2.584, 1.39, 0.97, 0.052, steel, 0.024)
for i, m in enumerate([blue, yellow, ink]):
    solid(
        "Asset sticker",
        21.41 + i * 0.32,
        84.98 - i * 0.18,
        2.638,
        0.277,
        0.147,
        0.005,
        m,
        angle=0.13 - i * 0.25,
    )
for dx, dy, m in [(-0.71, -0.21, red), (0.7, 0.21, teal), (0.6, -0.21, yellow)]:
    solid("Accent key", 19 + dx, 84.74 + dy, 2.589, 0.088, 0.087, 0.014, m)
# Right-hand tower leaves open knee space.
tx = 21.38
solid("Workstation tower", tx, 84.37, 0.13, 0.89, 1.78, 1.81, ink, 0.045)
for dx in [-0.32, 0.32]:
    for dy in [-0.69, 0.69]:
        solid("Tower foot", tx + dx, 84.37 + dy, 0.025, 0.13, 0.16, 0.11, rubber)
solid("Front grille", tx, 85.27, 0.19, 0.796, 0.042, 1.65, grey, 0.012)
cyan = material("Cool status light", (0.02, 0.56, 0.68), emit=1.9)
for z in (0.66, 1.34):
    for r, m, front in [
        (0.316, ink, 85.306),
        (0.28, cyan, 85.315),
        (0.253, rubber, 85.322),
        (0.079, grey, 85.328),
    ]:
        rod((tx, 85.29, z), (tx, front, z), r, m)
for i in range(22):
    solid("Tower louvre", tx, 85.34, 0.33 + i * 0.063, 0.728, 0.019, 0.023, ink)
solid("Status bar", tx, 85.3, 1.74, 0.37, 0.022, 0.037, green)
for i in range(2):
    cable(
        [
            (tx + i * 0.11, 83.47, 1.18),
            (21.23 + i * 0.12, 82.91, 0.22),
            (20.46 + i * 0.3, 82.53, 0.36),
            (20.84, 82.61, 1.18),
        ],
        0.025,
    )

solid("Soldering return", 22, 88.5, 2.35, 2, 6, 0.15, wood, 0.025)
for y in [85.72, 91.29]:
    for x in [21.21, 22.79]:
        solid("Post", x, y, 0.03, 0.13, 0.13, 2.32, grey, 0.02)
solid("ESD mat", 22, 88.4, 2.5, 1.93, 4.02, 0.023, teal, 0.01)
solid("Soldering controller", 22, 86.1, 2.5, 1.12, 0.93, 0.62, blue, 0.052)
solid("Temperature", 21.428, 86.24, 2.78, 0.025, 0.41, 0.19, green)
rod((21.36, 85.89, 2.81), (21.46, 85.89, 2.81), 0.119, ink, "Dial")
solid("Iron stand", 22.21, 87.1, 2.525, 0.77, 0.56, 0.084, ink, 0.022)
rod((22.48, 87.1, 2.61), (22.13, 87.1, 2.94), 0.106, steel)
rod((22.14, 87.1, 2.94), (21.6, 87.1, 3.4), 0.067, blue)
cable(
    [
        (21.6, 87.1, 3.4),
        (21.26, 87.07, 3.31),
        (21.21, 86.96, 2.63),
        (21.24, 86.19, 2.62),
        (21.42, 86.13, 2.63),
    ],
    0.023,
)
solid("Fume extractor", 22.77, 88.29, 2.54, 0.33, 1.04, 1.19, ink, 0.052)
for i in range(13):
    solid("Vent", 22.597, 88.29, 2.68 + i * 0.075, 0.02, 0.88, 0.025, grey)
solid(
    "Circuit board",
    21.75,
    88.4,
    2.53,
    0.92,
    1.23,
    0.045,
    material("PCB", (0.014, 0.13, 0.073)),
)
# Bench prop with edge connectors, traces, pin rows and components.
for j in range(16):
    y = 87.91 + 0.065 * j
    solid("Edge contact", 21.36, y, 2.576, 0.103, 0.031, 0.009, brass)
    cable(
        [(21.41, y, 2.58), (21.54, y, 2.58), (21.68, 88.4 + (j - 8) * 0.03, 2.58)],
        0.003,
        brass,
    )
for x, y, d in [(21.78, 88.4, 0.285), (21.58, 88.81, 0.11), (21.62, 88.0, 0.17)]:
    solid("IC package", x, y, 2.585, d, d, 0.046, ink, 0.006)
    for i in range(8):
        for side in [-1, 1]:
            solid(
                "Pin",
                x + side * (d / 2 + 0.016),
                y + d * (i - 3.5) / 8,
                2.579,
                0.053,
                0.009,
                0.023,
                steel,
            )
for i in range(6):
    rod((22.08, 87.94 + 0.18 * i, 2.575), (22.08, 87.94 + 0.18 * i, 2.73), 0.059, grey)
    rod((22.08, 87.94 + 0.18 * i, 2.73), (22.08, 87.94 + 0.18 * i, 2.74), 0.052, steel)
for i in range(2):
    solid("Socket", 21.89, 87.91 + i * 0.97, 2.58, 0.19, 0.17, 0.146, steel, 0.009)
for y in (87.82, 88.97):
    rod((21.36, y, 2.575), (21.36, y, 2.585), 0.03, brass)
for y in (89.53, 89.99):
    for i in range(11):
        rod((22.41, y, 2.56 + i * 0.026), (22.41, y, 2.576 + i * 0.026), 0.177, grey)
for y in [89.53, 89.99]:
    rod((22.41, y, 2.53), (22.41, y, 2.85), 0.17, steel, "Solder spool")
    for z in [2.53, 2.85]:
        rod((22.41, y, z), (22.41, y, z + 0.043), 0.22, blue)
for j in range(3):
    rod(
        (21.35, 89.39 + j * 0.25, 2.56),
        (21.91, 89.39 + j * 0.25, 2.56),
        0.043,
        [red, blue, grey][j],
    )
    rod((21.91, 89.39 + j * 0.25, 2.56), (22.09, 89.39 + j * 0.25, 2.56), 0.019, steel)
for i in range(2):
    for j in range(5):
        solid(
            "Parts drawer",
            22,
            90.82 + 0.37 * i,
            2.5 + 0.21 * j,
            1.5,
            0.35,
            0.193,
            grey,
            0.014,
        )
        solid(
            "Tab", 21.24, 90.82 + 0.37 * i, 2.55 + 0.21 * j, 0.03, 0.19, 0.089, manila
        )
lamp(15.65, 83.1, 2.5)


group("Case review")
solid("Brushed work surface", 36.5, 79.5, 2.84, 13, 5, 0.16, alloy, 0.041)
solid("Lower shelf", 36.5, 79.5, 0.52, 12.76, 4.76, 0.125, alloy, 0.026)
for x in (30.3, 42.7):
    for y in (77.3, 81.7):
        solid("Leg", x, y, 0.35, 0.2, 0.2, 2.53, steel, 0.025)
        rod((x - 0.1, y, 0.226), (x + 0.1, y, 0.226), 0.207, rubber, "Locking caster")
for x in (32.1, 36.45, 40.8):
    solid("Transport case", x, 79.5, 0.65, 3.61, 3.95, 1.47, ink, 0.112)
    solid("Lid", x, 79.5, 2.14, 3.64, 3.97, 0.31, rubber, 0.069)
    for y in (77.48, 81.52):
        for i in (-1, 1):
            solid("Latch", x + i * 1.05, y, 1.91, 0.32, 0.12, 0.42, grey, 0.028)
        solid("Handle", x, y, 1.55, 1.16, 0.19, 0.2, rubber, 0.045)
    for i in (-1, 1):
        for j in range(5):
            solid("Rib", x + i * 1.8, 78 + j * 0.76, 0.74, 0.08, 0.13, 1.32, grey, 0.02)
for x, y, i, ang in [
    (31.52, 78, 0, 0.08),
    (34.47, 80.93, 1, -0.09),
    (40.32, 81, 3, 0.11),
    (38.87, 77.88, 4, -0.06),
]:
    file(x, y, 3, i, 0.12, ang)
for x, y in [(33.44, 78.5), (41.21, 78.5)]:
    solid(
        "Evidence bin",
        x,
        y,
        3,
        2.13,
        1.63,
        0.85,
        material("Polypropylene", (0.34, 0.43, 0.46)),
        0.067,
    )
    solid("Lid", x, y, 3.85, 2.22, 1.72, 0.12, ceramic, 0.038)
    for dx in (-1, 1):
        solid("Seal", x + dx * 1.09, y, 3.63, 0.14, 0.52, 0.34, red, 0.026)
    solid("Property label", x, y + 0.82, 3.27, 0.93, 0.018, 0.33, paper)
    for j in range(25):
        solid(
            "Code",
            x - 0.38 + j * 0.031,
            y + 0.835,
            3.36,
            rng.uniform(0.005, 0.026),
            0.014,
            0.173,
            ink,
        )
for i in range(3):
    solid(
        "Marker",
        38.6,
        80.65 + i * 0.17,
        3,
        0.52,
        0.095,
        0.096,
        [ink, blue, red][i],
        0.042,
    )
pivot("Review table", 36.5, 79.5)
for y in [78, 89]:
    group(f"Board {y}")
    solid("Mobile frame", 49, y, 2.55, 0.19, 7.19, 4.08, grey, 0.044)
    solid("Dry erase", 48.89, y, 2.62, 0.06, 7, 3.94, paper)
    for v in [y - 3, y + 3]:
        solid("Rail", 49, v, 0.28, 0.12, 0.14, 6.16, grey)
        solid("Foot", 49, v, 0.26, 2, 0.16, 0.11, grey)
        for u in (48.17, 49.83):
            rod((u, v - 0.08, 0.15), (u, v + 0.08, 0.15), 0.135, rubber)
    graphic(
        "map" if y == 78 else "sample",
        48.85,
        y + 1.04,
        4.78,
        4.33,
        2.49,
        "front",
        -math.pi / 2,
    )
    for j in range(2):
        for k in range(2):
            graphic(
                "form" + str(k + 2 * j),
                48.84,
                y - 2.83 + j * 1.12,
                3.87 + 1.44 * k,
                0.98,
                1.27,
                "front",
                -math.pi / 2,
            )
            solid(
                "Magnet",
                48.82,
                y - 2.83 + j * 1.12,
                4.42 + 1.44 * k,
                0.032,
                0.13,
                0.113,
                red,
            )
    for j in range(4):
        solid("Note", 48.84, y - 0.57 + j * 0.94, 2.89, 0.025, 0.45, 0.42, yellow)

    pivot(f"Board {y}", 49, y)

group("West bay")
for x, y, h in [
    (3.1, 65, 7.3),
    (3.4, 94, 6.5),
    (26, 57, 5.4),
    (60, 77, 6.8),
    (25.5, 109, 4.7),
]:
    plant(x, y, 0, h)
for x in [9, 18]:
    for i in range(10):
        h = rng.uniform(0.85, 1.21)
        solid(
            "File",
            x - 3.54 + i * 0.26,
            63,
            3.35,
            0.24,
            0.98,
            h,
            [grey, ink, blue, manila][i % 4],
            0.012,
        )
        solid("Tab", x - 3.54 + i * 0.26, 63.5, 3.5, 0.17, 0.02, 0.34, paper)
    plant(x + 2.86, 63, 3.35, 1.94)
for x in (23, 27, 31):
    for n in range(3):
        solid("Flat file", x, 101.15, 0.12 + n, 3.77, 0.08, 0.94, grey, 0.02)
        solid("Pull", x, 101.23, 0.75 + n, 1.12, 0.115, 0.073, steel)
for y in (60, 80, 100):
    solid("Radiator", 1, y + 9, 0, 1.25, 17.95, 0.91, grey, 0.04)
    solid("Cap", 1, y + 9, 0.91, 1.29, 18, 0.083, wood, 0.014)
    for j in range(4):
        solid("Slot", 0.65 + j * 0.19, y + 9, 1, 0.069, 17, 0.013, ink)
carpets = [
    surface("Contract tile", (0.037, 0.032, 0.03), (0.155, 0.14, 0.119), scale, 0.94)
    for scale in [(12, 180, 2), (168, 15, 2)]
]
for i in range(22):
    for j in range(26):
        solid(
            "Carpet tile",
            1.5 + 3 * i,
            42.5 + 3 * j,
            0.018,
            2.997,
            2.997,
            0.004,
            rng.choice(carpets),
        )
group("Ceiling details")
for x in (5, 25, 45, 62):
    rod((x, 40, 10.55), (x, 119, 10.55), 0.34, alloy, "Duct")
    for dx in (1, 1.47, 1.83):
        rod((x + dx, 40, 10.62), (x + dx, 119, 10.62), 0.072, grey, "Conduit")
    for y in range(41, 119, 6):
        rod((x, y, 10.55), (x, y + 0.09, 10.55), 0.365, grey, "Join")
        rod((x, y, 10.89), (x, y, 11.48), 0.034, steel)
for y in range(45, 120, 10):
    for x in (7, 22, 37, 52):
        solid("Housing", x, y, 9.8, 9.54, 0.33, 0.23, ink, 0.025)
        solid("LED", x, y, 9.72, 9.47, 0.29, 0.08, warm, 0.023)
        for dx in (-3.75, 3.75):
            rod((x + dx, y, 10), (x + dx, y, 11.5), 0.018, ink)
for o in bpy.data.collections["08 • Fly ceiling"].objects:
    if (
        o.name.startswith("Suspended")
        and o.location.x < (64 - 105) * ft
        and abs(o.location.y) < 40 * ft
    ):
        o.hide_render = True
        o.hide_viewport = True

# Preserve the shared site and add floor lines to the extrusions in D.
city = S.objects["Downtown massing"].data
uv = city.uv_layers.new()
roof = surface("Rooftops", (0.08, 0.077, 0.064), (0.36, 0.34, 0.29), (0.14, 0.14, 0.1))
city.materials.append(roof)
for face in city.polygons:
    if len(face.vertices) != 4 or abs(face.normal.z) > 0.6:
        face.material_index = 5
        continue
    a, b, c, _ = [city.vertices[k].co for k in face.vertices]
    width = max(1, round((a - b).length / 2.4)) / 16
    height = (c - b).length / 59
    for j, xy in zip(
        face.loop_indices, [(0, -height), (width, -height), (width, 0), (0, 0)]
    ):
        uv.data[j].uv = xy
for i in range(5):
    m = texture("tower" + str(i))
    city.materials[i] = m
    bs = m.node_tree.nodes.get("Principled BSDF").inputs
    bs["Emission Strength"].default_value = 0.62
    bs["Roughness"].default_value = 0.33
terrain = S.objects["Front Range"].data
near = surface(
    "Urban tree canopy", (0.033, 0.046, 0.018), (0.33, 0.25, 0.136), (0.051, 0.05, 0.04)
)
for terrain_mat in [near, terrain.materials[0]]:
    bs = terrain_mat.node_tree.nodes.get("Principled BSDF").inputs
    bs["Specular IOR Level"].default_value = 0
    bs["Roughness"].default_value = 1
terrain.materials.append(near)
for face in terrain.polygons:
    if face.center.length < 14900:
        face.material_index = 1
# Recessed doors on storage units that face the main team.
group("Reference files")
for x in (9, 18):
    for i in range(4):
        for j in range(3):
            xx = x - 3 + 2 * i
            solid(
                "Filing drawer", xx, 64.04, 0.1 + j * 1.05, 1.96, 0.07, 1, grey, 0.018
            )
            solid("Grip", xx, 64.1, 0.81 + j * 1.05, 0.8, 0.09, 0.08, ink, 0.02)
            solid("Index", xx, 64.1, 0.44 + j * 1.05, 0.57, 0.016, 0.21, manila)

group("Cameras")


def shot(name, eye, look, lens):
    data = bpy.data.cameras.new(name)
    o = make(name, data, p(*eye))
    o.rotation_euler = (p(*look) - o.location).to_track_quat("-Z", "Y").to_euler()
    data.lens = lens
    data.clip_end = 170000
    data.clip_start = 0.045
    data.passepartout_alpha = 1
    return o


shots = [
    shot("23_Team", (31, 97, 5.35), (14, 80, 3.51), 28),
    shot("24_Marcus", (13, 77.5, 5.3), (10, 72, 3.13), 26),
    shot("25_Maya", (16.8, 77.8, 5.25), (19, 72, 3.27), 25),
    shot("26_Elena", (7.2, 89.2, 5.33), (10, 84, 3.21), 25),
    shot("27_Owen", (17.9, 91.1, 5.22), (19.34, 84, 3.05), 24),
    shot("28_Bench", (18.9, 89.4, 4.88), (22, 88, 2.95), 32),
    shot("29_Review", (46.7, 84, 5.3), (32, 78, 3.81), 27),
    shot("30_Boards", (33, 89, 5.15), (48, 82, 4.47), 26),
    shot("31_Windows", (26.5, 77.8, 5.23), (4, 78, 3.86), 26),
]
shots += [shot("34_Rig", (17.85, 90.9, 3.29), (19.2, 84, 2.64), 23)]
shots += [
    S.objects[n]
    for n in ["01_Bullpen", "02_Review", "08_Desks", "15_DeskView", "20_Desk"]
]
# The last two tests reuse the D marks to inspect seated and standing eye lines.
for name in ("01_Bullpen", "02_Review"):
    cam = shots[0].copy()
    cam.data = S.objects[name].data.copy()
    cam.matrix_world = S.objects[name].matrix_world.copy()
    cam.name = "32_Blocking" if name.startswith("01") else "33_Blocking"
    col.objects.link(cam)
    shots.append(cam)
S.camera = shots[0]
S.cycles.samples = 24
S.cycles.max_bounces = 5
S.view_settings.exposure = -0.55
S.world.node_tree.nodes.get("Background").inputs[1].default_value = 1.03
sun = bpy.data.objects["Afternoon"]
sun.data.energy = 6
sun.rotation_euler = Vector((1, 0.27, -0.38)).to_track_quat("-Z", "Y").to_euler()
for o in bpy.data.collections["21 • Lighting"].objects:
    if o.data.type == "AREA" and o.location.x < -11 and abs(o.location.y) < 12:
        o.data.energy = 58
S.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-E.blend"))
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
S.render.resolution_percentage = 50
S.cycles.samples = 10
for o in sorted(shots, key=lambda camera: camera.name[:2] not in ("27", "34")):
    if args and o.name[:2] not in args:
        continue
    # Roll the chair aside for the low insert so we can inspect the tower.
    S.objects["MOVE • Chair • Owen"].location = p(
        15.95 if o.name == "34_Rig" else 19.03,
        87.55 if o.name == "34_Rig" else 86.76,
        0,
    )
    figures.hide_render = not o.name.endswith("_Blocking")
    S.camera = o
    S.render.filepath = str(out / (o.name + ".png"))
    bpy.ops.render.render(write_still=True)
