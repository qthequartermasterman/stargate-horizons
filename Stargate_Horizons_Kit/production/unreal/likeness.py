"""Apply each likeness pass once on a local duplicate of the previous study."""

import unreal as u


def duplicate(preset):
    library = u.EditorAssetLibrary
    path = "/Game/Trial/Study" + preset
    if library.does_asset_exist(path):
        return library.load_asset(path)
    if preset == "Reed05":
        base = "Reed04"
        parts = {
            "Hair": "Hair/WI_Hair_S_360Waves",
            "Beard": "Beards/WI_Beard_S_Curly",
            "Mustache": "Mustaches/WI_Mustache_S_Curly",
            "Eyebrows": "Eyebrows/WI_Eyebrows_M_Dense",
        }
    else:
        base = "Reed03"
        parts = {"Hair": "Hair/WI_Hair_S_AfroFade"}
    if not library.does_asset_exist("/Game/Trial/Study" + base):
        raise RuntimeError("Generate " + base + " before " + preset)
    char = library.duplicate_asset("/Game/Trial/Study" + base, path)
    wardrobe = char.internal_collection
    for slot, part in parts.items():
        item = library.load_asset(
            "/MetaHumanCharacter/Optional/Grooms/Bindings/" + part
        )
        if not item:
            raise RuntimeError(part)
        key = wardrobe.try_add_item_from_wardrobe_item(slot, item)
        wardrobe.default_instance.set_single_slot_selection(slot, key)
    return char


def sculpt(editor, char, preset):
    pts = editor.get_face_landmarks(char)
    if len(pts) != 94 or abs(pts[62].z - 169.16) > 0.2:
        raise RuntimeError("Recheck indices against the working Reed03 character")
    deltas = [u.Vector() for p in pts]

    # Centimetres in character space. A positive lateral offset moves outwards.
    def move(indices, side=0, forward=0, up=0):
        for i in indices:
            deltas[i] = u.Vector(side if pts[i].x > 0 else -side, forward, up)

    if preset == "Reed05":
        # Set the inner brow lower, with a flatter, heavier upper lid.
        move([75, 23], -0.06, 0.14, -0.16)
        move([9, 25], 0.07, 0.10, -0.04)
        move([57], 0, 0.09, -0.10)
        move([42, 19], 0, 0, -0.09)
        move([49, 33, 50, 34], 0, 0, -0.13)
        move([51, 35], 0, 0.04, 0.05)
        move([21, 17], 0.09, 0, 0.03)
        move([46, 30], 0.08, 0, 0.14)
        move([3, 8, 15], 0, -0.10, 0.16)
        move([48, 47, 32], 0, -0.03, 0.10)
    else:
        # Separate the brow shelf from the lid. Preserve the neutral expression.
        move([75, 23], -0.07, 0.29, -0.14)
        move([9, 25], 0.04, 0.22, 0.03)
        move([57], 0, 0.17, -0.07)
        move([31, 18], -0.14, 0, 0.02)
        move([21, 17], 0.15, 0, 0.12)
        move([42, 19, 49, 33, 50, 34], 0, 0, -0.055)
        move([51, 35], 0, 0, 0.05)
        # Move the mouth corners up modestly. Do not fit the beard as chin anatomy.
        move([46, 30], -0.03, -0.05, 0.33)
        move([4, 45, 29], 0, -0.08, 0.21)
        move([3, 8, 15], 0, -0.04, 0.27)
        move([48, 47, 32], 0, -0.04, 0.26)
        move([60], 0, 0.03, -0.18)
        move([2, 28], 0.10, 0.03, -0.14)
        move([61, 41], 0.20, 0, -0.06)
        move([0, 26], -0.10, 0, -0.02)
        move([52, 36, 54, 37], -0.29)
        move([58], 0, 0, -0.32)
    editor.translate_face_landmarks(char, list(range(len(pts))), deltas)
    editor.commit_face_state(char)
