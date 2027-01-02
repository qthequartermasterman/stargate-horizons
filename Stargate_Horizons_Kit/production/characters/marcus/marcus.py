"""Marcus Reed | MPFB body + Rigify face and body. Run with factory startup."""

from pathlib import Path

import addon_utils
import bpy

out = Path(__file__).resolve().parent / "build"
assets = out / "assets"

bpy.ops.wm.read_factory_settings(use_empty=True)
for mod in ["rigify", "bl_ext.user_default.mpfb"]:
    if not addon_utils.enable(mod, default_set=True):
        raise RuntimeError(mod)
from bl_ext.user_default.mpfb.services.humanservice import HumanService as Human
from bl_ext.user_default.mpfb.services.rigservice import RigService
from bl_ext.user_default.mpfb.services.targetservice import TargetService as Target

s = bpy.context.scene
spec = Target.get_default_macro_info_dict()
spec.update(
    gender=1.0,
    age=0.56,
    weight=0.54,
    muscle=0.70,
    height=0.55,
    proportions=0.69,
    race={"african": 0.96, "asian": 0.02, "caucasian": 0.02},
)
body = Human.create_human(macro_detail_dict=spec, scale=0.1)
body.name = "Marcus Reed"
body.use_shape_key_edit_mode = True
bpy.context.view_layer.objects.active = body
body.select_set(True)
bpy.context.view_layer.update()
print(
    "BODY",
    body.location,
    body.dimensions,
    len(body.data.vertices),
    [v.name for v in body.vertex_groups if "head" in v.name][:18],
)
details = {
    "head-square": 0.29,
    "head-scale-horiz-incr": 0.16,
    "chin-width-incr": 0.19,
    "chin-prominent-incr": 0.22,
    "chin-height-decr": 0.08,
    "nose-scale-horiz-incr": 0.16,
    "nose-scale-depth-incr": 0.07,
    "nose-width1-incr": 0.13,
    "mouth-scale-horiz-incr": 0.26,
    "eyebrows-trans-down": 0.01,
    "head-scale-vert-decr": 0.17,
}
for side in ("l", "r"):
    details[side + "-cheek-bones-incr"] = 0.21
    details[side + "-cheek-volume-decr"] = 0.15
Target.bulk_load_targets(body, [{"target": k, "value": v} for k, v in details.items()])
bpy.context.view_layer.update()
meta = Human.add_builtin_rig(body, "rigify.human")


def surface(ob, name, path, tint, rough=0.5, alpha=False, gray=False):
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    bs = nt.nodes["Principled BSDF"].inputs
    bs["Roughness"].default_value = rough
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(str(path), check_existing=True)
    tex.image.pack()
    c = tex.outputs[0]
    if gray:
        desat = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(c, desat.inputs[0])
        c = desat.outputs[0]
    mult = nt.nodes.new("ShaderNodeMixRGB")
    mult.blend_type = "MULTIPLY"
    mult.inputs[0].default_value = 1
    nt.links.new(c, mult.inputs[1])
    mult.inputs[2].default_value = (*tint, 1)
    nt.links.new(mult.outputs[0], bs[0])
    if alpha:
        nt.links.new(tex.outputs[1], bs["Alpha"])
    ob.data.materials.clear()
    ob.data.materials.append(m)
    for f in ob.data.polygons:
        f.use_smooth = True
    return m


skin = surface(
    body,
    "Reed • skin",
    next((assets / "skins" / "middleage_african_male").glob("*.png")),
    (0.72, 0.70, 0.68),
    0.5,
)
bs = skin.node_tree.nodes["Principled BSDF"].inputs
bs["Subsurface Weight"].default_value = 0.085
bs["Subsurface Scale"].default_value = 0.002


def attach(kind, key, file=None, tint=(1, 1, 1), rough=0.53):
    folder = assets / kind / key
    ob = Human.add_mhclo_asset(
        str(folder / (key + ".mhclo")),
        body,
        asset_type=kind,
        subdiv_levels=1,
        material_type="NONE",
    )
    if file is None:
        file = next(folder.glob("*png"))
    elif isinstance(file, str):
        file = folder / file
    surface(
        ob,
        "Reed • " + key,
        file,
        tint,
        rough,
        kind in ["eyebrows", "eyelashes"],
        kind == "clothes",
    )
    return ob


eyes = attach(
    "eyes",
    "low-poly",
    assets / "eyes/materials/brown_eye.png",
    (0.49, 0.48, 0.47),
    0.155,
)
brow = attach("eyebrows", "eyebrow012", tint=(0.12, 0.08, 0.066))
lashes = attach("eyelashes", "eyelashes01", tint=(0.1, 0.08, 0.07))
teeth = attach("teeth", "teeth_base")
tongue = attach("tongue", "tongue01")
jacket = attach(
    "clothes",
    "male_casualsuit05",
    "male_casualsuit05_diffuse.png",
    (0.086, 0.089, 0.101),
    0.76,
)
shoes = attach("clothes", "shoes04", "shoes04_diffuse.png", (0.36, 0.36, 0.38), 0.43)
mod = body.modifiers.new("Skin finish", "SUBSURF")
mod.levels = 0
mod.render_levels = 2
bpy.context.view_layer.update()
rig = RigService.generate_rigify_rig(meta, name="Marcus.RIG")
print("RIG", rig)
bpy.context.preferences.filepaths.save_version = 0
bpy.ops.wm.save_as_mainfile(filepath=str(out / "base.blend"))
