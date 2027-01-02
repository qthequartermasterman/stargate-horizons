# OATC · Unreal feasibility study

[Compare the two cameras with the Blender frames](review.html) after the local build. This experiment uses an isolated Unreal 5.9 project. The source for the desk geometry remains [OATC-X](../sets/oatc/CLUSTER.md). The full-floor master and the permanent character files are untouched.

## Local build on macOS

Tested with Blender 5.3.1, Unreal 5.9.0, Xcode 27.3 and the Apple Metal toolchain. With the editor closed, use Epic Games Launcher → Develop → Tools → Unreal Engine 5.9.0 → … → Manage modules and plugins to install MetaHuman Creator core data. The project enables the MetaHuman Character plugin. Set BLENDER or UE_EDITOR to override the default executable paths. Run these from this directory with the project closed.

| Command | Purpose |
|---|---|
| `bash test.sh` | Check the editor scripting interfaces without graphics. See Saved/probe.log. |
| `bash export.sh` | Read ../sets/oatc/build/X/OATC-X.blend and write a local FBX and camera measurements to Saved. |
| `bash render.sh` | Import the model on first use, rebuild the staging lights and cameras, save /Game/Trial/WestBay and capture two 1280 × 720 frames. |
| `bash character.sh` | Exercise a disposable local MetaHuman character in two separate editor sessions. |

Keep Content and Saved together locally. Scripts replace test actors with the Test_ prefix in WestBay. The cached Desks mesh is reused between lighting tests. For a geometry revision use a fresh build directory with the same sibling set path, or move the generated Content/Trial and Saved folders together to a backup location before rebuilding. Save any creative changes outside Trial. No generated assets, engine binaries, caches or frames belong in Git.

## What the comparison tests

The exporter samples evaluated meshes by origin around the four desks. It flattens them into one static object, uses seven approximate surface colors, and transfers the horizontal film width, focal length, position and viewing direction of shots 147 and 149. These cameras have no roll. Blender metres become Unreal centimetres with a reflected Y axis. The importer checks each bound within 0.01 cm. The test uses an untextured stage, simplified lighting and editor captures. It omits Denver, the building, monitor content and paperwork textures. Selection by origin can include objects just beyond a desk and omit details elsewhere. A production transfer should separate movable props, preserve pivots and use real materials.

The character check uses a synthetic depth adjustment on a default face. It never loads cast references, requests a cloud rig or runs a performance. It saves landmark positions alongside the test character and checks them on reload within 0.005 cm. The sample is deliberately independent of Marcus.

## Marcus · casting review

[Compare the approved references, three Unreal views and the previous Blender study](casting.html). Run `bash portrait.sh` after the desk test to create or reopen `/Game/Trial/StudyReed03`. It uses the slate and graphite materials created alongside the desk model. The additional Blender comparison requires the [local MPFB build](../characters/marcus/README.md).

Epic's Omari preset is the base for a local editable MetaHuman Character. The script changes facial landmarks, skin and grooming on a duplicate. It keeps the standard outfit. Hair shading and the dark shirt are applied to the transient preview actor for photography. Opening the character alone can show different colors. A warm-up capture lets the groom bindings finish before the review frames. The source portrait and head sheet are used for visual comparison only. These are stills from the Unreal editor. There is no AI finishing, production wardrobe, cloud rig or verified dialogue animation.

For a fresh variation set STUDY_PRESET to a new name beginning with Reed, such as `STUDY_PRESET=Reed06 bash portrait.sh`. Keep the accepted study under its own name. The default script reuses an existing character without reapplying sculpt changes. Review links target Reed03.

Reed04 and Reed05 are reserved for the [two-view fitting experiment](FITTING.md). [Compare all three Unreal studies at matched angles](match.html) after generating the local images.
