"""V. Build the Owen camera study from a clean U scene. Dimensions in plan feet."""

import random
import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "V"
out.mkdir(exist_ok=True, parents=True)
ft = 0.3048
rng = random.Random(284)
assert "141 • Bench" in s.objects and "142 • Owen" not in s.objects


def group(name):
    c = bpy.data.collections.new("V • " + name)
    s.collection.children.link(c)
    return c


def add(name, data, parent=None):
    o = bpy.data.objects.new(name, data)
    col.objects.link(o)
    o.parent = parent
    return o


def p(x, y, z):
    return Vector((x - 105, 80 - y, z)) * ft


def camera(name, a, b, lens):
    c = add(name, bpy.data.cameras.new(name))
    c.location = p(*a)
    c.rotation_euler = (p(*b) - c.location).to_track_quat("-Z", "Y").to_euler()
    c.data.lens = lens
    c.data.clip_end = 170000
    return c


def mat(name, rgb, rough=0.45, metal=0):
    m = bpy.data.materials.new("V • " + name)

    bs = m.node_tree.nodes["Principled BSDF"]
    bs.inputs["Base Color"].default_value = (*rgb, 1)
    bs.inputs["Roughness"].default_value = rough
    bs.inputs["Metallic"].default_value = metal
    return m


def node(m, t, *args):
    n = m.node_tree.nodes.new("ShaderNode" + t)
    for i, v in enumerate(args):
        if isinstance(v, bpy.types.NodeSocket):
            link(m, v, n.inputs[i])
        elif v is not None:
            n.inputs[i].default_value = v
    return n


def link(m, a, b):
    m.node_tree.links.new(a, b)


def assign(o, m):
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = m


def mesh(name, vs, fs, m=None, parent=None):
    data = bpy.data.meshes.new(name)
    data.from_pydata(vs, [], fs)
    if m:
        data.materials.append(m)
    return add(name, data, parent)


def loc(v, parent):
    return Vector(v) * ft if parent else p(*v)


def box(name, center, size, m, r=0.01, parent=None):
    vs = [
        Vector((i * size[0], j * size[1], k * size[2])) * ft * 0.5
        for k in (-1, 1)
        for j in (-1, 1)
        for i in (-1, 1)
    ]
    o = mesh(
        name,
        vs,
        [
            (0, 2, 3, 1),
            (4, 5, 7, 6),
            (0, 1, 5, 4),
            (1, 3, 7, 5),
            (3, 2, 6, 7),
            (2, 0, 4, 6),
        ],
        m,
        parent,
    )
    o.location = loc(center, parent)
    if r:
        mod = o.modifiers.new("Radius", "BEVEL")
        mod.width = r * ft
        mod.segments = 4
        mod.harden_normals = True
    return o


def tube(name, path, r, m, parent=None, loop=False):
    d = bpy.data.curves.new(name, "CURVE")
    d.dimensions = "3D"
    d.bevel_depth = r * ft
    d.bevel_resolution = 3
    d.use_fill_caps = True
    sp = d.splines.new("BEZIER")
    sp.bezier_points.add(len(path) - 1)
    sp.use_cyclic_u = loop
    for b, pt in zip(sp.bezier_points, path):
        b.co = loc(pt, parent)
        b.handle_left_type = b.handle_right_type = "AUTO"
    d.materials.append(m)
    return add(name, d, parent)


def lettering(string, at, scale, m, rot=(0, 0, 0)):
    d = bpy.data.curves.new("Print", "FONT")
    d.body = string
    d.align_x = "CENTER"
    d.align_y = "CENTER"
    d.size = scale * ft
    d.materials.append(m)
    o = add("Print • " + string, d)
    o.location = p(*at)
    o.rotation_euler = rot

    return o


def hide(o):
    o.hide_render = o.hide_viewport = True


def start():
    return set(col.objects)


def pivot(name, center, prior, angle=0):
    items = set(col.objects) - prior
    root = add("MOVE • " + name, None)
    root.location = p(*center)
    root.empty_display_size = 0.045
    for o in items:
        if not o.parent:
            o.parent = root
            o.location -= root.location
    root.rotation_euler.z = angle
    return root


def shader(m):
    return m.node_tree.nodes["Principled BSDF"].inputs


def finish(m, rough, grain=0.00012):
    bs = shader(m)
    vec = node(m, "TexCoord").outputs["Object"]
    micro = node(m, "TexNoise", vec, None, 1450, 2)
    patch = node(m, "TexNoise", vec, None, 28, 5)
    spread = node(
        m,
        "MapRange",
        patch.outputs[0],
        0.23,
        0.81,
        max(0.05, rough - 0.055),
        rough + 0.065,
    )
    link(m, spread.outputs[0], bs["Roughness"])
    bump = node(m, "Bump")
    bump.inputs["Strength"].default_value = 0.135
    bump.inputs["Distance"].default_value = grain
    link(m, micro.outputs[0], bump.inputs["Height"])
    link(m, bump.outputs[0], bs["Normal"])
    return m


def surface(name, color, rough=0.4, metal=0, grain=0.00012):
    return finish(mat(name, color, rough, metal), rough, grain)


def glow(name, c, power):
    m = mat(name, c)
    shader(m)["Emission Color"].default_value = (*c, 1)
    shader(m)["Emission Strength"].default_value = power
    return m


rubber = surface("Elastomer", (0.009, 0.011, 0.012), 0.61)
black = surface("Black oxide", (0.012, 0.014, 0.017), 0.32, 0.38)
carbon = surface("Moulded ABS", (0.025, 0.029, 0.034), 0.38)
silver = surface("Machined alloy", (0.55, 0.55, 0.51), 0.33, 0.76, 0.000018)
tin = surface("Reflow solder", (0.46, 0.46, 0.43), 0.22, 0.88, 0.00002)
bone = surface("Warm grey resin", (0.49, 0.458, 0.38), 0.39)
blue = surface("Enamel", (0.016, 0.073, 0.123), 0.32, 0.22)
brass = surface("Contact plating", (0.73, 0.38, 0.065), 0.26, 0.84)
amber = surface("Amber key", (0.74, 0.215, 0.018))
white = mat("Silkscreen", (0.78, 0.76, 0.66))
cyan = glow("LCD", (0.115, 0.81, 0.93), 2)
led = glow("Power", (0.3, 1, 0.35), 2.7)


def screw(x, y, z, r=0.016):
    tube("Fastener", [(x, y, z), (x, y, z + 0.003)], r, silver)
    for a in [0, pi / 2]:
        box(
            "Recess", (x, y, z + 0.0031), (r * 1.39, r * 0.32, 0.0003), black, 0
        ).rotation_euler.z = a


def side(label, x, y, z, h, m):
    return lettering(label, (x, y, z), h, m, (pi / 2, 0, -pi / 2))


def front(label, x, y, z, h, m):
    return lettering(label, (x, y, z), h, m, (pi / 2, 0, 0))


# Remove only the blockout components on this desk.
hw = bpy.data.collections["E • Owen • hardware"].objects
eq = bpy.data.collections["E • Desk equipment • Owen"].objects
replace = False
for o in hw:
    if o.name == "Soldering controller":
        replace = True
    if o.name.startswith("Solder spool"):
        replace = False
    if replace or o.name.startswith(("Accent key", "Asset sticker")):
        hide(o)
for o in eq:
    if o.name.startswith(("Keyboard", "Mouse", "Key", "Space")):
        hide(o)
for o in bpy.data.collections["U • West • Personal effects"].objects:
    if (
        o.name.startswith(
            (
                "Selector",
                "Intake",
                "Grip",
                "Iron collar",
                "Thermal lead",
                "Print • 345",
                "Print • HOT",
            )
        )
        or (
            o.name.startswith("Print • ")
            and len(o.name.split(" • ")[1].split(".")[0]) <= 1
        )
        or (o.name.startswith("Tape") and o.location.y > -0.7)
    ):
        hide(o)
for o in bpy.data.collections["U • Owen • Repairs"].objects:
    if o.name.startswith(("Power lead", "Cooling slot")):
        hide(o)
# Separate worktop finish with sealed edges and a very shallow clear coat.
oak = bpy.data.materials["U • oak_veneer_01"].copy()
oak.name = "V • Smoked oak"
bs = shader(oak)
tint = node(oak, "MixRGB", 1, bs[0].links[0].from_socket, (0.56, 0.59, 0.63, 1))
tint.blend_type = "MULTIPLY"
link(oak, tint.outputs[0], bs[0])
bs["Coat Weight"].default_value = 0.23
bs["Coat Roughness"].default_value = 0.32
for name in ["Soldering return", "Owen • worktop"]:
    assign(s.objects[name], oak)
col = group("Surface details")
box("Edge band", (19, 81.251, 2.426), (7.97, 0.009, 0.119), oak, 0.004)
box("Edge band", (20.998, 84.25, 2.426), (0.01, 5.98, 0.119), oak, 0.004)
for o in eq:
    if o.name.startswith("Desk pad"):
        textile = surface("Woven desk pad", (0.012, 0.015, 0.019), 0.84, 0, 0.00016)
        shader(textile)["Sheen Weight"].default_value = 0.09
        assign(o, textile)
for yy in [79.875, 81.125]:
    tube("Overlock", [(17.4, yy, 2.518), (20.6, yy, 2.518)], 0.005, carbon)
esd = surface("Static dissipative vinyl", (0.023, 0.13, 0.128), 0.56, 0, 0.00019)
assign(s.objects["ESD mat"], esd)
for yy in [82.19, 86.11]:
    for j in range(57):
        box(
            "Scale",
            (21.08 + 0.0328 * j, yy, 2.5232),
            (0.002, 0.048 if j % 5 == 0 else 0.019, 0.0002),
            bone,
            0,
        )
lettering("ESD    /    COMMON POINT GROUND", (21.53, 86.037, 2.524), 0.036, bone)
tube("Snap", [(22.87, 82.29, 2.523), (22.87, 82.29, 2.544)], 0.041, silver)
tube(
    "Ground",
    [
        (22.87, 82.29, 2.544),
        (23.05, 82.3, 2.5),
        (23.07, 82.32, 2.28),
        (22.76, 82.32, 2.15),
    ],
    0.012,
    rubber,
)
# Preserve live screen artwork and movable arm.
for name in ["session", "links", "trace", "signal"]:
    m = bpy.data.materials["Print • " + name]
    bs = shader(m)
    bs["Emission Strength"].default_value = 1.03
    bs["Coat Weight"].default_value = 0.31
    bs["Coat Roughness"].default_value = 0.15
    bs["Roughness"].default_value = 0.23
for o in hw:
    if o.name.startswith(("Open laptop", "Closed laptop", "session • display")):
        assign(o, carbon)
    if o.name.startswith(("signal • display", "Column", "Display foot")):
        assign(o, silver)
col = group("Equipment")
for x, y, w, z, txt in [
    (18.49, 79.379, 1.75, 2.807, "SPECTRA   /   19"),
    (16.78, 79.298, 1.12, 2.834, "W   |   24"),
    (15.92, 80.141, 1.31, 2.603, "FIELD   14"),
]:
    front(txt, x, y + 0.003, z, 0.024 if w < 1.6 else 0.034, bone if w < 1.6 else black)
    for i in range(5):
        box(
            "OSD",
            (x + w * 0.26 + 0.036 * i, y + 0.003, z),
            (0.024, 0.009, 0.012),
            black,
            0.004,
        )
for i in range(36):
    box(
        "Top vent",
        (18.49 + (i - 17.5) * 0.044, 79.29, 4.287),
        (0.018, 0.087, 0.004),
        black,
        0.002,
    )
for x in [15.49, 16.35]:
    tube("Hinge", [(x - 0.12, 80.157, 2.586), (x + 0.12, 80.157, 2.586)], 0.034, black)
for j in range(5):
    for i, c in enumerate(
        [
            "1234567890-= ",
            " QWERTYUIOP[]",
            " ASDFGHJKL;  ",
            " ZXCVBNM,./  ",
            "             ",
        ][j]
    ):
        if c != " ":
            lettering(
                c, (15.92 + (i - 6) * 0.092, 80.26 + 0.089 * j, 2.596), 0.031, bone
            )
for i in range(2):
    x = 21.45 + i * 0.59
    box("Inventory label", (x, 80.62, 2.638), (0.485, 0.222, 0.004), bone, 0.002)
    lettering(
        ["PROPERTY   /   04", "FIELD   LOAN"][i], (x, 80.565, 2.641), 0.039, black
    )
    for j in range(29):
        box(
            "Inventory",
            (x + 0.013 * (j - 14), 80.65, 2.641),
            (rng.uniform(0.003, 0.012), 0.079, 0.001),
            black,
            0,
        )
for i in range(7):
    box("Port", (21.33 + i * 0.131, 81.036, 2.54), (0.082, 0.006, 0.023), rubber, 0.002)
# Staggered compact mechanical board, separate legends and sculpted edges.
prior = start()
box("Isolation", (19, 80.49, 2.528), (1.38, 0.455, 0.018), rubber)
box("Chassis", (19, 80.49, 2.556), (1.415, 0.49, 0.056), silver, 0.016)
box("Plate", (19, 80.49, 2.585), (1.39, 0.466, 0.018), black, 0.006)
for j, row in enumerate(
    [
        "ESC 1 2 3 4 5 6 7 8 9 0 - = DEL",
        "TAB Q W E R T Y U I O P [ ] \\",
        "CAP A S D F G H J K L ; : ENTER",
        "SHIFT Z X C V B N M , . / SHIFT ^",
        "CTRL FN ALT _ ALT FN < v >",
    ]
):
    keys = row.split()
    widths = [
        {"_": 6, "SHIFT": 1.78, "ENTER": 2, "CAP": 1.74, "TAB": 1.53, "DEL": 1.56}.get(
            k, 1
        )
        for k in keys
    ]
    step = 1.357 / sum(widths)
    x = 19 - 1.357 / 2
    for i, (key, w) in enumerate(zip(keys, widths)):
        x += step * w / 2
        y = 80.49 + (j - 2) * 0.091
        m = (
            amber
            if key == "ESC"
            else blue
            if key == "ENTER"
            else carbon
            if len(key) > 1
            else bone
        )
        box("Keycap", (x, y, 2.612), (step * w - 0.006, 0.085, 0.051), m, 0.009)
        if key != "_":
            lettering(
                key,
                (x, y, 2.638),
                0.031 if len(key) > 1 else 0.043,
                white if m != bone else black,
            )
        x += step * w / 2
pivot("Mechanical keyboard", (19, 80.49, 2.52), prior, -0.036)
tube(
    "Braided USB",
    [
        (19.03, 80.254, 2.56),
        (19.02, 80.06, 2.53),
        (19.45, 79.9, 2.513),
        (19.8, 79.56, 2.516),
        (19.67, 78.56, 2.512),
        (19.67, 78.18, 2.15),
    ],
    0.009,
    rubber,
)
prior = start()
for z, h, w, m in [(2.538, 0.019, 0.107, rubber), (2.564, 0.096, 0.111, carbon)]:
    vs = []
    fs = []
    for j in range(13):
        a = pi * j / 24
        for i in range(32):
            b = i * pi / 16
            v = cos(b) * cos(a)
            vs.append(
                p(
                    20.14 + sin(b) * cos(a) * w * (1 + 0.17 * v),
                    80.55 + 0.19 * v + 0.042 * sin(a),
                    z + h * sin(a),
                )
            )
            if j:
                k = 32 * j + i
                l = 32 * j + (i + 1) % 32
                fs.append((k - 32, l - 32, l, k))
    shell = mesh("Mouse", vs, fs, m)
    for f in shell.data.polygons:
        f.use_smooth = True
tube("Wheel", [(20.12, 80.474, 2.639), (20.16, 80.474, 2.639)], 0.037, rubber)
tube(
    "Split",
    [
        (20.14, 80.36, 2.564),
        (20.14, 80.39, 2.603),
        (20.14, 80.475, 2.646),
        (20.14, 80.581, 2.659),
    ],
    0.003,
    rubber,
)
pivot("Mouse", (20.14, 80.55, 2.518), prior, -0.12)
col = group("Rework")
prior = start()
# Front panel, steel wrap, corner guards and recessed temperature display.
for x in [21.68, 22.25]:
    for y in [81.64, 82.06]:
        tube("Foot", [(x, y, 2.5), (x, y, 2.548)], 0.049, rubber)
box("Chassis", (21.986, 81.845, 2.778), (0.756, 0.622, 0.487), blue, 0.034)
for x in [21.638, 22.333]:
    box("Boot", (x, 81.845, 2.778), (0.078, 0.65, 0.515), rubber, 0.026)
box("Fascia", (21.596, 81.845, 2.778), (0.026, 0.592, 0.446), carbon, 0.012)
box("Bezel", (21.58, 81.936, 2.834), (0.024, 0.339, 0.164), black, 0.01)
side("345°", 21.567, 81.96, 2.838, 0.111, cyan)
side("C", 21.567, 81.815, 2.863, 0.041, cyan)
side("REWORK    /    80 W", 21.58, 81.956, 2.958, 0.026, white)
side("SET", 21.579, 81.68, 2.706, 0.024, white)
tube("Encoder", [(21.581, 81.68, 2.838), (21.492, 81.68, 2.838)], 0.076, rubber)
tube("Cap", [(21.492, 81.68, 2.838), (21.49, 81.68, 2.838)], 0.062, silver)
for i in range(32):
    a = i * pi / 16
    y = 81.68 + 0.076 * cos(a)
    z = 2.838 + 0.076 * sin(a)
    tube("Knurl", [(21.502, y, z), (21.567, y, z)], 0.004, carbon)
for i in range(3):
    y = 81.791 + i * 0.066
    box(
        "Preset",
        (21.57, y, 2.686),
        (0.036, 0.05, 0.052),
        amber if not i else black,
        0.007,
    )
    side(str(i + 1), 21.55, y, 2.688, 0.032, white)
for i in range(16):
    box(
        "Vent", (21.795 + i * 0.024, 82.157, 2.79), (0.012, 0.006, 0.225), rubber, 0.002
    )
for x in (21.72, 22.24):
    for y in (81.63, 82.06):
        screw(x, y, 3.022, 0.012)
box("Service tag", (22.14, 81.85, 3.023), (0.158, 0.34, 0.003), bone, 0.001)
lettering("CAL    06 / 28", (22.14, 81.85, 3.026), 0.04, black, (0, 0, pi / 2))
tube("Barrel", [(21.59, 82.045, 2.679), (21.514, 82.045, 2.679)], 0.055, silver)
tube("Plug", [(21.515, 82.045, 2.679), (21.415, 82.045, 2.679)], 0.041, rubber)
tube(
    "Mains",
    [
        (22.36, 81.69, 2.655),
        (22.81, 81.69, 2.54),
        (23.046, 81.86, 2.44),
        (23.03, 81.9, 2.07),
        (22.61, 81.9, 2.1),
    ],
    0.018,
    rubber,
)
box("Stand base", (22.195, 82.82, 2.565), (0.779, 0.46, 0.083), black, 0.028)
box("Sponge tray", (21.986, 82.82, 2.61), (0.313, 0.359, 0.03), silver, 0.012)
box(
    "Sponge",
    (21.986, 82.82, 2.638),
    (0.272, 0.306, 0.045),
    surface("Cellulose", (0.46, 0.265, 0.043), 0.86, 0, 0.00045),
    0.016,
)
for j in range(32):
    tube(
        "Flux",
        [
            (21.99 + rng.uniform(-0.1, 0.1), 82.82 + rng.uniform(-0.11, 0.11), 2.661),
            (21.99 + rng.uniform(-0.1, 0.1), 82.82 + rng.uniform(-0.11, 0.11), 2.661),
        ],
        0.0015,
        carbon,
    )


def shaft(t):
    return (22.435 - t * 0.8, 82.82, 2.653 + t * 0.6)


for a, b, r, m in [
    (0, 0.38, 0.082, black),
    (0.38, 0.49, 0.025, tin),
    (0.49, 0.54, 0.059, blue),
    (0.54, 0.72, 0.048, rubber),
    (0.72, 0.965, 0.042, blue),
    (0.965, 1.06, 0.027, rubber),
]:
    tube("Iron", [shaft(a), shaft(b)], r, m)
for i in range(8):
    tube("Collar", [shaft(0.095 + 0.038 * i), shaft(0.107 + 0.038 * i)], 0.089, silver)
tube(
    "Silicone lead",
    [
        shaft(1.06),
        (21.43, 82.81, 3.335),
        (21.17, 82.53, 2.956),
        (21.13, 82.219, 2.564),
        (21.24, 82.063, 2.604),
        (21.419, 82.045, 2.679),
    ],
    0.012,
    rubber,
)
pivot("Rework station", (22, 82, 2.5), prior)
prior = start()
box("Filter housing", (22.768, 84.04, 3.095), (0.33, 0.981, 1.054), carbon, 0.045)
box("Foam", (22.598, 84.04, 3.095), (0.024, 0.904, 0.89), rubber, 0.012)
for i in range(22):
    box(
        "Louvre",
        (22.562, 84.04, 2.718 + 0.036 * i),
        (0.058, 0.839, 0.018),
        black,
        0.005,
    ).rotation_euler.y = 0.37
for y in [83.79, 84.29]:
    box("Rib", (22.538, y, 3.099), (0.021, 0.017, 0.808), black, 0.004)
for y in [83.598, 84.482]:
    box("Foot", (22.755, y, 2.553), (0.404, 0.072, 0.06), rubber)
side("CARBON   /   120", 22.596, 84.04, 3.57, 0.032, bone)
tube("Status", [(22.606, 83.707, 3.568), (22.596, 83.707, 3.568)], 0.013, led)
pivot("Filter", (22.76, 84.04, 2.523), prior)
col = group("Episode • Controller card")
prior = start()
mask = surface("Solder mask", (0.009, 0.087, 0.052), 0.31, 0.18, 0.000035)
trace = mat("Buried copper", (0.018, 0.167, 0.087), 0.38, 0.42)
box("Substrate", (21.76, 84.15, 2.527), (0.736, 1.067, 0.008), mask, 0.003)
for x in [21.43, 22.09]:
    for y in [83.671, 84.629]:
        tube("Ground pad", [(x, y, 2.531), (x, y, 2.532)], 0.024, brass)
        tube("Mount", [(x, y, 2.532), (x, y, 2.533)], 0.012, black)
for j in range(76):
    y = 83.716 + j * 0.0114
    x = 21.52 + 0.044 * cos(j * 0.29)
    tube(
        "Net",
        [
            (21.45, y, 2.531),
            (x, y, 2.531),
            (x + 0.092, y + 0.031, 2.531),
            (21.91, y + 0.031, 2.531),
            (21.997, y, 2.531),
        ],
        0.0016,
        trace,
    )
for j in range(54):
    y = 83.738 + j * 0.0154
    box("Contact", (21.429, y, 2.532), (0.068, 0.011, 0.002), brass, 0.0008)
for i, (x, y, r, n) in enumerate(
    [
        (21.748, 84.147, 0.082, 26),
        (21.692, 83.884, 0.041, 11),
        (21.682, 84.434, 0.055, 16),
        (21.936, 83.981, 0.039, 10),
        (21.94, 84.34, 0.036, 10),
    ]
):
    box("Package", (x, y, 2.548), (2 * r, 2 * r, 0.028), rubber, 0.004)
    lettering("D 4" + str(i), (x, y, 2.563), r * 0.31, bone)
    for k in range(n):
        q = (k - (n - 1) / 2) * r * 1.8 / n
        for sign in [-1, 1]:
            for axis in [0, 1]:
                dx, dy = (sign * (r + 0.009), q) if axis else (q, sign * (r + 0.009))
                box(
                    "Lead",
                    (x + dx, y + dy, 2.537),
                    (0.02, 0.0038, 0.009) if axis else (0.0038, 0.02, 0.009),
                    tin,
                    0,
                )
for x in (21.529, 21.572, 21.869, 21.996):
    for i in range(27):
        y = 83.74 + 0.031 * i
        if 21.8 < x < 21.9 and abs(y - 84.147) < 0.12:
            continue
        box("Solder", (x, y, 2.534), (0.026, 0.014, 0.004), tin, 0)
        box(
            "MLCC",
            (x, y, 2.538),
            (0.016, 0.012, 0.008),
            rng.choice([bone, carbon, brass]),
            0.001,
        )
for i in range(9):
    y = 83.908 + i * 0.061
    tube("Capacitor", [(22.069, y, 2.531), (22.069, y, 2.601)], 0.025, blue)
    tube("End cap", [(22.069, y, 2.601), (22.069, y, 2.604)], 0.022, silver)
    for a in [-0.6, 0.6]:
        box(
            "Vent", (22.069, y, 2.605), (0.029, 0.002, 0.001), black, 0
        ).rotation_euler.z = a
for y in (83.736, 84.553):
    box("Connector", (22.064, y, 2.576), (0.138, 0.126, 0.089), silver, 0.004)
    box("Shield", (22.064, y, 2.619), (0.088, 0.052, 0.006), black, 0.002)
for y in [83.684, 84.608]:
    for i in range(17):
        x = 21.55 + 0.026 * i
        box("Header", (x, y, 2.55), (0.026, 0.041, 0.037), carbon, 0.002)
        box("Pin", (x, y, 2.588), (0.005, 0.005, 0.05), brass, 0)
lettering("ACQ    /    REV  3", (21.845, 84.507, 2.533), 0.024, white)
for i in range(7):
    lettering("J" + str(i + 1), (21.496, 83.78 + 0.12 * i, 2.534), 0.016, white)
pivot("Acquisition card", (21.76, 84.15, 2.523), prior, -0.118)
col = group("Episode • Bench work")
prior = start()
# Remnants of the same job. A clipped pin header and discarded test leads.
for i in range(7):
    x = 21.17 + 0.019 * i
    y = 83.42 + 0.027 * i
    box(
        "Breakaway", (x, y, 2.54), (0.035, 0.032, 0.033), black, 0.002
    ).rotation_euler.z = 0.614
    tube(
        "Pin",
        [(x - 0.055, y + 0.039, 2.54), (x + 0.052, y - 0.036, 2.54)],
        0.005,
        brass,
    )
for i in range(16):
    x = rng.uniform(21.09, 21.33)
    y = rng.uniform(83.64, 84.12)
    a = rng.uniform(0, 2 * pi)
    r = rng.uniform(0.032, 0.088)
    tube(
        "Cut lead",
        [(x, y, 2.527), (x + r * cos(a), y + r * sin(a), 2.527)],
        0.0036,
        tin,
    )
for i, m in enumerate((rubber, amber)):
    x = 21.165 + i * 0.149
    tube(
        "Jumper",
        [
            (x, 84.55, 2.532),
            (x - 0.054, 84.81, 2.533),
            (x + 0.135, 84.98, 2.535),
            (x + 0.52, 84.886, 2.531),
        ],
        0.007,
        m,
    )
    tube("End", [(x + 0.52, 84.886, 2.531), (x + 0.589, 84.86, 2.531)], 0.003, tin)
for x, y in [(21.586, 83.32), (21.74, 83.29), (21.666, 83.41)]:
    tube("Removed cap", [(x, y, 2.523), (x, y, 2.595)], 0.026, blue)
    tube("Seal", [(x, y, 2.595), (x, y, 2.6)], 0.025, tin)
for j, m in enumerate((amber, blue, carbon)):
    y = 85.14 + j * 0.25
    for i in range(8):
        x = 21.4 + i * 0.044
        tube("Grip band", [(x, y, 2.56), (x + 0.017, y, 2.56)], 0.046, rubber)
    tube("Swivel cap", [(21.312, y, 2.56), (21.387, y, 2.56)], 0.052, black)
    tube("Ferrule", [(21.838, y, 2.56), (21.918, y, 2.56)], 0.039, silver)
    tube("Tip", [(22.09, y, 2.56), (22.144, y, 2.56)], 0.012, black)
pivot("Loose parts", (21.4, 83.8, 2.523), prior)
prior = start()
for i in range(56):
    x = rng.uniform(21.08, 22.11)
    y = rng.uniform(83.1, 85)
    a = rng.uniform(-1.4, 1.4)
    r = rng.uniform(0.021, 0.215)
    tube(
        "Scuff",
        [(x, y, 2.5231), (x + r * cos(a), y + r * sin(a), 2.5231)],
        rng.uniform(0.00045, 0.0013),
        trace if i % 3 else rubber,
    )
for j in range(12):
    x = rng.uniform(21.39, 21.78)
    y = rng.uniform(82.79, 83.15)
    tube("Scorch", [(x, y, 2.523), (x + 0.01, y + 0.008, 2.523)], 0.005, black)
pivot("Mat wear", (22, 84, 2.523), prior)
# A ballpoint log with a hand-drawn trace and recordings.
prior = start()
ink = mat("Ballpoint", (0.025, 0.048, 0.079))
for row, entry in [
    (0, "CH 1    /    3.3 V"),
    (1, "REF     16 MHz"),
    (6, "C14     47 uF"),
    (7, "C15     47 uF"),
    (8, "C16     47 uF"),
    (10, "test   02"),
]:
    for i, c in enumerate(entry):
        if c == " ":
            continue
        x = 16.971 + i * 0.029
        o = lettering(
            c,
            (x, 80.295 + 0.057 * row + rng.uniform(-0.003, 0.003), 2.63),
            rng.uniform(0.035, 0.047),
            ink,
            (0, 0, rng.uniform(-0.14, 0.14)),
        )
        o.data.shear = 0.23
for i in range(2):
    tube(
        "Trace",
        [
            (
                16.97 + j * 0.004,
                80.478
                + 0.021 * i
                + sin(0.28 * j) * 0.048 * (1 - j / 130)
                + rng.uniform(-0.003, 0.003),
                2.63,
            )
            for j in range(100)
        ],
        0.0019,
        ink,
    )
tube("Strike", [(16.949, 80.743, 2.632), (17.41, 80.752, 2.632)], 0.0021, ink)
for j in range(5):
    box(
        "Page",
        (17.17, 80.62, 2.554 + j * 0.012),
        (0.607 + rng.uniform(0, 0.013), 0.88, 0.01),
        bone,
        0.003,
    )
pivot("Log entries", (17.17, 80.62, 2.5), prior)
# Rebind the underlying notebook to the same pivot without changing its placement.
log = s.objects["MOVE • Log entries"]
for o in bpy.data.collections["U • West • Personal effects"].objects:
    if o.name.startswith(
        ("Field book", "Log", "Rule", "Binding", "Print • 04", "Pencil")
    ):
        o.parent = log
        o.location -= log.location
log.rotation_euler.z = -0.082
prior = start()
# Turned stoneware with an uneven coffee line.
glaze = surface("Salt glaze", (0.36, 0.385, 0.365), 0.245, 0, 0.000065)
coffee = mat("Coffee", (0.019, 0.005, 0.0018), 0.15)
x, y = 20.55, 79.655
vs = []
fs = []
for j, (r, z) in enumerate(
    [
        (0.001, 0),
        (0.108, 0),
        (0.118, 0.007),
        (0.123, 0.02),
        (0.141, 0.274),
        (0.14, 0.299),
        (0.134, 0.305),
        (0.128, 0.301),
        (0.11, 0.04),
        (0.001, 0.04),
    ]
):
    for i in range(64):
        a = i * pi / 32
        vs.append(p(x + r * cos(a), y + r * sin(a), 2.5 + z))
        if j:
            k = j * 64 + i
            l = j * 64 + (i + 1) % 64
            fs.append((k - 64, k, l, l - 64))
cup = mesh("Stoneware", vs, fs, glaze)
for f in cup.data.polygons:
    f.use_smooth = True
tube(
    "Handle",
    [
        (x + 0.123, y, 2.746),
        (x + 0.217, y, 2.747),
        (x + 0.235, y, 2.654),
        (x + 0.122, y, 2.559),
    ],
    0.021,
    glaze,
)
tube("Coffee", [(x, y, 2.659), (x, y, 2.67)], 0.121, coffee)
for z, r, m in [(2.675, 0.119, coffee), (2.772, 0.141, blue), (2.759, 0.141, blue)]:
    tube(
        "Band",
        [(x + r * cos(i * pi / 16), y + r * sin(i * pi / 16), z) for i in range(32)],
        0.003,
        m,
        None,
        True,
    )
pivot("Stoneware", (x, y, 2.5), prior, -0.32)
# Add witness marks and fine construction details at insert scale.
col = group("Bench fittings")
for y in (85.28, 85.74):
    for i in range(18):
        a = i * pi / 9
        tube(
            "Wire layer",
            [
                (22.41 + 0.125 * cos(a), y + 0.125 * sin(a), 2.894),
                (22.41 + 0.161 * cos(a), y + 0.161 * sin(a), 2.894),
            ],
            0.001,
            carbon,
        )
    tube("Spool label", [(22.41, y, 2.894), (22.41, y, 2.896)], 0.156, bone)
    tube("Bore", [(22.41, y, 2.896), (22.41, y, 2.899)], 0.081, rubber)
    lettering("0.6   /   Sn", (22.41, y + 0.114, 2.897), 0.036, black)
extra = start()
for j in range(2):
    for i in range(2):
        y = 83.604 + j * 0.871
        z = 2.656 + i * 0.881
        tube("Screw", [(22.604, y, z), (22.594, y, z)], 0.015, silver)
        side("+", 22.593, y, z, 0.025, black)
fan = s.objects["MOVE • Filter"]
for o in (set(col.objects) - extra) | {
    o
    for o in bpy.data.collections["U • Owen • Repairs"].objects
    if o.name.startswith(("Fan guard", "Cross brace"))
}:
    o.parent = fan
    o.location -= fan.location
# Narrow bezel seam and the original stand's maker plate.
for dx in (-0.92, 0.92):
    box("Reveal", (18.49 + dx, 79.378, 3.52), (0.008, 0.002, 1.387), carbon, 0.001)
front("INPUT    2", 19.21, 79.379, 4.225, 0.028, black)
for i in range(20):
    box(
        "Heel vent",
        (18.49 - 0.79 + i * 0.02, 79.378, 2.803),
        (0.008, 0.002, 0.031),
        black,
        0.001,
    )
# Shallow ambient occlusion for indirect contact under items on the work surfaces.
for m in [oak, esd, textile]:
    bs = shader(m)
    ao = node(m, "AmbientOcclusion")
    ao.inputs["Distance"].default_value = 0.067
    ao.samples = 8
    base = bs[0].links[0].from_socket if bs[0].links else tuple(bs[0].default_value)
    shade = node(m, "MixRGB", 0.58, base, ao.outputs[0])
    shade.blend_type = "MULTIPLY"
    link(m, shade.outputs[0], bs[0])
# A short range of matte oils and polished patches on handled surfaces.
for m in (esd, carbon, blue):
    bs = shader(m)
    v = node(m, "TexCoord").outputs["Object"]
    streak = node(m, "VectorMath", v, (1, 3, 1))
    streak.operation = "MULTIPLY"
    n = node(m, "TexNoise", streak.outputs[0], None, 14, 6)
    variation = node(m, "MapRange", n.outputs[0], 0.3, 0.72, 0.6, 1.25)
    mix = node(m, "Math", bs["Roughness"].links[0].from_socket, variation.outputs[0])
    mix.operation = "MULTIPLY"
    link(m, mix.outputs[0], bs["Roughness"])
# Shot lighting
col = group("Bench lighting")
s.objects["Ceiling bounce"].data.energy = 24
s.objects["Bench LED"].data.energy = 1.9
s.objects["Afternoon"].data.angle = 0.052
for o in bpy.data.collections["21 • Lighting"].objects:
    if o.type == "LIGHT" and o.data.type == "AREA":
        o.data.energy *= 0.42


def soft(name, a, b, power, size, c):
    d = bpy.data.lights.new(name, "AREA")
    d.size = size
    d.shape = "DISK"
    d.energy = power
    d.color = c
    o = add(name, d)
    o.location = p(*a)
    o.rotation_euler = (p(*b) - o.location).to_track_quat("-Z", "Y").to_euler()


soft("Window return", (10, 84, 7.9), (19, 80, 3), 294, 1.86, (0.73, 0.866, 1))
soft("Desk practical", (22, 78, 6.1), (21, 82, 3), 32, 0.8, (1, 0.78, 0.52))
s.view_settings.exposure = -0.68
col = group("Shots")
ref = s.objects["141 • Bench"]
wide = add("142 • Owen", ref.data.copy())
wide.matrix_world = ref.matrix_world.copy()
detail = camera("143 • Diagnostics", (18.81, 86.76, 4.98), (21.87, 83.59, 2.87), 46)
for c, pt, stop in [
    (wide, (19.44, 80.43, 2.83), 1.65),
    (detail, (21.74, 84.06, 2.61), 5.6),
]:
    d = c.data.dof
    d.use_dof = True
    d.focus_distance = (p(*pt) - c.location).dot(
        c.rotation_euler.to_matrix() @ Vector((0, 0, -1))
    )
    d.aperture_fstop = stop
    d.aperture_blades = 9
s.camera = wide
quick = "preview" in sys.argv
s.render.resolution_percentage = 50 if quick else 100
s.cycles.samples = 7 if quick else 96
s.cycles.max_bounces = 8
s.cycles.use_denoising = True
s.render.use_persistent_data = True
s.cycles.device = "CPU"
if "metal" in sys.argv:
    cp = bpy.context.preferences.addons["cycles"].preferences
    cp.compute_device_type = "METAL"
    cp.refresh_devices()
    for device in cp.devices:
        device.use = device.type == "METAL"
    s.cycles.device = "GPU"
if not quick:
    bpy.context.preferences.filepaths.save_version = 0
    s.render.filepath = "//frame_"
    bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-V.blend"))
for cam, file in [(wide, "142_Owen"), (detail, "143_Diagnostics")]:
    if "save-only" in sys.argv:
        break
    s.camera = cam
    s.render.filepath = str(out / (("test" if quick else "") + file + ".png"))
    bpy.ops.render.render(write_still=True)
