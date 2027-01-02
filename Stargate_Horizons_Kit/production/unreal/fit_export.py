"""Read the local study preview without requesting a cloud rig or saving edits."""

import json
from pathlib import Path

import unreal as u

out = (
    Path(u.Paths.convert_relative_path_to_full(u.Paths.project_saved_dir())) / "fitting"
)
out.mkdir(exist_ok=True)
character = u.load_asset("/Game/Trial/StudyReed03")
editor = u.get_editor_subsystem(u.MetaHumanCharacterEditorSubsystem)
if not editor.try_add_object_to_edit(character):
    raise RuntimeError("Cannot open Reed03")
try:
    pts = editor.get_face_landmarks(character)
    (out / "sculpt.json").write_text(json.dumps([[p.x, p.y, p.z] for p in pts]))
    editor.assemble_for_preview(character)
    actor = editor.spawn_meta_human_actor(character, True)
    face = next(
        c
        for c in actor.get_components_by_class(u.SkeletalMeshComponent)
        if c.get_name() == "Face"
    )
    task = u.AssetExportTask()
    task.object = face.get_skeletal_mesh_asset()
    task.filename = str(out / "reed.fbx")
    task.automated = True
    task.prompt = False
    task.replace_identical = True
    task.options = u.FbxExportOption()
    task.options.level_of_detail = False
    task.options.export_morph_targets = False
    task.exporter = u.SkeletalMeshExporterFBX()
    if not u.Exporter.run_asset_export_task(task):
        raise RuntimeError(str(task.errors))
    u.log("HORIZONS EXPORTED")
finally:
    editor.remove_object_to_edit(character)
