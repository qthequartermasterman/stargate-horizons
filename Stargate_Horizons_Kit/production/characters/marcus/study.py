"""Build a neutral, fully dressed character study from the fitted base."""

import math
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Vector

out = Path(__file__).resolve().parent / "build"
s = bpy.context.scene
body = s.objects["Marcus Reed"]
rig = s.objects["Marcus.RIG"]


def obj(name, data):
    o = bpy.data.objects.new(name, data)
    s.collection.objects.link(o)
    return o


def aim(o, pt):
    o.rotation_euler = (Vector(pt) - o.location).to_track_quat("-Z", "Y").to_euler()


def light(name, loc, power, size, color):
    d = bpy.data.lights.new(name, "AREA")
    d.energy = power
    d.color = color
    d.shape = "DISK"
    d.size = size
    o = obj(name, d)
    o.location = loc
    aim(o, (0, 0, 1.54))


s.render.engine = "CYCLES"
s.world = bpy.data.worlds.new("Studio")
s.world.color = (0.15, 0.172, 0.2)
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"
light("Window", (1.1, -1.6, 2.54), 83, 1.37, (1, 0.87, 0.74))
light("Bounce", (-1.24, -1.56, 1.65), 38, 1.8, (0.75, 0.88, 1))
light("Edge", (-0.55, 0.45, 2.38), 29, 0.87, (1, 0.9, 0.81))
light("Eye", (0, -1.52, 1.83), 7, 0.42, (1, 1, 1))


def camera(name, loc, pt, lens):
    c = obj(name, bpy.data.cameras.new(name))
    c.location = loc
    aim(c, pt)
    c.data.lens = lens
    return c


front = camera("Front", (0, -1.19, 1.736), (0, -0.1, 1.686), 86)
quarter = camera("Three-quarter", (-0.57, -1.05, 1.71), (0, -0.09, 1.69), 86)
full = camera("Full", (0, -4.85, 1.18), (0, 0, 0.94), 77)
s.render.resolution_percentage = 100
s.cycles.use_denoising = True
s.cycles.samples = 32
s.render.use_persistent_data = True


def render(c, file, w=900, h=900):
    s.camera = c
    s.render.resolution_x = w
    s.render.resolution_y = h
    s.render.filepath = str(out / (file + ".png"))
    bpy.ops.render.render(write_still=True)


print(
    "RIG", len(rig.data.bones), [o.name for o in rig.children if o.type == "MESH"][:16]
)
print("DEFORM", [(m.type, m.name) for m in body.modifiers])
print(
    "CTRL",
    [
        b.name
        for b in rig.pose.bones
        if b.name
        in (
            "head",
            "torso",
            "upper_arm_fk.L",
            "hand_ik.L",
            "jaw_master",
            "eyes",
            "f_index.01.L",
            "lid.T.L.002",
            "brow.T.L.002",
        )
    ],
)
# GROOM
sys.path.insert(0, str(out.parent))
from groom import groom

groom(body, rig)
# Materials
skin = body.active_material


def grain(mat, freq, h, amount):
    nt = mat.node_tree
    bs = nt.nodes["Principled BSDF"].inputs
    n = nt.nodes.new("ShaderNodeTexNoise")
    n.inputs["Scale"].default_value = freq
    n.inputs["Detail"].default_value = 2.5
    nt.links.new(nt.nodes.new("ShaderNodeTexCoord").outputs["Generated"], n.inputs[0])
    b = nt.nodes.new("ShaderNodeBump")
    b.inputs["Strength"].default_value = amount
    b.inputs["Distance"].default_value = h
    nt.links.new(n.outputs[0], b.inputs["Height"])
    nt.links.new(b.outputs[0], bs["Normal"])
    return bs


bs = grain(skin, 1160, 0.00056, 0.56)
bs["Specular IOR Level"].default_value = 0.32
bs["Roughness"].default_value = 0.505
# Vary skin reflectance at pore and cheek scale.
nt = skin.node_tree
noise = nt.nodes.new("ShaderNodeTexNoise")
noise.inputs["Scale"].default_value = 112
noise.inputs["Detail"].default_value = 5
rough = nt.nodes.new("ShaderNodeMapRange")
rough.inputs["To Min"].default_value = 0.28
rough.inputs["To Max"].default_value = 0.76
nt.links.new(noise.outputs[0], rough.inputs[0])
nt.links.new(rough.outputs[0], bs["Roughness"])
bs = grain(
    s.objects["Marcus Reed.male_casualsuit05"].active_material, 663, 0.0014, 0.61
)
bs["Sheen Weight"].default_value = 0.021


# Body stance
def point(name, direction):
    pb = rig.pose.bones[name]
    mat = pb.matrix.copy()
    q = (pb.tail - pb.head).rotation_difference(Vector(direction))
    mat = q.to_matrix().to_4x4() @ mat
    mat.translation = pb.head
    pb.matrix = mat
    bpy.context.view_layer.update()


for suffix, side in [(".L", 1), (".R", -1)]:
    rig.pose.bones["upper_arm_parent" + suffix]["IK_FK"] = 1
    rig.update_tag()
    bpy.context.view_layer.update()
    point("upper_arm_fk" + suffix, (side * 0.195, 0.08, -1))
    point("forearm_fk" + suffix, (-side * 0.094, -0.246, -1))
    point("hand_fk" + suffix, (-side * 0.13, -0.189, -1))
eye = s.objects["Marcus Reed.low-poly"].active_material.node_tree
hue = eye.nodes.new("ShaderNodeHueSaturation")
hue.inputs["Saturation"].default_value = 0.57
mult = eye.nodes.get("Mix (Legacy)") or next(
    node for node in eye.nodes if node.type == "MIX_RGB"
)
eye.links.new(mult.outputs[0], hue.inputs["Color"])
eye.links.new(hue.outputs[0], eye.nodes["Principled BSDF"].inputs[0])
for side in (".L", ".R"):
    for finger in ("index", "middle", "ring", "pinky"):
        for j in range(1, 4):
            rig.pose.bones[f"f_{finger}.0{j}" + side].rotation_euler.x = 0.22
    rig.pose.bones["lid.T" + side + ".002"].location.y = -0.00125
    rig.pose.bones["brow.T" + side + ".002"].location.y = 0.002
rig.pose.bones["eye_common"].location.y = 0.004
portrait = camera("Portrait", (-0.37, -1.21, 1.639), (0, -0.08, 1.657), 96)
rear = camera("Rear", (-0.55, 1.07, 1.73), (0, -0.03, 1.686), 86)
bpy.ops.mesh.primitive_plane_add(size=4.8, location=(0, 0, -0.004))
floor = bpy.context.object
floor.name = "Stage"
mat = bpy.data.materials.new("Slate")
mat.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (0.13, 0.13, 0.135, 1)
floor.data.materials.append(mat)
eye.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0.16
# Warm grey sweep, outside the camera paths.
vertices = []
for step in range(18):
    a = min(16, step) * math.pi / 32
    for x in (-6, 6):
        vertices.append(
            (x, 1.38 + math.sin(a), -0.004 + 1 - math.cos(a) + (5 if step == 17 else 0))
        )
sweep = bpy.data.meshes.new("Sweep")
sweep.from_pydata(vertices, [], [(i, i + 1, i + 3, i + 2) for i in range(0, 34, 2)])
wall = obj("Backdrop", sweep)
sweep.materials.append(mat)
for f in sweep.polygons:
    f.use_smooth = True
floor.scale.y = 0.58
light("Separation", (1.04, 0.14, 2.17), 12, 0.85, (0.86, 0.9, 1))
# Keep portrait changes out of the reusable file.
s.camera = quarter
s.render.resolution_x = s.render.resolution_y = 900
s.render.filepath = "//frame_"
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.object.select_all(action="DESELECT")
rig.select_set(True)
bpy.context.view_layer.objects.active = rig
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.overlay.show_overlays = False
bpy.ops.wm.save_as_mainfile(filepath=str(out / "Marcus-Reed.blend"), compress=True)
render(front, "front")
render(quarter, "quarter")
render(full, "full", 800, 1200)
render(rear, "rear")

rig.pose.bones["brow.T.R.002"].location.y = 0.004
rig.pose.bones["lid.T.R.002"].location.y = -0.0005
rig.pose.bones["head"].rotation_quaternion = Euler(
    (-0.044, 0.012, -0.126)
).to_quaternion()
rig.pose.bones["eye_common"].location = (-0.021, 0.004, 0)
render(portrait, "portrait", 900, 1000)
