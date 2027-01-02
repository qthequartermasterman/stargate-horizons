"""Portrait camera test on a local copy of an Epic preset. No cloud assembly."""

import json
import os
import sys
import time
from pathlib import Path

import unreal as u

out = Path(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()))
assets = u.EditorAssetLibrary
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
editor = u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
V = u.Vector


def spawn(kind, pos, rot=None):
    return actors.spawn_actor_from_class(kind, pos, rot or u.Rotator(), transient=True)


preset = os.environ.get("STUDY_PRESET", "Reed03")
fit = preset.startswith("Reed")
source = "Omari" if fit else preset

dest = "/Game/Trial/Study" + preset
adjusted = preset in ("Reed04", "Reed05")
fresh = not assets.does_asset_exist(dest)
if not all(assets.does_asset_exist("/Game/Trial/" + m) for m in ("Graphite", "Slate")):
    raise RuntimeError("Run export.sh and render.sh before the portrait study")
if adjusted:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import likeness

    char = likeness.duplicate(preset)
    fit = False
elif not fresh:
    char = assets.load_asset(dest)
else:
    char = assets.duplicate_asset(
        "/MetaHumanCharacter/Optional/Presets/" + source, dest
    )
# The preset copy is expendable. Fit once and keep the original wardrobe.
if fit and fresh:
    wardrobe = char.internal_collection
    for slot, part in [
        ("Hair", "Hair/WI_Hair_S_CurlyFade"),
        ("Beard", "Beards/WI_Beard_S_Full"),
        ("Mustache", "Mustaches/WI_Mustache_S_Full"),
        ("Eyebrows", "Eyebrows/WI_Eyebrows_M_FlatThick"),
    ]:
        item = assets.load_asset("/MetaHumanCharacter/Optional/Grooms/Bindings/" + part)
        key = wardrobe.try_add_item_from_wardrobe_item(slot, item)
        u.log("HORIZONS groom " + str(key))
        wardrobe.default_instance.set_single_slot_selection(slot, key)

if not char or not editor.try_add_object_to_edit(char):
    raise RuntimeError("Could not edit " + dest)
if fit and fresh:
    # Offset in centimetres from the nose tip, local X lateral, Y forward.
    pts = editor.get_face_landmarks(char)
    u.log(f"HORIZONS landmarks {len(pts)}")
    center = max(pts, key=lambda p: p.y).z
    shifts = []
    for v in pts:
        x, y, z = v.x, v.y, v.z - center
        side = 1 if x > 0 else -1
        dx = dy = dz = 0
        if -8.6 < z < -4.0 and abs(x) > 3.6 and y > 2:
            dx = side * 0.40
        if -6 < z < -2 and abs(x) < 3 and y > 10:
            dy = -0.38
            dz = 0.20 if z < -4.3 else -0.16
        if -8.9 < z < -6.5 and y > 8:
            dy = 0.14
            dz = 0.04
        if -0.6 < z < 1.9 and abs(x) < 1.2 and y > 10:
            dy = 0.27
        if 2.1 < z < 4.3 and abs(x) > 5 and y > 6:
            dx = -side * 0.24
        if 4.7 < z < 6.5 and abs(x) < 5 and y > 8:
            dy = 0.1
            dz = -0.12 if abs(x) < 2.1 else 0.08
        shifts.append(V(dx, dy, dz))
    editor.translate_face_landmarks(char, list(range(len(pts))), shifts)
    editor.commit_face_state(char)
    settings = char.skin_settings
    skin = settings.skin
    skin.u = 0.71
    skin.v = 0.80
    skin.roughness = 1.14
    settings.skin = skin
    editor.commit_skin_settings(char, settings)
if adjusted and fresh:
    likeness.sculpt(editor, char, preset)
editor.assemble_for_preview(char)
if ((adjusted and fresh) or (fit and fresh)) and not assets.save_loaded_asset(
    char, False
):
    raise RuntimeError(dest)
model = editor.spawn_meta_human_actor(char, True)
u.log("HORIZONS preview " + str(model))
for groom in model.get_components_by_class(u.GroomComponent):
    for j in range(groom.get_num_materials()):
        material = groom.get_material(j)
        if not material:
            continue
        scalar = u.MaterialEditingLibrary.get_scalar_parameter_names(material)

        dynamic = groom.create_dynamic_material_instance(j, material)
        for n in scalar:
            val = {
                "hairmelanin": 0.97,
                "hairredness": 0.08,
                "whiteamount": 0.01,
                "lightamount": 0.0,
                "highlights": 0.0,
                "region": 0.0,
                "ombre": 0.0,
                "hairroughness": 0.64,
            }.get(str(n).lower())
            if val is not None:
                dynamic.set_scalar_parameter_value(n, val)
            if "roughness" == str(n).lower():
                dynamic.set_scalar_parameter_value(n, 0.58)
        dynamic.set_vector_parameter_value(
            "hairDye", u.LinearColor(0.006, 0.004, 0.003, 1)
        )
for part in model.get_components_by_class(u.MeshComponent):
    for n in range(part.get_num_materials()):
        material = part.get_material(n)
        if material and any(
            k in material.get_path_name().lower()
            for k in ("shirt", "garment", "outfit")
        ):
            u.log("HORIZONS clothing " + str(material))
            part.set_material(n, assets.load_asset("/Game/Trial/Graphite"))
meshes = model.get_components_by_class(u.SkeletalMeshComponent)
for part in meshes:
    u.log(
        "HORIZONS part "
        + part.get_name()
        + " "
        + str(part.get_socket_location("head"))
        + " "
        + str(part.get_socket_location("FACIAL_L_Eye"))
    )
face = next(part for part in meshes if part.does_socket_exist("FACIAL_L_Eye"))
left = face.get_socket_location("FACIAL_L_Eye")
right = face.get_socket_location("FACIAL_R_Eye")
eye = (left + right) * 0.5
axis = left - right
axis = axis * (1.0 / (axis.x**2 + axis.y**2 + axis.z**2) ** 0.5)
front = V(axis.y, -axis.x, 0)
offset = eye - face.get_socket_location("head")
if front.x * offset.x + front.y * offset.y < 0:
    front = front * (-1)
u.log("HORIZONS eye " + str(eye) + " front " + str(front))
if not 130 < eye.z < 220:
    raise RuntimeError("Check head position")


def rel(forward, side, up):
    return eye + front * forward + axis * side + V(0, 0, up)


for f, s, z, intensity, color in [
    (88, -80, 55, 3.05, (1, 0.84, 0.69)),
    (68, 87, 13, 1.25, (0.68, 0.8, 1)),
    (-55, 60, 60, 1.6, (1, 0.9, 0.79)),
    (95, 0, 8, 0.3, (1, 0.96, 0.92)),
]:
    light = spawn(u.PointLight, rel(f, s, z)).get_component_by_class(
        u.PointLightComponent
    )
    light.set_mobility(u.ComponentMobility.MOVABLE)
    light.set_intensity(intensity)
    light.set_source_radius(7)
    light.set_light_color(u.LinearColor(*color, 1))
    light.set_cast_shadows(s == -80)
back = spawn(u.StaticMeshActor, rel(-145, 0, 0), u.MathLibrary.make_rot_from_x(front))
back.static_mesh_component.set_static_mesh(
    assets.load_asset("/Engine/BasicShapes/Cube")
)
back.static_mesh_component.set_material(0, assets.load_asset("/Game/Trial/Slate"))
u.SystemLibrary.execute_console_command(
    model, "r.HairStrands.Visibility.MSAA.SamplePerPixel 8"
)
u.SystemLibrary.execute_console_command(model, "r.Tonemapper.GrainQuantization 0")
back.set_actor_scale3d(V(0.02, 4, 4))
cameras = []
matched = os.environ.get("MATCH_REED") == "1"
if matched:
    solves = json.loads((out / "fitting/results.json").read_text())
    views = [(0, "Warm"), (0, "portrait"), (0, "three_quarter")]
else:
    views = [(0, "Warm"), (0, "Front"), (-0.31, "Angle"), (-0.17, "Portrait")]
for angle, label in views:
    if matched:
        key = "portrait" if label == "Warm" else label
        data = solves[key + "KEEP"]
        m = data["matrix"]

        # Blender looks down local -Z, with Y up. UE looks along X with Z up.
        def column(j, m=m):
            return V(m[0][j], -m[1][j], m[2][j])

        here = column(3) * 100
        rotation = u.MathLibrary.make_rot_from_xz(column(2) * -1, column(1))
        width, height = data["width"], data["height"]
        lens = data["lens"]
        filename = "fitting/" + preset + "-" + label
    else:
        here = rel(120, angle * 120, -6)
        rotation = u.MathLibrary.make_rot_from_x(rel(0, 0, -5) - here)
        width = height = 1152
        lens = 96
        filename = preset + label
    cam = spawn(u.CineCameraActor, here, rotation)
    c = cam.get_cine_camera_component()
    film = c.filmback
    film.sensor_width = 36 * width / max(width, height)
    film.sensor_height = 36 * height / max(width, height)
    c.filmback = film
    c.current_focal_length = lens
    focus = c.focus_settings
    focus.focus_method = u.CameraFocusMethod.DISABLE
    c.focus_settings = focus
    cameras.append((cam, filename, width, height))
u.EditorPythonScripting.set_keep_python_script_alive(True)
start = time.monotonic()
task = None


def tick(delta):
    global task, start
    try:
        if time.monotonic() - start > 180:
            raise TimeoutError("Camera capture timeout")
        if time.monotonic() - start < 4 or (task and not task.is_task_done()):
            return
        if cameras:
            actor, label, w, h = cameras.pop(0)
            u.log("HORIZONS capture " + label)
            task = u.AutomationLibrary.take_high_res_screenshot(
                w, h, str(out / (label + ".png")), actor, delay=1.5
            )
            start = time.monotonic()
            return
        u.log("HORIZONS FINISHED")
    except Exception as exc:  # noqa: BLE001 - release editor on any capture failure
        u.log_error(str(exc))
    u.unregister_slate_post_tick_callback(handle)
    editor.remove_object_to_edit(char)
    u.EditorPythonScripting.set_keep_python_script_alive(False)


handle = u.register_slate_post_tick_callback(tick)
