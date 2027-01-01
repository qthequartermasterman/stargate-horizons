"""P • Technical lab, intake and evidence. Build from O."""

import sys
from math import pi, sin
from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
assert (
    "O • Observation" in bpy.data.collections and "P • Lab" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "P"
out.mkdir(exist_ok=True)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("P • " + n)
    s.collection.children.link(c)
    return c


room = group("Lab")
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


def shot(n, eye, aim, lens):
    d = bpy.data.cameras.new(n)
    d.clip_end = 170000
    d.lens = lens
    o = obj(n, pos(*eye), data=d, col=cams)
    o.rotation_euler = (pos(*aim) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


for o in bpy.data.collections["12 • Leadership"].objects:
    if 126 < 105 + o.location.x / ft < 210 and 0 < 80 - o.location.y / ft < 30:
        o.hide_render = o.hide_viewport = True


def finish(name, c, glow=0):
    m = bpy.data.materials.new("P • " + name)
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*c, 1)
    if glow:
        b.inputs["Emission Color"].default_value = (*c, 1)
        b.inputs["Emission Strength"].default_value = glow
    return m.name


blue = finish("Petrol enamel", (0.038, 0.126, 0.15))
stone = finish("Porcelain", (0.63, 0.67, 0.65))
mat = finish("Graphite rubber", (0.035, 0.052, 0.062))
steel = "Brushed steel"
cyan = finish("Signal", (0.17, 0.73, 0.84), 1.5)
amber = finish("Index", (0.96, 0.48, 0.076), 0.35)
strip = finish("Opal", (0.91, 0.96, 1), 3)
floor = finish("Seamless tile", (0.215, 0.257, 0.26))
box("Lab floor", 145.5, 15, 0, 38.6, 29.6, 0.023, floor)
# Give the evidence corner its own shades. Preserve the shared bay crossing intake.
shade = "Blinds • Evidence"
s[shade] = 0.0
s.id_properties_ui(shade).update(min=0, max=1)
for side in ["North", "East"]:
    for o in bpy.data.collections["02 • " + side].objects:
        if (
            o.name.startswith("Blinds")
            and 105 + o.location.x / ft > 186
            and 80 - o.location.y / ft < 30
        ):
            o.animation_data.drivers[0].driver.variables[0].targets[
                0
            ].data_path = f'["{shade}"]'
            o.name = shade


def unit(n, x, y, z=0, yaw=0):
    root = obj(n, pos(x, y, z))
    root.rotation_euler.z = yaw
    return root


def part(root, n, x, y, z, w, d, h, m, r=0.016):
    return box(n, x, y, z, w, d, h, m, r, root)


def entry(x, label):
    a = door(x, 30, -1, label)
    box("Reader", x - 2.56, 30.28, 3.52, 0.42, 0.18, 0.68, ink)
    box("Indicator", x - 2.56, 30.38, 4.05, 0.25, 0.02, 0.04, cyan)
    return a


def link(x, label):
    # Side partitions have the same 4 ft openings as the gallery.
    a = unit("OPEN • " + label, x, 16.85)
    a["Open"] = 0.0
    a.id_properties_ui("Open").update(min=0, max=1)
    drv = a.driver_add("rotation_euler", 2).driver
    v = drv.variables.new()
    v.name = "angle"
    v.targets[0].id = a
    v.targets[0].data_path = '["Open"]'
    drv.expression = "-1.570796*angle"
    part(a, "Transfer door", 0, -1.85, 0.04, 0.16, 3.7, 7.93, blue)
    for side in (-1, 1):
        part(a, "Push plate", side * 0.091, -3.24, 2.8, 0.04, 0.36, 1.2, steel)
        part(a, "Handle", side * 0.18, -3.24, 3, 0.18, 0.12, 0.76, ink)
    box("Plaque", x - 0.235, 18.6, 4.5, 0.07, 2.63, 0.91, navy)
    text("Destination", label.upper(), x - 0.285, 18.6, 4.96, 0.225, -pi / 2)
    return a


def bench(name, x, y, w, d, yaw=0, tone=blue):
    a = unit("MOVE • " + name, x, y, 0, yaw)
    part(a, "Composite worktop", 0, 0, 2.84, w, d, 0.16, stone, 0.045)
    part(a, "Apron", 0, 0, 2.53, w - 0.44, d - 0.4, 0.31, iron)
    for sign in (-1, 1):
        dx = sign * (w / 2 - 1.26)
        part(a, "Plinth", dx, 0, 0.035, 1.66, d - 0.74, 0.24, ink)
        part(a, "Cabinet", dx, 0, 0.27, 1.95, d - 0.5, 2.4, tone)
        for side in (-1, 1):
            for j in range(3):
                part(
                    a,
                    "Drawer",
                    dx,
                    side * (d / 2 - 0.19),
                    0.32 + j * 0.77,
                    1.83,
                    0.12,
                    0.73,
                    tone,
                )
                part(
                    a,
                    "Pull",
                    dx,
                    side * (d / 2 - 0.09),
                    0.88 + j * 0.77,
                    1.23,
                    0.09,
                    0.065,
                    steel,
                )
    return a


def screen(x, y, yaw=0):
    a = unit("MOVE • Analyzer", x, y, 3, yaw)
    part(a, "Base", 0, 0, 0, 1.25, 0.74, 0.064, iron)
    part(a, "Mount", 0, 0, 0.065, 0.21, 0.2, 1.42, steel)
    part(a, "Panel", 0, 0.16, 0.48, 2.83, 0.19, 1.67, ink, 0.05)
    part(a, "Display", 0, 0.26, 0.55, 2.69, 0.022, 1.54, navy)
    for j in range(45):
        part(
            a,
            "Trace",
            -1.23 + j * 0.055,
            0.28,
            1.19 + 0.19 * sin(j * 0.31) + 0.09 * sin(j * 0.91),
            0.05,
            0.01,
            0.054,
            cyan,
            0,
        )
    for j in range(6):
        part(
            a,
            "Channel",
            -1.08 + j * 0.43,
            0.28,
            0.74,
            0.33,
            0.01,
            0.085,
            amber if j == 4 else blue,
            0,
        )
    part(a, "Keyboard", 0, 1.53, 0, 1.68, 0.55, 0.075, ink)
    return a


def pendant(x, y, width):
    for dx in (-width * 0.38, width * 0.38):
        box("Drop", x + dx, y, 8.47, 0.036, 0.036, 3.02, iron)
    box("Baffle", x, y, 8.2, width, 0.89, 0.29, iron, 0.05)
    box("Diffuser", x, y, 8.16, width - 0.14, 0.77, 0.055, strip)
    light("Task pool", x, y, 8.11, 4, 110, (0.88, 0.95, 1))


def kit(x, y, z, turn=0):
    a = unit("PROP • Transit case", x, y, z, turn)
    part(a, "Shell", 0, 0, 0, 2.11, 1.51, 0.68, ink, 0.07)
    part(a, "Seal", 0, 0, 0.68, 2.14, 1.54, 0.047, steel)
    part(a, "Lid", 0, 0, 0.728, 2.11, 1.51, 0.21, ink, 0.054)
    for dx in (-0.77, 0.77):
        part(a, "Latch", dx, 0.78, 0.49, 0.18, 0.08, 0.31, steel)
    part(a, "Grip", 0, 0.82, 0.28, 0.73, 0.16, 0.125, iron)
    part(a, "Tape", -0.46, 0, 0.94, 0.74, 0.43, 0.012, amber)
    return a


lab = entry(145, "Device lab")
transfer = link(165, "Intake")
transfer.name = "OPEN • Lab to intake"
# Low island supports the evidence insert and two-shot on the same axis.
bench("Examination island", 145, 16, 11, 4.5)
pendant(145, 16, 9)
box("Work mat", 145, 16, 3, 6.7, 3.2, 0.04, mat, 0.02)
cell = unit("PROP • Power module", 145, 15.78, 3.04, -0.16)
part(cell, "Pack", 0, 0, 0, 2.05, 1.23, 0.45, steel, 0.08)
for j in range(12):
    part(cell, "Vane", -0.77 + j * 0.14, 0, 0.44, 0.084, 1.05, 0.086, iron)
for i in (-1, 1):
    part(cell, "Bumper", i * 0.98, 0, 0.012, 0.2, 1.29, 0.53, ink, 0.045)
part(cell, "Service band", 0.58, 0, 0.526, 0.22, 1.18, 0.02, amber)
part(cell, "Port", 0, 0.62, 0.11, 0.84, 0.06, 0.2, ink)
for j in range(5):
    part(cell, "Contact", -0.31 + j * 0.155, 0.659, 0.146, 0.069, 0.018, 0.12, brass)
kit(140.86, 16.35, 3, 0.06)
fixture("PROP • Log", "PROP • Brief 1", 149, 15.8, 0.12, 3)
mark("Examiner", "Floor 4", 143.36, 12.91, pi + 0.37)
mark("Agent", "Floor 3", 146.58, 12.91, pi - 0.37)
for i, x in enumerate([133, 145, 157]):
    bench("Instrument bay", x, 4.8, 9, 3.6)
    screen(x if i == 1 else x - 1, 3.74)
    fixture("MOVE • Lab chair", "MOVE • Conference South", x if i == 1 else x - 1, 7.9)
    a = unit("MOVE • Test rack", x + 2.6, 4.6, 3)
    for j in range(i + 2):
        part(a, "Instrument", 0, 0, j * 0.55, 2, 1.55, 0.53, stone)
        part(a, "Meter", -0.38, 0.78, j * 0.55 + 0.09, 0.94, 0.03, 0.32, ink)
        part(a, "Readout", -0.38, 0.81, j * 0.55 + 0.21, 0.58, 0.03, 0.046, cyan)
        for k in range(3):
            part(
                a,
                "Dial",
                0.24 + k * 0.24,
                0.83,
                j * 0.55 + 0.18,
                0.15,
                0.15,
                0.15,
                iron,
            )
    pendant(x, 4.8, 6)
for x in (133, 157):
    bench("Prep", x, 25.6, 9, 3.2, pi)
    screen(x, 26.4, pi)
    kit(x + 2.74, 25.5, 3, pi)
    fixture("MOVE • Prep chair", "MOVE • Conference South", x, 22.6, pi)
# Service wall
for j in range(4):
    y = 11 + j * 3
    box("Tall equipment cabinet", 127.85, y, 0.03, 2.61, 2.98, 7.8, iron, 0.04)
    box("Rack face", 129.19, y, 0.32, 0.08, 2.74, 7.23, mat)
    for k in range(10):
        box("Unit", 129.26, y, 0.54 + k * 0.68, 0.09, 2.43, 0.53, iron)
        box(
            "Status",
            129.32,
            y + 0.83,
            0.8 + k * 0.68,
            0.04,
            0.31,
            0.052,
            cyan if k % 3 else amber,
        )
box("Lab wall", 164.7, 6.8, 0.04, 0.15, 11.4, 10.8, blue)
text("Bay", "01   /   DEVICE EXAMINATION", 164.59, 6.8, 6, 0.48, -pi / 2)
# A replaceable board for episode-specific comparison stills and notes.
board = unit("MOVE • Lab board", 156.6, 29.71, 3.6, pi)
part(board, "Frame", 0, 0, 0, 10.6, 0.11, 4.66, steel)
part(board, "Enamel", 0, 0.07, 0.07, 10.46, 0.05, 4.52, stone)
for j in range(3):
    part(board, "Divider", -2.6 + j * 2.6, 0.11, 0.16, 0.024, 0.012, 4.26, blue)
for i in range(5):
    part(
        board,
        "Sample card",
        -4.4 + (i // 2) * 2.6 + (i % 2) * 1.13,
        0.124,
        2.34,
        1,
        0.017,
        1.32,
        "Paper",
    )
    part(
        board,
        "Sample detail",
        -4.4 + (i // 2) * 2.6 + (i % 2) * 1.13,
        0.14,
        2.77,
        0.83,
        0.017,
        0.71,
        mat,
    )
    part(
        board,
        "Tab",
        -4.4 + (i // 2) * 2.6 + (i % 2) * 1.13,
        0.16,
        3.56,
        0.39,
        0.023,
        0.15,
        amber,
    )
room = group("Intake")
intake = entry(175, "Intake")
store = link(186, "Evidence")
bench("Handoff", 175.4, 21, 11, 3.2, tone=wood)
pendant(175.4, 21, 8)
screen(179, 21.63, pi)
kit(175.5, 21, 3, -0.14)
fixture("PROP • Receipt", "PROP • Brief 1", 173.3, 21, 0.14, 3)
mark("Receiving", "Floor 5", 175, 18.52, pi)
mark("Courier", "Floor 3", 175.5, 23.55, 0)
bench("Documentation", 175.5, 5, 12, 3.6)
screen(172, 4)
fixture("MOVE • Clerk chair", "MOVE • Conference South", 172, 8.1)
pendant(175.5, 5, 9)
box("Imaging pad", 177.6, 5, 3, 4, 2.6, 0.055, mat)
kit(177.6, 5, 3.055)
box("Copy stand", 177.6, 3.58, 3, 0.18, 0.21, 3.2, steel)
box("Camera arm", 177.6, 4.34, 6, 0.2, 1.6, 0.16, iron)
box("Camera", 177.6, 5, 5.56, 0.66, 0.54, 0.49, ink)
for i in range(3):
    x = 167 + i * 2.13
    for j in range(4):
        z = 0.09 + j * 1.92
        box("Receiving locker", x, 28.46, z, 2.1, 2.33, 1.89, blue)
        box("Lock", x + 0.74, 27.24, z + 0.7, 0.23, 0.11, 0.49, ink)
        text("Bin", f"{chr(65 + i)}{4 - j}", x - 0.54, 27.26, z + 1.37, 0.26, pi)
room = group("Evidence")
# Offset the sealed container bays to keep the east-west transfer path visible.
for row, y in enumerate((6, 24)):
    for j, x in enumerate((190, 198, 205.6)):
        for dx in (-1.56, 1.56):
            for dy in (-3.75, 3.75):
                box("Upright", x + dx, y + dy, 0.02, 0.14, 0.14, 7.92, iron)
        for k in range(5):
            z = 0.26 + k * 1.83
            box("Deck", x, y, z, 3.36, 7.8, 0.14, steel)
            if k == 4:
                continue
            for i in range(3):
                if (row + 2 * j + 3 * k + i) % 7 == 0:
                    continue
                cy = y + (i - 1) * 2.46
                m = blue if (k + j + i) % 4 == 0 else "Kraft"
                box("Archive tote", x, cy, z + 0.14, 2.84, 2.18, 1.24, m, 0.045)
                box("Lid", x, cy, z + 1.37, 2.92, 2.27, 0.18, m)
                for side in (-1, 1):
                    box("ID", x + side * 1.43, cy, z + 0.61, 0.035, 1.26, 0.51, "Paper")
                    box(
                        "Index",
                        x + side * 1.46,
                        cy - 0.43,
                        z + 0.62,
                        0.035,
                        0.19,
                        0.47,
                        amber,
                    )
        side = 1 if row == 0 else -1
        box("End label", x, y + side * 3.8, 6.2, 3.18, 0.13, 1, blue)
        text(
            "Aisle",
            f"{'AB'[row]}   /   0{j + 1}",
            x,
            y + side * 3.9,
            6.7,
            0.46,
            0 if row == 0 else pi,
        )
for x in (194, 202):
    for y in (6, 24):
        light("Aisle", x, y, 9.85, 5, 100, (1, 0.92, 0.79))
wide = shot("94_Lab", (155, 27.9, 5.3), (144, 13, 4.2), 25)
two = shot("95_Pair", (145, 23, 5.16), (145, 14, 4.45), 38)
detail = shot("96_Module", (147, 19.7, 5.8), (145, 15.8, 3.33), 51)
handoff = shot("97_Intake", (166.1, 23.6, 5.16), (175.5, 21, 4.2), 30)
path = shot("98_Transfer", (158, 15, 5.15), (181, 15, 4.33), 30)
archive = shot("99_Archive", (188.2, 12.9, 5.18), (203, 17, 4.4), 22)
aisle = shot("103_Aisle", (194, 16.5, 5.2), (194, 5, 4.1), 29)
plan = shot("100_Plan", (168, 15, 100), (168, 15, 0), 35)
plan.data.type = "ORTHO"
plan.data.ortho_scale = 93 * ft
plan.data.clip_start = 93.05 * ft
reverse = shot("101_Reverse", (145, 9, 5.85), (145, 18, 3.85), 24)
copy = shot("102_Copy", (183, 13, 5.1), (175, 5, 4), 28)
s.camera = wide
cast.hide_render = cast.hide_viewport = True
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-P.blend"))
s.render.resolution_percentage = 50
s.render.use_persistent_data = True
s.cycles.samples = 10
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam in [two, reverse, plan, aisle, wide, handoff, archive, path, detail, copy]:
    if args and cam.name.split("_")[0] not in args:
        continue
    s.camera = cam
    cast.hide_render = cast.hide_viewport = cam == plan
    s[shade] = float(cam in (archive, aisle))
    for leaf in (transfer, store, lab, intake):
        leaf["Open"] = float(cam == plan or (cam == path and leaf in (transfer, store)))
        leaf.update_tag()
    bpy.context.view_layer.update()
    s.render.filepath = str(out / (cam.name + ".png"))
    bpy.ops.render.render(write_still=True)
