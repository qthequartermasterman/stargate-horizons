import unreal as u

u.log("HORIZONS API " + u.SystemLibrary.get_engine_version())
for name in (
    "PythonScriptLibrary",
    "LevelEditorSubsystem",
    "EditorActorSubsystem",
    "CineCameraActor",
    "MetaHumanCharacter",
    "AutomatedLevelSequenceCapture",
    "AutomationLibrary",
):
    u.log("HORIZONS " + name + " " + str(hasattr(u, name)))
