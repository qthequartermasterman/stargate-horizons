# X | Four-desk daylight review

[Open all ten frames](cluster.html) · [Approved cluster and seated views](field.html#arms) · [Floor context](plan-A.svg)

W was approved as the reference for foreground finishes. X carries the finish across the team cluster. It is a separate full-floor candidate built from W, with S still the blockout master. The four personalities are approved. The photographic finish is provisional. The older plan predates the facing desk arrangement.

## Coverage

147 looks west to downtown. 148 looks back from the windows toward the case boards. Each station has a medium view and an insert under the same lighting. The numbered DNV 041 paperwork is fictional, replaceable episode dressing. No classified program identifiers appear in it.

| Desk | Frames | Continuity |
|---|---|---|
| Marcus | 149, 153 | A short approval queue, coffee, mountain print, challenge coins and a well-used stapler. Space for the next signature. |
| Maya | 150, 154 | Indexed records, highlighted transfers and an offset map display. Keep the calculator close to her left hand. |
| Elena | 151, 155 | Inspection sheet clipped to the board, optical stand, calipers and five numbered samples. |
| Owen | 152, 156 | Keep the field log, two laptops, mismatched screens, tower and semi-permanent repair bench. |

All views are static 16:9 Cycles renders. The materials and equipment share W geometry and textures where appropriate. The practical fixtures and reflected daylight were balanced across both rows. These are daylight studies, with no video enhancement. The surrounding offices retain earlier detail levels.

## Staging

Use the MOVE roots for props, keyboards and chairs and the existing TURN, SWING and ELBOW monitor controls. The vial roots move separately and travel with the rack. The office scene contains fixed cable curves. Check rerouting when moving gear. Pens and some small dressing travel with their parent props. Reparent for actor pickups.

The centre line from Marcus to Elena is clear at 4.27 ft eye height. At the equivalent mark between Maya and Owen, Owen’s older display masks the line. Raising his eyes to 4.40 ft, about 1.6 inches, clears it with Maya still at 4.27 ft. Preserve his partial concealment. These are point checks at the original seated marks, not blocking tests with faces or a complete movement rehearsal.

## Rebuild locally

Start with the packed [W study](WORKTOP.md) and run from this folder. Use Blender 5.3, Python 3.10+, curl and Pillow. The first asset download requires internet access.

```sh
python3 bench_assets.py cluster
uv run --with pillow python cluster_prints.py
blender -b build/W/OATC-W.blend --python-exit-code 1 -P cluster.py
blender -b build/X/OATC-X.blend --python-exit-code 1 -P cluster_library.py
blender -b build/X/OATC-X.blend --python-exit-code 1 -P cluster_check.py
```

Append `-- metal` to the cluster.py command on an Apple GPU. Use `-- preview metal` for reduced 5-sample tests without saving. The full build produces ten 1920 × 1080 coverage frames and one tool close-up at a 36-sample limit and saves OATC-X.blend with 147 active. Generated files stay under ignored build/X.

## Reuse

In a shot file use File → Append, open build/X/OATC-Props.blend and choose Collection or Material. The 19 grouped props and 10 finishes are marked as assets tagged OATC. The library is intended for append or link, with one prop control per collection at or near support height. Place at the receiving surface, then rotate for the shot. Some attached leads extend below the top. Recheck placement against other dressing. Rebuild the library after approving edits to X.

The check opens X, tests twenty moving assemblies, confirms the two seated sightlines and loads the library into an empty scene. It checks the asset counts, packed images, hierarchy and mesh placement. The soldering station rests on feet made from curves.

## Sources

Retain [W’s credits](WORKTOP.md#sources) and the underlying [geographic credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work). The additional assets are [CC0 from Poly Haven](https://polyhaven.com/license). Used the 2K Blender versions, grouped and positioned locally.

- [Vintage Stapler](https://polyhaven.com/a/vintage_stapler) by Mateusz Sadek. Used the assembled top and base.
- [Potted Plant 04](https://polyhaven.com/a/potted_plant_04) by James Ray Cock.
- [Clipboard](https://polyhaven.com/a/clipboard) by ProgrammerOnCoffee. Added an original inspection sheet and an inherited pen.

Other new parts, mountain artwork and episode print inserts are original. Preserve attribution when reusing the full set.

## Elena’s digital calipers

The desk personalities are approved. The overall photographic finish remains under review. [Frame 157](build/X/157_Calipers.png) is an additional tool inspection from above. Frame 155 retains its original camera. The revised tool sits about four inches from its earlier mark, rotated on the desktop.

Select **MOVE • Elena • calipers** and keyframe **opening_mm** in Object Properties → Custom Properties. This single control moves the slider and depth blade together and drives the segmented LCD. The default gap is 30.18 mm. Use the 0–150 mm travel for animation. The thumbwheel and buttons are decorative. Check hand and instrument clearance before staging a pickup. The tool is a scenic model.

The original unbranded geometry in calipers.py uses the 150 mm envelope and jaw proportions from the [Mitutoyo dimensional drawing, page 6](https://www.itm.com/pdfs/cache/www.itm.com/500-196-30/datasheet/500-196-30-datasheet.pdf#page=6). No third-party CAD or artwork was imported. The normal build includes 157. Add `tool` after the Blender argument separator to render only the tool and surrounding angles. Republish the library and run the check to exercise the opening and readout in both files.
