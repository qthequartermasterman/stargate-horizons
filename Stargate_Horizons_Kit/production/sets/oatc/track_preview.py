"""Workbench motion proof or Cycles lighting checks from the baked T shot."""

import sys
from pathlib import Path

import bpy

s = bpy.context.scene
out = Path(__file__).resolve().parent / "build" / "T"
end = s.frame_end
options = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
cycles = "cycles" in options
s.render.use_persistent_data = True
s.render.resolution_x, s.render.resolution_y = 960, 540
if not cycles:
    s.render.engine = "BLENDER_WORKBENCH"
    sh = s.display.shading
    sh.light = "STUDIO"
    sh.color_type = "TEXTURE"
    sh.show_cavity = True
    sh.cavity_type = "BOTH"
    sh.curvature_ridge_factor = 1.4
    sh.curvature_valley_factor = 1.25
    s.display.render_aa = "5"
    s.view_settings.exposure += 0.65
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        bs = m.node_tree.nodes.get("Principled BSDF")
        if bs and not bs.inputs["Base Color"].is_linked:
            m.diffuse_color = bs.inputs["Base Color"].default_value
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE":
                m.node_tree.nodes.active = n
    for o in s.objects:
        if (
            o.type == "MESH"
            and o.active_material
            and o.active_material.name == "Clear proxy"
        ):
            o.hide_render = True
else:
    s.cycles.samples = 8
if "movie" in options:
    s.render.filepath = str(out / "frame_")
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.compression = 9
    bpy.ops.render.render(animation=True)
else:
    prefix = "light" if cycles else "test"
    frames = [int(a) for a in options if a.isdigit()] or [
        1,
        31,
        59,
        91,
        130,
        165,
        215,
        282,
        325,
        365,
        420,
        530,
        690,
        790,
        end - 337,
        end - 278,
        end - 200,
        end - 167,
        end - 145,
        end - 117,
        end - 96,
        end - 75,
        end - 52,
        end,
    ]
    for f in frames:
        s.frame_set(f)
        s.render.filepath = str(out / f"{prefix}_{f:04}.png")
        bpy.ops.render.render(write_still=True)
