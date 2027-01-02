# Marcus Reed · two-view likeness test

[Open the local comparison](match.html). Switch between Reed03, Reed04 and Reed05, then fade the reference over each. Start with the three-quarter view for brow projection. Use the portrait for eye spacing and mouth height. The clay view isolates the Reed03 facial surface. It has no eyeballs, teeth, hair or rig.

Tested on an Apple M4 Max with Blender 5.3.1 and Unreal 5.9.0. Both add-ons ran in isolated Blender sessions. No permanent installation, cloud rig request or portrait upload was needed.

## 2 · MetaHumanMaker stopped during setup

Used [TREE-Ind's installation instructions](https://github.com/TREE-Ind/MetahumanMaker/blob/dfd4c40106af565da249275ff9425d5879c4e997/docs/installation.md) and the [0.347.0 release](https://github.com/TREE-Ind/MetahumanMaker/releases/download/v0.347.0/metahuman_maker-0.347.0.zip). The add-on registered both cm_settings and cm_features in factory Blender. With Python 3.12.15, running `python tools/setup_surface_solver.py` succeeded with Clarabel 0.11.1 and libigl 2.6.3.

`python tools/setup_models.py` downloaded gnm_head.npz and head_sparse_68.txt, then exited 1. A second GET confirmed HTTP 404 for the [identity decoder weights](https://raw.githubusercontent.com/google/GNM/main/gnm/shape/data/semantic_sampler/identity_decoder_model.h5). I stopped there and switched tools. The failure came from a missing download. Mac compatibility, MCP control and photo fitting remain unverified. Retry when upstream supplies a working model source and check the weights' commercial terms first. No part of this model was used in Reed04.

## 1 · Photo Match produced usable comparison cameras

[MetaHuman for Blender 1.2.0](https://github.com/Mesh-Wrights/MetaHumanForBlender/tree/3a704344a5245f3d344857255d213f7681bda6ea) passed all 38 bundled Photo Match checks with Epic's SKM_Face.dna. These tests cover synthetic examples. Marcus required a separate test.

I exported Reed03's preview Face mesh from Unreal. Blender imported 33,845 vertices. Material zero used exactly indices 0 through 24,048, which let the add-on address the LOD0 face. Recheck vertex order after engine or exporter changes. Count alone cannot establish landmark correspondence.

I marked 14 points per image by hand in [marks.json](marks.json). Each pair is in pixels from the upper left at the listed working width. The script scales both axes to native resolution. Photo Match solved each camera independently against unchanged Reed03 geometry and warned of a poor fit in all four solves.

| Reference | Free lens | Free error | Fixed 85 mm error | Largest fixed discrepancy |
|---|---:|---:|---:|---|
| Portrait, 1312 × 1199 | 118 mm | 13.4 px | 13.5 px | Chin, 26.9 px |
| Three-quarter, 836 × 941 | 1318 mm | 13.9 px | 14.7 px | Nose bridge, 32.7 px |

The very long second lens buys less than a pixel of improvement. I chose 85 mm on a 36 mm long sensor edge as a consistent assumption. The original lenses are unknown. Beard coverage, pose, expression and placement of the bridge point all affect the numbers. Mouth corners projected roughly 17–20 pixels low in both views, a more useful clue than a single large error.

## Reproduce locally

Complete the [Unreal desk and Reed03 setup](README.md) first. Use Git, ImageMagick 7 and the local Epic MetaHuman content. Run from this directory with the Unreal project closed.

```bash
bash fit_setup.sh
bash fit_export.sh
bash fit_match.sh
MATCH_REED=1 bash portrait.sh
MATCH_REED=1 STUDY_PRESET=Reed04 bash portrait.sh
MATCH_REED=1 STUDY_PRESET=Reed05 bash portrait.sh
open match.html
```

The setup script pins the upstream checkout and runs its tests. The export reads Reed03. The matching script crops the left panel of the Marcus head sheet and generates Saved/fitting/Reed03-photo-match.blend, results.json, match.log and two clay renders. The Unreal captures reuse the fixed cameras for all three studies. Generated assets, dependencies and screenshots stay local. A clean checkout needs the steps above to populate the viewer.

## Reed04 review

Photo Match supplied camera positions. I made the shape changes separately in [likeness.py](likeness.py) using Unreal's landmark controls on a duplicate of Reed03. Reed04 brings the brow forward, changes the eye corners, raises the mouth and tries Afro Fade. Existing studies reopen without accumulating edits. Use a new asset name for subsequent sculpt experiments.

The first capture with a preview hair length scale of 0.67 showed stretched strands across the background. After removing that adjustment and reopening Reed04, both angles rendered cleanly. The hair remains too tall and clips the portrait frame. The unchanged beard needs more density and definition. The neutral gaze and upper lids still differ from the reference. Use this for visual review only. No separate error score was measured for Reed04, and no animation or final rig was tested.

Keep Photo Match for repeatable comparisons. Next, test a shorter close-cropped groom and denser beard at the same cameras before making further anatomy changes.

## Reed05 review

Reed05 starts from a duplicate of Reed04. It lowers the inner brow and upper lids, raises the lower lids slightly and lifts the mouth corners and lower lip. The changes are baked into the neutral study. Check eyelid closure during rig testing. Both angles use the same cameras and lighting as Reed04.

The short curly beard gives the chin more coverage. It also extends farther below the jaw than in the reference. The short curly mustache still looks light at the corners. The dense eyebrows give the ridge a clearer outline. The Coil Buzz Cut exposed too much scalp, so I tried the short Coil groom with the same facial settings.

The Coil groom added too much height and partly clipped the frame. I kept 360 Waves for its even coverage and clear hairline in both views. It sits closer to the scalp than the approved curls. A custom short coil would better match the silhouette. The eyes still look more open than the reference, especially in three-quarter view. This is a visual comparison with a neutral gaze.
