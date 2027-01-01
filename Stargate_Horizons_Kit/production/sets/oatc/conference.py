"""Conference K, from the dressed I floor. All coordinates in feet."""

import sys
from math import cos, pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert "I • Controls" in bpy.data.collections and "K • Room" not in bpy.data.collections
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
lounge = "lounge" in args
version = "L" if lounge else "K"
out = Path(__file__).resolve().parent / "build" / version
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("K • " + n)
    s.collection.children.link(c)
    return c


room = group("Room")
marks = group("Six seats")
cameras = group("Coverage")
old = bpy.data.collections["11 • Conference"]
old.hide_viewport = old.hide_render = True


def obj(n, p, data=None, col=None, parent=None):
    o = bpy.data.objects.new(n, data)
    (col if col is not None else room).objects.link(o)
    o.parent = parent
    o.location = p
    if data is None:
        o.empty_display_size = 0.13
    return o


def mesh(n, points, faces, m, p, parent=None):
    data = bpy.data.meshes.new(n)
    data.from_pydata([Vector(v) * ft for v in points], [], faces)
    data.materials.append(bpy.data.materials[m])
    return obj(n, p, data, parent=parent)


def box(n, x, y, z, w, d, h, m, r=0.02, parent=None):
    v = [
        (i * w / 2, j * d / 2, k * h / 2)
        for i in [-1, 1]
        for j in [-1, 1]
        for k in [-1, 1]
    ]
    o = mesh(
        n,
        v,
        [
            (0, 1, 3, 2),
            (4, 6, 7, 5),
            (0, 4, 5, 1),
            (2, 3, 7, 6),
            (0, 2, 6, 4),
            (1, 5, 7, 3),
        ],
        m,
        pos(x, y, z + h / 2) if parent is None else Vector((x, -y, z + h / 2)) * ft,
        parent,
    )
    if r:
        b = o.modifiers.new("Edge", "BEVEL")
        b.width = r * ft
        b.segments = 4
        b.harden_normals = True
    return o


def spindle(n, a, b, r, m, r2=None, parent=None):
    u, v = Vector(a), Vector(b)
    steps = 36
    pts = [
        (rad * cos(i * 2 * pi / steps), rad * sin(i * 2 * pi / steps), z)
        for rad, z in [(r, 0), (r2 or r, (u - v).length)]
        for i in range(steps)
    ]
    faces = [tuple(reversed(range(steps))), tuple(range(steps, 2 * steps))] + [
        (i, (i + 1) % steps, (i + 1) % steps + steps, i + steps) for i in range(steps)
    ]
    o = mesh(
        n,
        pts,
        faces,
        m,
        pos(*u) if parent is None else Vector((u.x, -u.y, u.z)) * ft,
        parent,
    )
    o.rotation_euler = (
        Vector((v.x - u.x, u.y - v.y, v.z - u.z)).to_track_quat("Z", "Y").to_euler()
    )
    return o


oak = bpy.data.materials["Walnut"].copy()
oak.name = "K • Oiled walnut"
nt = oak.node_tree
bs = nt.nodes.get("Principled BSDF")
noise = nt.nodes.new("ShaderNodeTexNoise")
tex = nt.nodes.new("ShaderNodeTexCoord")
scale = nt.nodes.new("ShaderNodeVectorMath")
scale.operation = "MULTIPLY"
scale.inputs[1].default_value = (52, 2, 14)
noise.inputs["Scale"].default_value = 2
noise.inputs["Detail"].default_value = 4
ramp = nt.nodes.new("ShaderNodeValToRGB")
for el, loc, rgb in zip(
    ramp.color_ramp.elements,
    [0.22, 0.79],
    [(0.074, 0.027, 0.012, 1), (0.41, 0.17, 0.059, 1)],
):
    el.position = loc
    el.color = rgb
for src, dst in [
    (tex.outputs["Generated"], scale.inputs[0]),
    (scale.outputs[0], noise.inputs["Vector"]),
    (noise.outputs["Fac"], ramp.inputs[0]),
    (ramp.outputs[0], bs.inputs["Base Color"]),
]:
    nt.links.new(src, dst)
bs.inputs["Roughness"].default_value = 0.33
wood = oak.name
metal = "Powder coat"
black = "Charcoal polymer"
table = obj("MOVE • Conference table", pos(52, 53))
box("Walnut top", 0, 0, 2.35, 5, 14, 0.18, wood, 0.079, table)
box("Recessed apron", 0, 0, 2.19, 4.41, 13.36, 0.16, black, 0.035, table)
for dy in (-4, 4):
    box("Trestle", 0, dy, 0.11, 2.32, 0.68, 2.09, metal, 0.065, table)
    box("Base plate", 0, dy, 0.025, 3.35, 1.16, 0.1, black, 0.038, table)
    box("Connection hatch", 0, dy, 2.53, 0.59, 1.43, 0.015, black, 0.005, table)
    box("Hatch lid", 0, dy, 2.545, 0.51, 1.39, 0.01, metal, 0.003, table)
spindle("Conference mic", (0, 0, 2.53), (0, 0, 2.61), 0.4, black, 0.34, table)
spindle("Status ring", (0, 0, 2.61), (0, 0, 2.617), 0.276, "Indicator", parent=table)
spindle("Grille", (0, 0, 2.617), (0, 0, 2.625), 0.257, metal, parent=table)
# Six positions fill the center of the table with two executives at opposite ends.
chairs = s.objects["MOVE • Chair • Owen"]
fig = bpy.data.collections["15 • Scale figures"]
fig.hide_render = fig.hide_viewport = True


def seat(n, x, y, angle, person=""):
    root = obj("MOVE • Conference " + n, pos(x, y))
    root.rotation_euler.z = angle
    for src in chairs.children:
        o = src.copy()
        room.objects.link(o)
        o.parent = root
        if src.name.startswith("Lumbar"):
            for j in range(5):
                box(
                    "Upholstered rib",
                    0,
                    0.81 + 0.04 * j,
                    1.74 + 0.32 * j,
                    1.53,
                    0.15,
                    0.288,
                    "Upholstery",
                    0.066,
                    root,
                )
    if not person:
        return
    mark = obj("MARK • " + person, pos(x, y), col=marks)
    mark.rotation_euler.z = angle
    for src in fig.objects:
        if src.name.split(".")[0] != "Owen":
            continue
        o = src.copy()
        marks.objects.link(o)
        o.parent = mark
        o.location = src.location - pos(19, 82.51)
        if person in ["Whitaker", "Barrett"]:
            o.material_slots[0].material = bpy.data.materials["Blocking • staff"]


seat("North", 52, 44.65, pi, "Whitaker")
seat("South", 52, 61.35, 0, "Barrett")
for sign, names in [(-1, ["", "Marcus", "Maya", ""]), (1, ["", "Elena", "Owen", ""])]:
    for j, name in enumerate(names):
        seat(
            ("West" if sign < 0 else "East") + str(j + 1),
            52 + sign * 3.84,
            47.75 + j * 3.5,
            sign * pi / 2,
            name,
        )
# Standalone props travel with the table by default.
for i, (x, y, a) in enumerate(
    [(0, -5.99, pi), (-1.69, -1.8, -pi / 2), (1.7, 1.8, pi / 2), (-0.18, 6.11, 0)]
):
    pad = obj("PROP • Brief " + str(i + 1), Vector((x, -y, 2.53)) * ft, parent=table)
    pad.rotation_euler.z = a + 0.08 * (-1) ** i
    box(
        "Portfolio",
        0,
        0,
        0,
        1.02,
        1.3,
        0.044,
        ["Navy", "Kraft", black, "Cognac leather"][i],
        0.016,
        pad,
    )
    box("Report", 0, 0, 0.044, 0.86, 1.14, 0.031, "Paper", 0.006, pad)
    page = next(o for o in s.objects if o.name.startswith("Insert • form" + str(i)))
    obj("Agenda", Vector((0, 0, 0.076)) * ft, page.data.copy(), parent=pad)
    spindle("Pen", (0.61, -0.21, 0.024), (0.64, 0.32, 0.024), 0.024, metal, parent=pad)
for i, (x, y) in enumerate([(1, -6), (-1.6, -2.77), (1.81, 0.7), (-1.13, 5.85)]):
    cup = obj("PROP • Cup " + str(i + 1), Vector((x, -y, 2.53)) * ft, parent=table)
    spindle("Cup", (0, 0, 0), (0, 0, 0.35), 0.125, "Porcelain", 0.15, cup)
    spindle("Coffee", (0, 0, 0.35), (0, 0, 0.354), 0.132, "Walnut", parent=cup)
# Floor-standing AV cabinet protects the continuous north glazing.
av = obj("MOVE • AV cabinet", pos(59.15, 43.65))
av.rotation_euler.z = -pi / 7
box("Plinth", 0, 0, 0.02, 9.6, 1.53, 0.22, black, parent=av)
box("Console", 0, 0, 0.24, 10, 1.85, 1.88, wood, 0.046, av)
for i in range(5):
    box("Cabinet face", -4 + i * 2, 0.94, 0.28, 1.955, 0.066, 1.76, wood, 0.018, av)
    box("Pull", -4 + i * 2, 0.995, 1.86, 0.49, 0.059, 0.048, "Brushed brass", 0.012, av)
for x in (-2, 2):
    box("Screen support", x, -0.41, 2.12, 0.19, 0.28, 3.1, metal, parent=av)
box("Screen bezel", 0, -0.13, 2.8, 8.22, 0.245, 4.72, black, 0.07, av)
display = obj(
    "INSERT • Conference",
    Vector((0, -0.004, 5.16)) * ft,
    s.objects["Touch display"].data.copy(),
    parent=av,
)
display.rotation_euler.x = pi / 2
display.scale = (8 / 4.33, 4.5 / 2.49, 1)
display.data.materials[0] = bpy.data.materials["Print • map"].copy()
display.data.materials[0].name = "K • Briefing feed"
box("Camera bar", 0, 0, 7.52, 1.64, 0.18, 0.134, black, 0.048, av)
spindle("Lens", (0, 0.088, 7.59), (0, 0.111, 7.59), 0.046, "Chrome", parent=av)
# Warm practical at the north end.
lamp = obj("MOVE • Tripod", pos(44, 43))
for i in range(3):
    a = i * 2 * pi / 3
    spindle(
        "Tripod leg",
        (0.98 * cos(a), 0.98 * sin(a), 0.03),
        (0, 0, 4.9),
        0.048,
        "Walnut",
        0.077,
        lamp,
    )
spindle("Socket", (0, 0, 4.64), (0, 0, 5.44), 0.09, "Brass", parent=lamp)
spindle("Shade", (0, 0, 4.88), (0, 0, 6.35), 1.04, "Task light", 0.85, lamp)
data = bpy.data.lights.new("K • Warm pool", "POINT")
data.energy = 54
data.color = (1, 0.58, 0.29)
data.shadow_soft_size = 0.29
obj("Practical", Vector((0, 0, 4.68)) * ft, data, parent=lamp)
bay = list(bpy.data.collections["E • West bay"].objects)
start = next(
    i
    for i, o in enumerate(bay)
    if o.name.startswith("Planter") and abs(o.location.x - pos(26, 57).x) < 0.01
)
for x, y in [(40.3, 43)]:
    pot = obj("MOVE • Conference plant", pos(x, y))
    for src in bay[start : start + 58]:
        o = src.copy()
        room.objects.link(o)
        o.parent = pot
        o.location -= pos(26, 57)
    pot.scale = (1.13,) * 3
# Park an independently adjustable magnetic board along the east glass.
board = obj("MOVE • Conference board", pos(63.7, 54))


def duplicate_parts(source, target):
    for src in source.children:
        o = src.copy()
        room.objects.link(o)
        o.parent = target
        duplicate_parts(src, o)


duplicate_parts(s.objects["MOVE • Board 89"], board)
# A sliding panel parks behind the adjacent glass, clear of the shade track.
door = s.objects["Closed glass door"]
door.name = "SLIDE • Conference door"
door.location.y += 0.085 * ft
door["Open"] = 0.0
door.id_properties_ui("Open").update(min=0, max=1)
drv = door.driver_add("location", 0).driver
var = drv.variables.new()
var.name = "slide"
var.targets[0].id = door
var.targets[0].data_path = '["Open"]'
drv.expression = f"{door.location.x}+slide*{5.55 * ft}"


bpy.context.view_layer.update()
for y in (65.71, 66.12):
    pull = spindle(
        "Sliding pull", (38.2, y, 3.06), (38.2, y, 4.46), 0.044, "Brushed steel"
    )
    pull.parent = door
    pull.matrix_parent_inverse = door.matrix_world.inverted()
    for z in (3.17, 4.35):
        post = spindle(
            "Fitting", (38.2, 65.915, z), (38.2, y, z), 0.032, "Brushed steel"
        )
        post.parent = door
        post.matrix_parent_inverse = door.matrix_world.inverted()


def shot(n, eye, aim, lens):
    d = bpy.data.cameras.new(n)
    d.lens = lens
    d.clip_end = 170000
    cam = obj(n, pos(*eye), d, cameras)
    cam.rotation_euler = (pos(*aim) - cam.location).to_track_quat("-Z", "Y").to_euler()
    return cam


skyline = shot("61_Skyline", (63.5, 47.9, 5.1), (47.4, 53.9, 3.95), 23)
west = shot("53_West", (63, 63.3, 5.15), (48.6, 51.5, 3.9), 24)
doorway = shot("54_Entry", (40.5, 66.55, 5.3), (51.6, 52, 3.9), 24)
cross = shot("55_Cross", (61, 53.1, 4.28), (48, 53, 4), 36)
head = shot("56_Lead", (49.7, 59.8, 4.32), (52, 44.6, 4.2), 48)
reverse = shot("57_Reverse", (49.6, 46.1, 4.45), (52, 61.1, 4), 42)
hall = shot("58_Hall", (32, 73.7, 5.2), (51, 53, 4), 31)
avshot = shot("60_Display", (41, 57, 5.2), (56, 46.5, 4.15), 32)
plan = shot("59_Plan", (49, 53, 80), (49, 53, 0), 32)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 49 * ft
plan.data.clip_start = 72 * ft
s.camera = west
if lounge:
    room = bpy.data.collections.new("L • Lounge")
    s.collection.children.link(room)
    cloth = bpy.data.materials["Upholstery"].copy()
    cloth.name = "L • Petrol weave"
    nodes = cloth.node_tree.nodes
    surface = nodes.get("Principled BSDF")
    tex = nodes.new("ShaderNodeTexNoise")
    tex.inputs["Scale"].default_value = 185
    ramp = nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.019, 0.043, 0.05, 1)
    ramp.color_ramp.elements[1].color = (0.08, 0.18, 0.184, 1)
    cloth.node_tree.links.new(tex.outputs[0], ramp.inputs[0])
    cloth.node_tree.links.new(ramp.outputs[0], surface.inputs["Base Color"])
    surface.inputs["Roughness"].default_value = 0.85
    fabric = cloth.name
    sofa = obj("MOVE • Conference sofa", pos(34.62, 54), col=room)
    for side in [-1, 1]:
        for end in [-1, 1]:
            spindle(
                "Sofa foot",
                (side * 1.17, end * 3.29, 0.025),
                (side * 1.09, end * 3.26, 0.45),
                0.063,
                metal,
                0.087,
                sofa,
            )
        box(
            "Rounded arm", 0.01, side * 3.49, 0.54, 3.04, 0.42, 1.62, fabric, 0.16, sofa
        )
        box(
            "Seat cushion",
            0.275,
            side * 1.637,
            0.92,
            2.49,
            3.25,
            0.58,
            fabric,
            0.175,
            sofa,
        )
        pad = box(
            "Back cushion",
            -0.876,
            side * 1.637,
            1.43,
            0.53,
            3.25,
            1.48,
            fabric,
            0.19,
            sofa,
        )
        pad.rotation_euler.y = -0.126
        for y in [-0.75, 0.75]:
            spindle(
                "Tuft",
                (-0.619, side * 1.637 + y, 2.13),
                (-0.602, side * 1.637 + y, 2.13),
                0.043,
                black,
                parent=sofa,
            )
    box("Ash rail", 0, 0, 0.4, 2.91, 7.27, 0.17, wood, 0.045, sofa)
    box("Upholstered deck", 0, 0, 0.55, 2.99, 6.66, 0.386, fabric, 0.085, sofa)
    box("Low back", -1.327, 0, 0.55, 0.41, 7.35, 2.19, fabric, 0.14, sofa)
    coffee = obj("MOVE • Conference coffee table", pos(38.68, 54), col=room)
    box("Walnut coffee top", 0, 0, 1.277, 2.1, 4.6, 0.148, wood, 0.07, coffee)
    for side in [-1, 1]:
        box(
            "Sled foot", 0, side * 1.84, 0.025, 1.58, 0.098, 0.083, metal, 0.026, coffee
        )
        for x in [-0.74, 0.74]:
            box(
                "Sled upright",
                x,
                side * 1.84,
                0.07,
                0.097,
                0.098,
                1.22,
                metal,
                0.024,
                coffee,
            )
    for j in range(2):
        coaster = obj(
            "PROP • Coaster " + str(j + 1),
            Vector((0.32, -0.83 + j * 0.77, 1.425)) * ft,
            col=room,
            parent=coffee,
        )
        spindle(
            "Leather disc",
            (0, 0, 0),
            (0, 0, 0.026),
            0.186,
            "Cognac leather",
            parent=coaster,
        )
    plant = obj("MOVE • Sofa plant", pos(35.35, 47.78), col=room)
    duplicate_parts(pot, plant)
    plant.scale = (0.86,) * 3
    plant.rotation_euler.z = 1.7
    close = shot("62_Sofa", (44, 59.7, 4.42), (35.55, 53.25, 1.98), 26)
    approach = shot("63_Approach", (40.5, 65.1, 5.22), (41.7, 51.7, 3.2), 22)
    s.camera = approach
s.render.filepath = "//frame_"
marks.hide_render = True
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / f"OATC-{version}.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 12
views = [
    (skyline, 0, 0),
    (skyline, 1, 0),
    (west, 0, 0),
    (west, 1, 0),
    (avshot, 1, 0),
    (plan, 1, 0),
    (cross, 1, 0),
    (head, 1, 0),
    (reverse, 1, 0),
    (doorway, 0, 0),
    (hall, 1, 0),
    (hall, 1, 1),
    (west, 1, 1),
]
if lounge:
    args.remove("lounge")
    views = [
        (close, 0, 0),
        (approach, 1, 0),
        (skyline, 0, 0),
        (plan, 1, 0),
        (cross, 1, 0),
        (close, 0, 1),
    ]
for cam, cast, closed in views:
    if args and cam.name[:2] not in args:
        continue
    marks.hide_render = not cast
    s.camera = cam
    s["Blinds • Conference"] = float(closed)
    door["Open"] = float(cam in (doorway, approach) if lounge else cam == doorway)
    door.update_tag()
    s.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(
        out / (cam.name + ("-private" if closed else "-six" if cast else "") + ".png")
    )
    bpy.ops.render.render(write_still=True)
