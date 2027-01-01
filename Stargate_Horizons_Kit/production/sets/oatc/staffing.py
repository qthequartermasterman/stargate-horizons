"""Build the surrounding workstations and two optional background levels from L."""

import sys
from math import pi
from pathlib import Path
from random import Random

import bpy
from mathutils import Vector

scene = bpy.context.scene
assert (
    "L • Lounge" in bpy.data.collections and "M • Day shift" not in bpy.data.collections
)
out = Path(__file__).resolve().parent / "build" / "M"
out.mkdir(exist_ok=True)
rng = Random(804)
ft = 0.3048


def pos(x, y, z=0):
    return Vector((x - 105, 80 - y, z)) * ft


def group(n):
    c = bpy.data.collections.new("M • " + n)
    scene.collection.children.link(c)
    return c


staff = group("Day shift")
extra = group("Additional staff")
team = group("Team marks")
cams = group("Views")


def obj(c, n, loc, parent=None, data=None):
    o = bpy.data.objects.new(n, data)
    c.objects.link(o)
    o.parent = parent
    o.location = loc
    if data is None:
        o.empty_display_size = 0.11
    return o


def child(p, n, xyz, data=None):
    return obj(p.users_collection[0], n, Vector(xyz) * ft, p, data)


def color(n, rgb):
    m = bpy.data.materials.new("M • " + n)
    m.diffuse_color = (*rgb, 1)
    m.node_tree.nodes.get("Principled BSDF").inputs[
        "Base Color"
    ].default_value = m.diffuse_color
    return m.name


black = "Charcoal polymer"
metal = "Powder coat"
paper = "Paper"
walnut = "K • Oiled walnut"
cloth = [
    color(str(i), rgb)
    for i, rgb in enumerate(
        [
            (0.039, 0.078, 0.117),
            (0.081, 0.17, 0.162),
            (0.27, 0.32, 0.37),
            (0.13, 0.12, 0.155),
            (0.19, 0.085, 0.057),
            (0.37, 0.43, 0.43),
        ]
    )
]
wood = color("Beech", (0.34, 0.217, 0.127))
fabric = color("Acoustic felt", (0.098, 0.137, 0.15))
skin = [
    color("Clay " + str(i), rgb)
    for i, rgb in enumerate(
        [
            (0.56, 0.35, 0.21),
            (0.33, 0.174, 0.092),
            (0.17, 0.075, 0.04),
            (0.66, 0.43, 0.3),
        ]
    )
]
hair = [black, "Walnut", metal, "Graphite"]
cache = {}


def box(p, n, x, y, z, w, d, h, m, r=0):
    key = (w, d, h, m)
    if key not in cache:
        mesh = bpy.data.meshes.new(n)
        mesh.from_pydata(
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
        mesh.materials.append(bpy.data.materials[m])
        cache[key] = mesh
    o = child(p, n, (x, y, z + h / 2), cache[key])
    if r:
        mod = o.modifiers.new("Edges", "BEVEL")
        mod.width = ft * r
        mod.segments = 2
        mod.harden_normals = True
    return o


sphere = scene.objects["Owen.003"].data


def oval(p, n, loc, scale, m):
    o = child(p, n, loc, sphere)
    o.scale = Vector(scale) * ft
    o.material_slots[0].link = "OBJECT"
    o.material_slots[0].material = bpy.data.materials[m]
    return o


def limb(p, a, b, m, r):
    a, b = Vector(a), Vector(b)
    o = oval(p, "Limb", (a + b) / 2, (r, r, (a - b).length * 0.56), m)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()


def person(col, name, x, y, turn, standing=False, pose=0):
    p = obj(col, "CAST • " + name, pos(x, y, 0.025))
    p.rotation_euler.z = turn
    top, face, haircut = rng.choice(cloth), rng.choice(skin), rng.choice(hair)
    waist = 2.98 if standing else 1.795
    height = rng.uniform(0.92, 1.06)
    shoulder = waist + 1.35 * height
    lean = 0 if standing else rng.uniform(0.08, 0.28)
    oval(
        p,
        "Jacket",
        (0, lean * 0.6, waist + 0.65 * height),
        (0.62, 0.38, 1.02 * height),
        top,
    ).rotation_euler.x = -lean * 0.6
    oval(p, "Lap", (0, 0, waist), (0.55, 0.39, 0.32), black)
    limb(p, (0, lean, shoulder), (0, lean, shoulder + 0.6), face, 0.2)
    h = shoulder + 0.89 * height
    oval(p, "Head", (0, lean + 0.06, h), (0.344, 0.37, 0.476), face)
    oval(p, "Hair", (0, lean - 0.028, h + 0.226), (0.354, 0.378, 0.305), haircut)
    if rng.random() < 0.29:
        oval(p, "Bun", (0, lean - 0.38, h + 0.1), (0.18, 0.19, 0.195), haircut)
    for side in (-1, 1):
        knee = (
            side * 0.33,
            0.08 if standing else 1.22,
            waist * 0.53 if standing else 1.56,
        )
        ankle = (side * 0.36, 0.19 * side if standing else 1.25, 0.21)
        limb(p, (side * 0.28, 0, waist), knee, black, 0.238)
        limb(p, knee, ankle, black, 0.177)
        oval(p, "Shoe", (ankle[0], ankle[1] + 0.18, 0.16), (0.17, 0.386, 0.155), black)
        elbow = (side * 0.78, lean + (0.06 if standing else 0.34), shoulder - 0.82)
        wrist = (side * 0.48, 1.59, 2.72)
        if standing:
            wrist = (side * 0.38, 0.6, shoulder - 0.94)
        if pose and side == 1:
            wrist = (0.31, lean + 0.56, h - 0.34)
        limb(p, (side * 0.51, lean, shoulder), elbow, top, 0.193)
        limb(p, elbow, wrist, top, 0.149)
        oval(p, "Hand", wrist, (0.136, 0.175, 0.131), face)
    if standing and not pose:
        box(
            p, "Folder", 0, 0.65, shoulder - 1.22, 0.81, 0.09, 0.67, "Kraft", 0.03
        ).rotation_euler.x = -0.25
    return p


# Keep the existing shelf, lockers, lounge and central filing pedestals.
north = bpy.data.collections["10 • Investigation"]
for o in list(north.objects):
    if 43 < 80 - o.location.y / ft < 60 and not o.name.startswith("File pedestal"):
        bpy.data.objects.remove(o, do_unlink=True)
old = bpy.data.collections["13 • Division"]
old.hide_viewport = old.hide_render = True
# Use the existing swivel chair and the office's shared, fictional screen graphics.
chair = scene.objects["MOVE • Chair • Owen"]
screens = {}
for key in ["notes", "ledger", "map", "links", "sample", "trace", "off"]:
    data = scene.objects["Insert • notes"].data.copy()
    data.materials[0] = bpy.data.materials[
        "Display" if key == "off" else "Print • " + key
    ]
    screens[key] = data


def workstation(c, area, slot, x, y, side, kind, accent):
    code = f"{area} {slot + 1:02}"
    turn = 0 if side == 1 else pi
    root = obj(c, "DESK • " + code, pos(x, y))
    root.rotation_euler.z = turn
    width = 7 if area == "North" else 5.98
    box(root, "Top", 0, 0, 2.34, width, 2.68, 0.16, wood, 0.035)
    for dx in [-1, 1]:
        box(
            root, "End frame", dx * (width / 2 - 0.28), 0, 0.03, 0.14, 2.29, 2.31, metal
        )
    box(root, "Cable trough", 0, 1.07, 1.79, width - 0.72, 0.31, 0.49, black)
    if side == 1 and area != "North":
        box(root, "Low divider", 0, 1.35, 2.51, 5.94, 0.075, 0.78, fabric, 0.03)
        box(root, "Binding", 0, 1.35, 3.27, 5.94, 0.085, 0.035, accent)
    box(root, "Pedestal", -1.9, -0.12, 0.11, 1.16, 2.04, 2.21, metal, 0.035)
    for z in [0.19, 1.19, 1.74]:
        box(
            root,
            "Drawer",
            -1.9,
            -1.157,
            z,
            1.115,
            0.05,
            0.97 if z < 1 else 0.505,
            metal,
            0.018,
        )
        box(
            root,
            "Pull",
            -1.9,
            -1.2,
            z + (0.79 if z < 1 else 0.35),
            0.51,
            0.058,
            0.058,
            black,
        )
    chair_y = y + side * 2.53
    swivel = obj(c, "CHAIR • " + code, pos(x, chair_y))
    swivel.rotation_euler.z = (
        turn + rng.uniform(-0.052, 0.052) if kind else turn + rng.uniform(-0.43, 0.43)
    )
    for src in chair.children:
        ch = src.copy()
        c.objects.link(ch)
        ch.parent = swivel
    if kind:
        person(
            staff if kind == 1 else extra, code, x, chair_y, turn, pose=(slot % 6 == 1)
        )
    boxed = kind == 0 and slot % 5 == 0
    for j, u in enumerate(
        (-0.94, 1.13) if not boxed and slot % 4 == 2 else (rng.uniform(-0.34, 0.34),)
    ):
        key = (
            rng.choice(["notes", "ledger", "map", "links", "sample", "trace"])
            if kind or not boxed and slot % 2
            else "off"
        )
        mount = child(root, "Monitor • " + code, (u, 0.66, 2.5))
        mount.rotation_euler.z = (0.16 if j else -0.16) if slot % 4 == 2 else u * 0.5
        box(mount, "Foot", 0, 0, 0, 0.73, 0.47, 0.05, black, 0.02)
        box(mount, "Stem", 0, 0.05, 0.05, 0.126, 0.112, 1.22, metal)
        box(mount, "Bezel", 0, -0.096, 0.61, 1.985, 0.132, 1.16, black, 0.034)
        screen = child(mount, "Screen", (0, -0.165, 1.19), screens[key])
        screen.scale = (0.86, 0.86, 1)
        screen.rotation_euler.x = pi / 2
    box(root, "Keyboard", 0, -0.63, 2.5, 1.54, 0.51, 0.06, black, 0.021)
    for row in range(4):
        box(root, "Keys", 0, -0.79 + row * 0.11, 2.56, 1.46, 0.086, 0.025, metal)
    box(root, "Mouse", 1, -0.64, 2.5, 0.25, 0.39, 0.134, metal, 0.06)
    if boxed:
        box(root, "Archive box", -2.15, 0, 2.5, 1.34, 1.65, 0.95, "Kraft", 0.026)
        box(root, "Carton lid", -2.15, 0, 3.44, 1.38, 1.69, 0.15, "Kraft")
        box(root, "Handle", -2.15, -0.837, 3.12, 0.44, 0.02, 0.124, black)
        box(root, "Contents", -2.15, -0.837, 2.72, 0.75, 0.024, 0.24, paper)
    elif slot % 3 != 1:
        for j in range(rng.randint(2, 4)):
            x0 = -width / 2 + 0.16 + 0.221 * j
            box(
                root,
                "Binder",
                x0,
                0.65,
                2.5,
                0.21,
                0.89,
                1.11,
                rng.choice([accent, black, "Navy"]),
                0.014,
            )
            box(root, "Index", x0, 0.197, 2.85, 0.161, 0.018, 0.47, paper)
    else:
        box(
            root, "Closed notebook", -1.89, -0.37, 2.5, 0.84, 1.12, 0.086, accent, 0.026
        ).rotation_euler.z = 0.13
    for j in range(rng.randint(1, 4)):
        o = box(
            root,
            "Case file",
            1.91,
            -0.49,
            2.5 + 0.059 * j,
            0.88,
            1.04,
            0.058,
            rng.choice([paper, "Kraft", accent]),
            0.009,
        )
        o.rotation_euler.z = rng.uniform(-0.14, 0.14)
    if slot % 3:
        mug = child(root, "Ceramic tumbler", (-1.13 if boxed else -1.31, -0.63, 2.5))
        for src in scene.objects["PROP • Cup 1"].children:
            o = src.copy()
            c.objects.link(o)
            o.parent = mug
    if slot in (1, 8, 12, 15) and not boxed:
        plant = child(root, "Desk plant", (2.5, 0.69, 2.5))
        plant.scale = (0.235,) * 3
        plant.rotation_euler.z = slot
        for src in scene.objects["MOVE • Sofa plant"].children:
            o = src.copy()
            c.objects.link(o)
            o.parent = plant
    return root


areas = [
    (
        "North",
        [(x, y, sign) for x in (9, 18) for y, sign in [(49, -1), (54, 1)]],
        2,
        1,
        "Navy",
    ),
    (
        "Support",
        [(x, 109.7 + sign * 1.35, sign) for x in (37, 43, 49, 55) for sign in (-1, 1)],
        5,
        1,
        "Brass",
    ),
]
for i, x0 in enumerate([4, 39, 74]):
    areas.append(
        (
            "South " + chr(65 + i),
            [
                (x0 + 3 + j * 6, y + sign * 1.35, sign)
                for y in [136.7, 153.7]
                for j in range(5)
                for sign in (-1, 1)
            ],
            [9, 10, 9][i],
            4,
            ["Navy", "Cognac leather", fabric][i],
        )
    )
for area, places, n, add, accent in areas:
    c = group(area)
    kinds = [1] * n + [2] * add + [0] * (len(places) - n - add)
    rng.shuffle(kinds)
    for i, (x, y, side) in enumerate(places):
        workstation(c, area, i, x, y, side, kinds[i], accent)
# Carry the gallery clearance from shot J into the populated set.
bay = list(bpy.data.collections["E • West bay"].objects)
idx = next(
    i
    for i, o in enumerate(bay)
    if o.name.startswith("Planter") and abs(o.location.x - pos(26, 57).x) < 0.01
)
fixtures = group("Common areas")
pot = obj(fixtures, "MOVE • Gallery plant", pos(29.65, 62.1))
for o in bay[idx : idx + 58]:
    assert o.name.split(".")[0] in ("Planter", "Soil", "Stem", "Leaf")
    o.parent = pot
    o.location -= pos(26, 57)
for x, y, size in [(72, 103, 1.24), (4.2, 144.7, 1.15), (71.5, 123, 0.98)]:
    pot = obj(fixtures, "MOVE • Common plant", pos(x, y))
    pot.scale = (size,) * 3
    for src in scene.objects["MOVE • Sofa plant"].children:
        ch = src.copy()
        fixtures.objects.link(ch)
        ch.parent = pot
for i, (x, y, turn) in enumerate(
    [
        (16, 59.7, -0.35),
        (48, 115.25, 2.7),
        (36.2, 142, -1.3),
        (69.9, 145, 0.85),
        (72.1, 144, -1.97),
    ]
):
    person(staff, "Floor " + str(i + 1), x, y, turn, True, i in (1, 3))
for i, (x, y, turn) in enumerate(
    [(17, 42, 2.86), (26, 97, -1.1), (58, 126, 0.7), (12, 146, -1.6)]
):
    person(extra, "Additional " + str(i + 1), x, y, turn, True, i == 0)
for o in bpy.data.collections["15 • Scale figures"].objects:
    if o.name.split(".")[0] in ["Marcus", "Maya", "Elena", "Owen"]:
        ch = o.copy()
        team.objects.link(ch)
        ch.hide_render = ch.hide_viewport = False


def shot(n, eye, look, lens):
    d = bpy.data.cameras.new(n)
    d.lens = lens
    d.clip_end = 170000
    cam = obj(cams, n, pos(*eye), data=d)
    cam.rotation_euler = (pos(*look) - cam.location).to_track_quat("-Z", "Y").to_euler()
    return cam


northcam = shot("64_North", (25.6, 62, 5.2), (12, 51, 3.64), 30)
support = shot("65_Support", (27, 103, 5.25), (46, 109.8, 3.4), 31)
south = shot("66_South", (102, 145, 5.3), (37, 145, 3.6), 28)
aisle = shot("67_Aisle", (35.8, 126, 5.28), (24, 139, 3.5), 28)
home = shot("68_Home", (43.5, 93, 5.25), (18, 76, 3.92), 30)
gallery = shot("71_Gallery", (25, 36.7, 5.4), (12.7, 53, 3.8), 32)
layer = shot("69_Depth", (24, 91, 5.38), (12, 65, 3.8), 35)
overview = shot("70_Plan", (105, 80, 240), (105, 80, 0), 35)
overview.data.type = "ORTHO"
overview.data.ortho_scale = 292 * ft
overview.data.clip_start = (240 - 7.2) * ft
team.hide_render = team.hide_viewport = extra.hide_render = extra.hide_viewport = True
scene.camera = home
scene.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "OATC-M.blend"))
scene.render.resolution_percentage = 50
scene.render.use_persistent_data = True
scene.cycles.samples = 7
args = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
for cam in [
    layer,
    gallery,
    northcam,
    support,
    south,
    aisle,
    home,
    scene.objects["61_Skyline"],
    scene.objects["15_DeskView"],
    scene.objects["20_Desk"],
    overview,
]:
    if args and cam.name[:2] not in args:
        continue
    scene.camera = cam
    team.hide_render = team.hide_viewport = cam in [northcam, support, south, aisle]
    for busy in [False, True] if cam in [layer, south, gallery, support] else [False]:
        extra.hide_viewport = extra.hide_render = not busy
        scene.render.filepath = str(
            out / (cam.name + ("-busy" if busy else "") + ".png")
        )
        bpy.ops.render.render(write_still=True)

# Temporary sightline alternative. Preserve approved plant scales in the saved file.
if not args or "plants" in args:
    extra.hide_viewport = extra.hide_render = True
    team.hide_render = team.hide_viewport = False
    for camera in ("20_Desk", "62_Sofa"):
        scene.camera = scene.objects[camera]
        for small in (False, True):
            if camera == "20_Desk" and not small and not args:
                continue
            for name, height in [
                ("MOVE • Sofa plant", 0.86),
                ("MOVE • Conference plant", 1.13),
                ("MOVE • Gallery plant", 1),
            ]:
                scene.objects[name].scale = (height * (0.51 if small else 1),) * 3
            scene.render.filepath = str(
                out / (camera + ("-low" if small else "") + ".png")
            )
            bpy.ops.render.render(write_still=True)

# Isolate the only plant in the foreground of Barrett's view.
if not args or "single" in args:
    extra.hide_viewport = extra.hide_render = True
    team.hide_render = team.hide_viewport = False
    scene.objects["MOVE • Sofa plant"].scale = (0.86,) * 3
    scene.objects["MOVE • Gallery plant"].scale = (1.0,) * 3
    scene.objects["MOVE • Conference plant"].scale = (0.61,) * 3
    for camera in ("20_Desk", "53_West"):
        scene.camera = scene.objects[camera]
        scene.render.filepath = str(out / (camera + "-single.png"))
        bpy.ops.render.render(write_still=True)
