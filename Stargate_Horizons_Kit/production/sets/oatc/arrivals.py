"""O • east arrival, interview and observation study. Build from N."""

import sys
from math import pi
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "N • Counsel" in bpy.data.collections
    and "O • Reception" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "O"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("O • " + n)
    s.collection.children.link(c)
    return c


room = group("Reception")
cast = group("Stand-ins")
cams = group("Coverage")


def obj(n, loc, parent=None, data=None, col=None):
    o = bpy.data.objects.new(n, data)
    (room if col is None else col).objects.link(o)
    o.parent = parent
    o.location = loc
    if data is None:
        o.empty_display_size = 0.13
    return o


def duplicate(src, dst, col):
    for part in src.children:
        new = part.copy()
        col.objects.link(new)
        new.parent = dst
        duplicate(part, new, col)


def fixture(n, source, x, y, turn=0, z=0, col=None):
    root = obj(n, pos(x, y, z), col=col)
    root.rotation_euler.z = turn
    duplicate(s.objects[source], root, room if col is None else col)
    return root


def mark(n, source, x, y, turn):
    return fixture("MARK • " + n, "CAST • " + source, x, y, turn, 0.025, cast)


wood = "K • Oiled walnut"
iron = "Powder coat"
ink = "Charcoal polymer"
white = "Plaster"
brass = "Brushed brass"
navy = "Navy"


def box(n, x, y, z, w, d, h, m, r=0.01, parent=None):
    data = bpy.data.meshes.new(n)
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
    data.materials.append(bpy.data.materials[m])
    o = obj(
        n,
        pos(x, y, z + h / 2) if parent is None else Vector((x, -y, z + h / 2)) * ft,
        parent,
        data,
    )
    if r:
        b = o.modifiers.new("Edges", "BEVEL")
        b.width = r * ft
        b.segments = 3
        b.harden_normals = True
    return o


def text(n, txt, x, y, z, size, yaw=0, m="Paper"):
    data = bpy.data.curves.new(n, "FONT")
    data.body = txt
    data.size = size * ft
    data.align_x = data.align_y = "CENTER"
    data.extrude = 0.005 * ft
    data.materials.append(bpy.data.materials[m])
    o = obj(n, pos(x, y, z), data=data)
    o.rotation_euler = (pi / 2, 0, yaw)
    return o


def light(n, x, y, z, w, energy, tint):
    d = bpy.data.lights.new(n, "AREA")
    d.shape = "DISK"
    d.size = w * ft
    d.energy = energy
    d.color = tint
    return obj(n, pos(x, y, z), data=d)


def door(x, y, sign, label):
    leaf = obj("OPEN • " + label, pos(x + 1.85, y))
    leaf["Open"] = 0.0
    leaf.id_properties_ui("Open").update(min=0, max=1)
    drv = leaf.driver_add("rotation_euler", 2).driver
    v = drv.variables.new()
    v.name = "swing"
    v.targets[0].id = leaf
    v.targets[0].data_path = '["Open"]'
    drv.expression = f"{sign * 1.570796}*swing"
    box("Solid door", -1.85, 0, 0.05, 3.7, 0.155, 7.92, wood, 0.025, leaf)
    for face in (-1, 1):
        box("Lever base", -3.34, 0.125 * face, 3.1, 0.15, 0.16, 0.25, iron, 0.01, leaf)
        box(
            "Lever",
            -3.16,
            0.24 * face,
            3.19,
            0.48,
            0.09,
            0.081,
            "Brushed steel",
            0.018,
            leaf,
        )
    box("Room plaque", x - 3.3, y - sign * 0.237, 4.56, 2.27, 0.066, 0.77, navy)
    text(
        "Room label",
        label.upper(),
        x - 3.3,
        y - sign * 0.28,
        4.95,
        0.211,
        0 if sign < 0 else pi,
    )
    return leaf


for o in bpy.data.collections["14 • Visitor and break"].objects:
    if 80 - o.location.y / ft < 120:
        o.hide_viewport = o.hide_render = True
# Center the welcome counter in the sightline from the elevators.
back = obj("MOVE • Reception wall", pos(161, 80))
box("Sign field", 0, 0, 0, 0.55, 18, 9.4, navy, 0.04, back)
for j in range(10):
    for side in [-1, 1]:
        box(
            "Walnut fin",
            -0.35,
            side * (6.22 + 0.285 * j),
            0.04,
            0.175,
            0.154,
            9.32,
            wood,
            0.014,
            back,
        )
box("Reveal", -0.305, 0, 5.77, 0.04, 10, 0.038, brass, parent=back)
for n, txt, z, size in [
    ("Bureau", "F B I", 7.35, 2.19),
    ("Unit", "OFFICE OF ADVANCED TECHNOLOGY CRIMES", 5.24, 0.388),
    ("City", "D E N V E R", 4.53, 0.325),
]:
    o = text(n, txt, 160.68, 80, z, size, -pi / 2)
    o.parent = back
    o.location -= back.location
light("Sign wash", 157.9, 80, 10.7, 7, 168, (1, 0.8, 0.62))
counter = obj("MOVE • Welcome counter", pos(153, 80))
box("Toe kick", 0, 0, 0.035, 2.75, 16, 0.31, ink, parent=counter)
box("Reception front", 0, 0, 0.345, 3.14, 16.45, 2.21, wood, 0.063, counter)
box("Writing ledge", 0, 0, 2.55, 3.27, 16.62, 0.15, "Stone", 0.046, counter)
box("Raised fascia", -1.34, 3.45, 2.69, 0.33, 9.55, 0.78, wood, 0.02, counter)
box("Cap", -1.2, 3.45, 3.46, 1.01, 9.64, 0.14, "Stone", 0.035, counter)
box("Inlay", -1.59, 0, 0.57, 0.04, 16.2, 0.044, brass, parent=counter)
for k, y in enumerate((77.4, 82.6)):
    fixture("MOVE • Reception chair", "MOVE • Conference South", 156.15, y, pi / 2)
    mon = next(
        o for o in s.objects["DESK • North 01"].children if o.name.startswith("Monitor")
    )
    fixture(
        "MOVE • Reception screen",
        mon.name,
        152.9,
        y + (-2.12 if k == 0 else 2.12),
        pi / 2,
        2.7,
    )
    box("Keyboard", 154, y, 2.7, 0.56, 1.54, 0.08, ink)
    box("Visitor pad", 151.82, y, 2.7 if k == 0 else 3.6, 0.66, 1.0, 0.046, navy)
mark("Receptionist", "Support 01", 156.15, 77.4, pi / 2)
mark("Visitor", "Floor 1", 149.3, 75.75, -pi / 2 - 0.28)
for y in (69.4, 90.6):
    fixture("MOVE • Reception plant", "MOVE • Sofa plant", 160.4, y)
for y in (73.8, 86.2):
    fixture("MOVE • Waiting sofa", "MOVE • Conference sofa", 205.4, y, pi)
    fixture("MOVE • Low table", "MOVE • Conference coffee table", 201.3, y, pi)
    fixture("MOVE • Guest chair", "MOVE • Conference South", 197.6, y - 1.5, -pi / 2)
    fixture("MOVE • Guest chair", "MOVE • Conference South", 197.6, y + 1.5, -pi / 2)
fixture("MOVE • Waiting plant", "MOVE • Sofa plant", 205.7, 80)
# A second waiting group sits out of the direct lift sightline.
fixture("MOVE • Waiting sofa", "MOVE • Conference sofa", 181.5, 67.8, -pi / 2)
fixture("MOVE • Low table", "MOVE • Conference coffee table", 181.5, 71.9, -pi / 2)
fixture("MOVE • Waiting plant", "MOVE • Sofa plant", 175.3, 65.3).scale = (0.72,) * 3
for y in [96.4, 63.6]:
    box("Gallery console", 169, y, 0.1, 8, 1.58, 2.82, wood, 0.04)
    box("Stone top", 169, y, 2.91, 8.1, 1.66, 0.105, "Stone")
    fixture("MOVE • Console plant", "MOVE • Sofa plant", 171, y, 0, 3.02).scale = (
        0.31,
    ) * 3


# Original layered landscape, in feet relative to the lower left of the panel.
def mural():
    from math import cos, sin

    root = obj("MOVE • Front Range", pos(172.5, 62.21, 3.6))

    def pigment(name, color):
        mat = bpy.data.materials.new("O • " + name)
        mat.node_tree.nodes.get("Principled BSDF").inputs[
            "Base Color"
        ].default_value = (*color, 1)
        return mat.name

    sky = pigment("Winter sky", (0.27, 0.46, 0.54))
    gold = pigment("Ochre", (0.93, 0.57, 0.19))
    snow = pigment("Alabaster", (0.93, 0.87, 0.72))
    ridge = pigment("Slate", (0.12, 0.225, 0.32))
    blue = pigment("Foothills", (0.038, 0.111, 0.16))
    dark = pigment("Midnight", (0.009, 0.032, 0.064))

    def layer(name, depth, points, m):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(
            [(x * ft, -depth * ft, z * ft) for x, z in points],
            [],
            [tuple(range(len(points)))],
        )
        mesh.materials.append(bpy.data.materials[m])
        return obj(name, Vector((0, 0, 0)), root, mesh)

    box("Bronze frame", 9, 0.06, -0.09, 18.18, 0.12, 6.18, brass, 0.025, root)
    box("Enamel", 9, 0.13, 0, 18, 0.06, 6, sky, 0.01, root)
    layer(
        "Sun",
        0.17,
        [
            (12.7 + 1.43 * cos(i * pi / 48), 3.87 + 1.43 * sin(i * pi / 48))
            for i in range(96)
        ],
        gold,
    )
    peaks = [
        (0, 2.85),
        (1.6, 3.63),
        (2.1, 3.44),
        (3.8, 4.7),
        (4.28, 4.46),
        (5.16, 5.27),
        (6.84, 3.88),
        (7.52, 4.25),
        (9, 3.33),
        (10.2, 3.78),
        (11.4, 3.02),
        (13.5, 3.63),
        (14, 3.51),
        (15.64, 4.4),
        (18, 3.24),
    ]
    layer("Divide", 0.18, peaks + [(18, 0), (0, 0)], ridge)
    layer(
        "Snowfields",
        0.19,
        peaks[2:7]
        + [(5.2, 4.82), (5.56, 4.25), (4.88, 4.8), (4.2, 4.14), (3.77, 4.48)],
        snow,
    )
    layer(
        "East snow",
        0.19,
        peaks[-3:] + [(15.58, 4.13), (15.76, 3.88), (15.34, 4.05)],
        snow,
    )
    layer(
        "Ridge",
        0.20,
        [
            (0, 3.1),
            (2, 2.62),
            (4.6, 3.33),
            (7.2, 2.39),
            (10, 2.64),
            (12, 2.23),
            (16.9, 3.39),
            (18, 3),
            (18, 0),
            (0, 0),
        ],
        blue,
    )
    box("Foreground", 9, 0.22, 0, 18, 0.02, 1.42, dark, 0, root)
    x = 0
    for j, h in enumerate(
        [
            1.6,
            1.8,
            1.66,
            2,
            2.28,
            1.86,
            2.54,
            2.17,
            3.19,
            2.52,
            2.72,
            3.85,
            2.19,
            3,
            2.48,
            3.37,
            2.33,
            2.65,
            2,
            2.26,
            1.94,
            1.72,
            1.84,
            1.6,
        ]
    ):
        w = 0.75
        box("Tower", x + w / 2, 0.22, 1.4, w, 0.02, h - 1.4, dark, 0, root)
        if j == 15:
            layer(
                "Crown",
                0.23,
                [
                    (
                        x + 0.375 + 0.375 * cos(i * pi / 32),
                        h - 0.01 + 0.39 * sin(i * pi / 32),
                    )
                    for i in range(33)
                ],
                dark,
            )
        if j in (8, 11, 13):
            box("Setback", x + 0.375, 0.22, h, 0.52, 0.02, 0.16, dark, 0, root)
        for k in range(int((h - 1.61) / 0.16)):
            if (k + 2 * j) % 5:
                box(
                    "Glint",
                    x + 0.2,
                    0.24,
                    1.54 + 0.16 * k,
                    0.22,
                    0.012,
                    0.042,
                    gold if (j + k) % 4 == 0 else ridge,
                    0,
                    root,
                )
        x += w
    box("Fine rule", 9, 0.25, 1.23, 17.32, 0.015, 0.025, gold, 0, root)
    motto = text(
        "Motto",
        "F I D E L I T Y      •      B R A V E R Y      •      I N T E G R I T Y",
        181.5,
        62.48,
        4.22,
        0.43,
        0,
        snow,
    )
    motto.parent = root
    motto.location -= root.location
    for x in (176, 187):
        light("Mural wash", x, 64.6, 10.84, 4, 68, (1, 0.88, 0.73))


mural()

# Elevator bank finish and floor identification.
for y, sign in ((72, 1), (88, -1)):
    for x in (108, 118, 128):
        for dx in (-2.16, 2.16):
            box(
                "Lift surround",
                x + dx,
                y + 0.25 * sign,
                0,
                0.27,
                0.135,
                8.49,
                "Brushed steel",
            )
        box("Header", x, y + 0.25 * sign, 8, 4.56, 0.135, 0.49, iron)
        box("Indicator", x, y + 0.33 * sign, 8.045, 1.18, 0.07, 0.385, ink)
        text("Floor", "20", x, y + 0.376 * sign, 8.23, 0.32, 0 if sign == 1 else pi)
        box(
            "Call plate",
            x + 2.99,
            y + 0.26 * sign,
            3.32,
            0.36,
            0.09,
            0.81,
            "Brushed steel",
        )
for y, sign in ((40, -1), (120, 1)):
    door(140, y, sign, "Staff")
# Replace two full partitions with framed observation panes. Move observation access to staff gallery.
room = group("Observation")
walls = bpy.data.collections["06 • Reception and interviews"]
for o in walls.objects:
    x, y = 105 + o.location.x / ft, 80 - o.location.y / ft
    if (
        abs(y - 51) < 0.01
        and (abs(x - 169) < 0.01 or abs(x - 190) < 0.01)
        or abs(y - 40) < 0.01
        and abs(x - 176) < 0.01
    ):
        o.hide_render = o.hide_viewport = True
    if abs(y - 62) < 0.01 and 176.8 < x < 181.2:
        o.hide_render = o.hide_viewport = True
box("Lobby infill", 179, 62, 0, 4, 0.4, 11.5, white, 0)
staff_entries = []
left = 142
for x, label in [(166, "Interview 1"), (179, "Observation"), (192.35, "Interview 2")]:
    right = x - 2
    box("Gallery wall", (left + right) / 2, 40, 0, right - left, 0.4, 11.5, white, 0)
    box("Lintel", x, 40, 8, 4, 0.4, 3.5, white, 0)
    leaf = door(x, 40, 1, label)
    if label != "Observation":
        leaf.name = "OPEN • Staff " + label
        staff_entries.append(leaf)
    left = x + 2
box("Gallery wall", (left + 210) / 2, 40, 0, 210 - left, 0.4, 11.5, white, 0)
door(179, 98, 1, "Support")
for x, sign in [(169, 1), (190, -1)]:
    for y in (43, 59):
        box("End pier", x, y, 0, 0.4, 6, 11.5, white, 0)
    for z, h in [(0, 3), (7.6, 3.9)]:
        box("Spandrel", x, 51, z, 0.4, 10, h, white, 0)
    for y in (46, 56):
        box("Upright", x, y, 3, 0.52, 0.17, 4.6, iron)
    for z in (3, 7.48):
        box("Window rail", x, 51, z, 0.55, 10, 0.12, iron)
    # Single-sided production glass, reflective toward interview and transparent in reverse.
    mat = bpy.data.materials.new("O • Observation pane")
    nt = mat.node_tree
    bs = nt.nodes.get("Principled BSDF")
    bs.inputs["Metallic"].default_value = 0.85
    bs.inputs["Roughness"].default_value = 0.18
    bs.inputs["Base Color"].default_value = (0.115, 0.16, 0.19, 1)
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    clear = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(geo.outputs["Backfacing"], mix.inputs[0])
    nt.links.new(bs.outputs[0], mix.inputs[1])
    nt.links.new(clear.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], nt.nodes.get("Material Output").inputs["Surface"])
    mesh = bpy.data.meshes.new("Pane")
    mesh.from_pydata(
        [(0, j * sign * ft, k * ft) for j, k in [(5, 0), (-5, 0), (-5, 4.6), (5, 4.6)]],
        [],
        [(0, 1, 2, 3)],
    )
    mesh.materials.append(mat)
    obj("Observation pane", pos(x, 51, 3), data=mesh)
    box("Observer ledge", x + sign * 0.98, 51, 2.51, 1.51, 9.86, 0.135, wood)
    for y in (49, 53):
        fixture(
            "MOVE • Observer chair",
            "MOVE • Conference South",
            x + sign * 3.05,
            y,
            sign * pi / 2,
        )
mark("Observer", "Support 03", 172.05, 49, pi / 2)
fixture("MOVE • Support desk", "DESK • North 01", 179, 111)
fixture("MOVE • Support seat", "MOVE • Chair • Owen", 179, 113.55)
room = group("Interviews")
doors = []
for i, (x, y) in enumerate(((158, 51), (200, 51), (158, 109), (200, 109)), 1):
    sign = -1 if y == 51 else 1
    doors.append(door(x, 62 if sign == -1 else 98, sign, "Interview " + str(i)))
    if i == 4:
        fixture("MOVE • Witness sofa", "MOVE • Conference sofa", 205, 109, pi)
        fixture(
            "MOVE • Witness table", "MOVE • Conference coffee table", 200.9, 109, pi
        )
        for dy in (-1.6, 1.6):
            fixture(
                "MOVE • Witness chair",
                "MOVE • Conference South",
                197,
                109 + dy,
                -pi / 2,
            )
        fixture("MOVE • Interview lamp", "MOVE • Tripod", 205, 116)
        fixture("MOVE • Interview plant", "MOVE • Sofa plant", 194, 116)
        continue
    root = obj("MOVE • Interview table " + str(i), pos(x, y))
    box("Worktop", 0, 0, 2.385, 6.2, 3.4, 0.155, wood if i != 2 else "Ash", 0.068, root)
    for dx in (-2.59, 2.59):
        box("Support", dx, 0, 0.06, 0.19, 2.77, 2.33, iron, parent=root)
        box("Floor plate", dx, 0, 0.025, 0.7, 2.89, 0.08, iron, parent=root)
    fixture("PROP • Interview folder", "PROP • Brief 1", x - 1.29, y - 0.9, pi, 2.54)
    fixture("PROP • Water", "PROP • Cup 1", x + 1.59, y + 1.02, 0, 2.54)
    for dx, dy, turn in [(-1.38, -3.04, pi), (1.38, -3.04, pi), (0, 3.04, 0)]:
        fixture(
            "MOVE • Interview chair", "MOVE • Conference South", x + dx, y + dy, turn
        )
    light("Table pool", x, y, 10.74, 5, 78, (1, 0.88, 0.74))
    box(
        "Wall panel",
        x,
        40.26 if y == 51 else 119.74,
        2.58,
        11,
        0.15,
        4.21,
        "M • Acoustic felt",
        0.04,
    )
    for j in range(9):
        box(
            "Batten",
            x - 4.81 + 1.2 * j,
            40.36 if y == 51 else 119.64,
            2.62,
            0.065,
            0.1,
            4.13,
            wood,
        )
    box(
        "Recording head",
        x + 5,
        40.55 if y == 51 else 119.46,
        8.38,
        0.58,
        0.76,
        0.39,
        iron,
        0.04,
    )
mark("Interviewer", "North 01", 156.62, 47.96, pi)
mark("Second interviewer", "Support 04", 159.38, 47.96, pi)
mark("Interviewee", "Support 02", 158, 54.04, 0)


def shot(n, eye, aim, lens):
    d = bpy.data.cameras.new(n)
    d.clip_end = 170000
    d.lens = lens
    o = obj(n, pos(*eye), data=d, col=cams)
    o.rotation_euler = (pos(*aim) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


welcome = shot("78_Arrival", (119, 80, 5.3), (154, 80, 4.4), 34)
check = shot("79_Reception", (138.5, 86, 5.2), (155, 80, 4.6), 28)
wait = shot("80_Waiting", (171, 86, 5.1), (201, 78, 4.1), 31)
room1 = shot("81_Interview", (149.8, 58.9, 5.21), (160, 50, 3.78), 25)
pair = shot("82_Agents", (156.35, 55.6, 4.32), (158, 47.96, 4.14), 39)
single = shot("83_Visitor", (155, 46.5, 4.31), (158, 54.04, 4.13), 47)
obs = shot("84_Observation", (176.8, 52.3, 5.15), (158, 51, 4), 35)
soft = shot("85_Witness", (192.2, 100, 5.12), (201.5, 109, 3.6), 27)
gallery = shot("86_Escort", (156, 71.2, 5.22), (157.7, 61, 4.3), 29)
plan = shot("87_Plan", (156, 80, 90), (156, 80, 0), 32)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 165 * ft
plan.data.clip_start = 82.8 * ft
desk = shot("88_Desk", (149.75, 77.6, 5.2), (156, 77.4, 4.15), 32)
lifts = shot("89_Lifts", (136, 80, 5.25), (111, 80, 4.6), 23)
art = shot("90_Mural", (181.5, 87, 5.2), (181.5, 62, 4.47), 32)
entry = shot("91_Staff", (161, 33, 5.2), (166, 40, 4.55), 22)
access = shot("92_Access", (179, 51, 90), (179, 51, 0), 32)
access.data.type = "ORTHO"
access.data.ortho_scale = 70 * ft
access.data.clip_start = 82.8 * ft
approach = shot("93_Approach", (166, 80, 5.2), (181.5, 65, 4.7), 30)
s.camera = check
cast.hide_render = cast.hide_viewport = True
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-O.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 9
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam in [
    art,
    entry,
    access,
    approach,
    check,
    desk,
    welcome,
    gallery,
    lifts,
    room1,
    obs,
    pair,
    single,
    wait,
    soft,
    plan,
]:
    if args and cam.name[:2] not in args:
        continue
    s.camera = cam
    cast.hide_render = cast.hide_viewport = cam in (plan, access)
    for leaf in staff_entries:
        leaf["Open"] = float(
            cam == access or (cam == entry and leaf == staff_entries[0])
        )
        leaf.update_tag()
    doors[0]["Open"] = float(cam == gallery)
    doors[0].update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + ".png"))
    bpy.ops.render.render(write_still=True)
