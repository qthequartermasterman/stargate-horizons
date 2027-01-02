"""One actor-specific sculpt pass on a fresh local duplicate of Reed03."""

import unreal as u


def duplicate():
    library = u.EditorAssetLibrary
    path = "/Game/Trial/StudyReed04"
    if library.does_asset_exist(path):
        return library.load_asset(path)
    char = library.duplicate_asset("/Game/Trial/StudyReed03", path)
    wardrobe = char.internal_collection
    item = library.load_asset(
        "/MetaHumanCharacter/Optional/Grooms/Bindings/Hair/WI_Hair_S_AfroFade"
    )
    key = wardrobe.try_add_item_from_wardrobe_item("Hair", item)
    wardrobe.default_instance.set_single_slot_selection("Hair", key)
    return char


def sculpt(editor, char):
    pts = editor.get_face_landmarks(char)
    if len(pts) != 94 or abs(pts[62].z - 169.16) > 0.2:
        raise RuntimeError("Recheck indices against the working Reed03 character")
    deltas = [u.Vector() for p in pts]

    # Centimetres in character space. A positive lateral offset moves outwards.
    def move(indices, side=0, forward=0, up=0):
        for i in indices:
            deltas[i] = u.Vector(side if pts[i].x > 0 else -side, forward, up)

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
