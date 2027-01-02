"""Offline edit and persistence check on a dedicated disposable character."""

import json
from pathlib import Path

import unreal as u

out = Path(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir()))
record = out / "face_test.json"
name = "AutomationSample"
path = "/Game/Trial/" + name
assets = u.EditorAssetLibrary
new = not assets.does_asset_exist(path)
if new:
    character = u.AssetToolsHelpers.get_asset_tools().create_asset(
        name,
        "/Game/Trial",
        u.MetaHumanCharacter,
        u.new_object(type=u.MetaHumanCharacterFactoryNew),
    )
else:
    character = assets.load_asset(path)
editor = u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
if not character or not editor.try_add_object_to_edit(character):
    raise RuntimeError("Cannot edit the sample")


def points():
    return [[v.x, v.y, v.z] for v in editor.get_face_landmarks(character)]


def difference(a, b):
    return max(
        abs(x - y) for p, q in zip(a, b, strict=True) for x, y in zip(p, q, strict=True)
    )


try:
    before = points()
    u.log(f"HORIZONS landmarks {len(before)}")
    if new:
        # Small, symmetric depth change. No identity scan or remote services.
        editor.translate_face_landmarks(
            character,
            list(range(len(before))),
            [u.Vector(0, p[1] * 0.015, 0) for p in before],
        )
        editor.commit_face_state(character)
        after = points()
        delta = difference(before, after)
        u.log(f"HORIZONS maximum edit {delta} cm")
        if delta < 0.0001:
            raise RuntimeError("Landmarks did not move")
    else:
        delta = difference(json.loads(record.read_text()), before)
        u.log(f"HORIZONS reload deviation {delta} cm")
        if delta > 0.005:
            raise RuntimeError("Unexpected landmark positions after reload")
finally:
    editor.remove_object_to_edit(character)
if new:
    if not assets.save_loaded_asset(character, False):
        raise RuntimeError(path)
    record.write_text(json.dumps(after))
u.log("HORIZONS CHARACTER " + ("SAVED" if new else "VERIFIED"))
