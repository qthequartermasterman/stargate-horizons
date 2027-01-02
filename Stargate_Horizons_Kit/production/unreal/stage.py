"""Build isolated UE framing test. Only writes to the dedicated test project."""

import json
import time
from pathlib import Path

import unreal as u

out = Path(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()))
info = json.loads((out / "cluster.json").read_text())
assets = u.EditorAssetLibrary
tools = u.AssetToolsHelpers.get_asset_tools()
level = u.get_editor_subsystem(u.LevelEditorSubsystem)
actors = u.get_editor_subsystem(u.EditorActorSubsystem)
V = u.Vector
name = "/Game/Trial/WestBay"
if assets.does_asset_exist(name):
    if not level.load_level(name):
        raise RuntimeError(name)
else:
    if not level.new_level(name):
        raise RuntimeError(name)
if not assets.does_asset_exist("/Game/Trial/Desks"):
    options = u.FbxImportUI()
    options.set_editor_property("import_mesh", True)
    options.set_editor_property("import_as_skeletal", False)
    options.set_editor_property("import_materials", True)
    options.set_editor_property("import_textures", False)
    data = options.get_editor_property("static_mesh_import_data")
    data.set_editor_property("combine_meshes", True)
    data.set_editor_property("generate_lightmap_u_vs", False)
    data.set_editor_property("auto_generate_collision", False)
    task = u.AssetImportTask()
    task.filename = str(out / "Desks.fbx")
    task.destination_path = "/Game/Trial"
    task.automated = True
    task.save = True
    task.options = options
    tools.import_asset_tasks([task])
    u.log("HORIZONS paths " + str(task.imported_object_paths))
mesh = assets.load_asset("/Game/Trial/Desks")
assert mesh
bounds = mesh.get_bounding_box()
u.log("HORIZONS bounds " + str(bounds) + " " + str(bounds.min) + " " + str(bounds.max))
# Check both the centimetre conversion and the reflected Y axis.
lo, hi = info["bounds"]
for actual, expected in [
    (bounds.min, (lo[0], -hi[1], lo[2])),
    (bounds.max, (hi[0], -lo[1], hi[2])),
]:
    if (
        max(abs(x - 100 * y) for x, y in zip((actual.x, actual.y, actual.z), expected))
        > 0.01
    ):
        raise RuntimeError("Cluster scale or coordinate system mismatch")
for actor in actors.get_all_level_actors():
    if actor.get_actor_label().startswith("Test_"):
        actors.destroy_actor(actor)


def spawn(kind, label, pos, rotation=None):
    ob = actors.spawn_actor_from_class(kind, pos, rotation or u.Rotator())
    ob.set_actor_label("Test_" + label)
    return ob


def prop(asset, label, pos, scale):
    ob = spawn(u.StaticMeshActor, label, pos)
    ob.static_mesh_component.set_static_mesh(asset)
    ob.set_actor_scale3d(V(*scale))
    if label != "Desks":
        ob.static_mesh_component.set_material(0, assets.load_asset("/Game/Trial/Slate"))


prop(mesh, "Desks", V(), (1, 1, 1))
prop(assets.load_asset("/Engine/BasicShapes/Cube"), "Floor", V(0, 0, -5), (30, 30, 0.1))
prop(
    assets.load_asset("/Engine/BasicShapes/Cube"),
    "Back",
    V(-850, 0, 500),
    (0.1, 30, 11),
)
prop(
    assets.load_asset("/Engine/BasicShapes/Cube"), "Side", V(0, 850, 500), (30, 0.1, 11)
)
for label, pos, power, color in [
    ("Key", V(-390, -280, 340), 440000, (255, 230, 207)),
    ("Fill", V(280, 240, 350), 220000, (195, 218, 255)),
    ("Rim", V(0, -360, 240), 130000, (197, 218, 255)),
]:
    l = spawn(u.PointLight, label, pos).get_component_by_class(u.PointLightComponent)
    l.set_mobility(u.ComponentMobility.MOVABLE)
    l.set_intensity(power * 0.000081)
    l.set_attenuation_radius(1500)
    l.set_source_radius(0)
    if label != "Key":
        l.set_cast_shadows(False)
    l.set_light_color(u.LinearColor(*(i / 255 for i in color), 1))
for tag, yaw, pitch, strength in [
    ("West", 20, -48, 0.84),
    ("Bounce", 145, -24, 0.38),
    ("Ambient", -62, -38, 0.29),
]:
    lamp = spawn(
        u.DirectionalLight, tag, V(0, 0, 450), u.Rotator(pitch=pitch, yaw=yaw, roll=0)
    ).get_component_by_class(u.DirectionalLightComponent)
    lamp.set_mobility(u.ComponentMobility.MOVABLE)
    lamp.set_intensity(strength)
    lamp.set_cast_shadows(False)


def convert(p):
    return V(p[0] * 100, -p[1] * 100, p[2] * 100)


cameras = []
for label, cam in info["cameras"].items():
    a = spawn(
        u.CineCameraActor,
        label,
        convert(cam["position"]),
        u.MathLibrary.make_rot_from_x(convert(cam["forward"])),
    )
    c = a.get_cine_camera_component()
    film = c.filmback
    film.sensor_width = cam["width"]
    film.sensor_height = cam["width"] * 9 / 16
    c.filmback = film
    c.current_focal_length = cam["lens"]
    focus = c.focus_settings
    focus.focus_method = u.CameraFocusMethod.DISABLE
    c.focus_settings = focus
    cameras.append((a, label))
if not level.save_current_level():
    raise RuntimeError(name)
u.log("HORIZONS SAVED")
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
            actor, label = cameras.pop(0)
            u.log("HORIZONS capture " + label)
            task = u.AutomationLibrary.take_high_res_screenshot(
                1280, 720, str(out / (label + ".png")), actor, delay=1.5
            )
            start = time.monotonic()
            return
        u.log("HORIZONS FINISHED")
    except Exception as exc:  # noqa: BLE001 - release editor on any capture failure
        u.log_error(str(exc))
    u.unregister_slate_post_tick_callback(handle)
    u.EditorPythonScripting.set_keep_python_script_alive(False)


handle = u.register_slate_post_tick_callback(tick)
