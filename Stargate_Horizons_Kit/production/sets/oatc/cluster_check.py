"""Reopen X, check motion and eye lines, then append library props in isolation."""

from pathlib import Path

import bpy
from mathutils import Vector

s = bpy.context.scene
dg = bpy.context.evaluated_depsgraph_get()
assert s.camera.name == "147 • Cluster"
assert all(i.packed_file for i in bpy.data.images if i.source == "FILE" and i.users)
assert not bpy.data.libraries
assert (
    sum(
        o.type == "CAMERA" and o.name[:3].isdigit() and 147 <= int(o.name[:3]) <= 156
        for o in s.objects
    )
    == 10
)


def sight(x, maya, owen):
    a = Vector((x - 105, 80 - 73.95, maya)) * 0.3048
    b = Vector((x - 105, 80 - 82.05, owen)) * 0.3048
    hit, _, _, _, ob, _ = s.ray_cast(dg, a, b - a, distance=(b - a).length)
    return ob.name if hit else None


assert not sight(10, 4.27, 4.27)
assert sight(19, 4.27, 4.27) == "signal • display"
assert not sight(19, 4.27, 4.4)
print("Seated checks passed, including Owen raising eye height to 4.40 ft")
roots = []
for who in ["Marcus", "Maya", "Elena", "Owen"]:
    roots.extend(
        [
            "TURN • " + who,
            "MOVE • Chair • " + who,
            "MOVE • " + (who + " keyboard" if who != "Owen" else "Mechanical keyboard"),
        ]
    )
roots.extend(
    [
        "MOVE • " + name
        for name in [
            "Maya map",
            "Elena • rack",
            "Elena • optics",
            "Marcus • print",
            "Marcus • lamp",
            "clipboard",
            "Maya • calculator",
            "Marcus coffee",
        ]
    ]
)
delta = Vector((0, 0, 0.05))
pairs = []
for name in roots:
    root = s.objects[name]
    children = [o for o in root.children_recursive if not o.hide_render]
    assert children
    pairs.extend((o, o.matrix_world.translation.copy()) for o in children)
    root.location += delta
bpy.context.view_layer.update()
assert all((o.matrix_world.translation - p - delta).length < 0.0001 for o, p in pairs)
print(len(roots), "moving assemblies verified")


def check_calipers(control):
    slide = next(
        o for o in control.children_recursive if o.name.startswith("Measuring slide")
    )
    depth = next(o for o in slide.children if o.name.startswith("Depth blade"))
    segments = {o.name[4:6]: o for o in slide.children if o.name.startswith("LCD ")}
    assert len(segments) == 35
    patterns = [
        "012345",
        "12",
        "01346",
        "01236",
        "1256",
        "02356",
        "023456",
        "012",
        "0123456",
        "012356",
    ]
    for value in (0.0, 1.23, 54.67, 89.01, 150.0, 30.18):
        control["opening_mm"] = value
        control.update_tag()
        bpy.context.view_layer.update()
        assert abs(slide.location.x * 1000 - value) < 0.001
        tip = depth.matrix_world @ Vector((0.098, 0, 0))
        assert (
            abs((slide.parent.matrix_world.inverted() @ tip).x * 1000 - 219 - value)
            < 0.01
        )
        digits = f"{value:6.2f}".replace(".", "")
        for j, digit in enumerate(digits):
            visible = "".join(
                str(k) for k in range(7) if segments[f"{j}{k}"].scale.x > 0.5
            )
            assert visible == ("" if digit == " " else patterns[int(digit)]), (
                value,
                j,
                visible,
                digit,
            )
    print("Caliper slide, depth rod and digits passed")


check_calipers(s.objects["MOVE • Elena • calipers"])

target = Path(__file__).resolve().parent / "build" / "X" / "OATC-Props.blend"
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(str(target), link=False, assets_only=True) as (src, dst):
    dst.collections = src.collections
    dst.materials = src.materials
assert len(dst.collections) == 19 and len(dst.materials) == 10
for c in dst.collections:
    bpy.context.scene.collection.children.link(c)
bpy.context.view_layer.update()
for c in dst.collections:
    objects = list(c.objects)
    assert len([o for o in objects if not o.parent]) == 1
    coords = [
        o.matrix_world @ Vector(v)
        for o in objects
        if o.type == "MESH"
        for v in o.bound_box
    ]
    assert coords and max(v.length for v in coords) < 1.25, c.name
    # The feet of the soldering station are curves, below the metal chassis.
    if not c.name.endswith("Soldering station"):
        assert abs(min(v.z for v in coords)) < 0.001, c.name
    print(c.name, "lowest mesh point", round(min(v.z for v in coords), 4))
assert all(i.packed_file for i in bpy.data.images if i.source == "FILE" and i.users)
check_calipers(next(o for o in bpy.context.scene.objects if "opening_mm" in o))
print("Library append passed")
