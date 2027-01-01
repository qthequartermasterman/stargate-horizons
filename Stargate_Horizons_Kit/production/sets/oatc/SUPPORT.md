# S · Support rooms and whole-floor review

[Open the room index](support.html) · [Level 20](build/S/136_Level.png) · [Central core](build/S/137_Core.png)

The floor remains 210 × 160 ft. The room index uses a north-up render of S. Mint labels open the new frames. Dark labels open earlier studies, which retain their original staging. Use the S file for current geometry. The overhead clips everything above 6.42 ft, including the upper flights of the stairs.

## Layout and staging

| Cameras | Set | Staging |
| --- | --- | --- |
| 120–121 | Meeting 2 | Six seats, four scale marks, independent display material and whiteboard. The existing Blinds • Meetings control lowers the north shades. |
| 122–123 | Records and print | Keep the original file cabinets, sort on the center table and follow the west staff gallery to the copiers and mail slots. |
| 124–125 | Supply and utility | North supply holds boxed stock and a mobile cart. The south utility room holds three lockers, cleaning supplies and a sink. |
| 126–127 | IT and mechanical | Five rack fronts and two air handlers share a work aisle. Equipment and ducts are scenic proxies. |
| 128–129 | Shared restrooms | Both west entrances have an offset screen. Each room has four private cubicles and three sinks. |
| 130–131 | Stair A and Stair B | Two return stairs extend one floor up and down. The set assumes 13.8 ft between floors with 24 rises per storey. Adjacent levels end at landing stubs. |
| 132–133, 138 | Passenger elevators | N1–N3 and S1–S3 run west to east. N2 opens for the lobby and interior tests. All six have lined cars. |
| 134–135 | Freight elevator | The larger car faces a loading vestibule. Its separate door opens to the south staff gallery. |
| 136–137, 139 | Continuity | Whole floor, core and the west tracking line. Two plants moved closer to the core wall to keep the tracking line clear. |

Keyframe Open from 0 to 1 on OPEN • door roots and SLIDE • elevator controls. Each elevator control moves a pair of door panels. Cars stay at level 20. No vertical travel, neighboring offices or functional mechanical systems are included. Enable S • Stand-ins in viewport and render for the meeting marks. Replace the meeting screen with the S • Meeting feed material. The new collection names begin with S • except the existing shell, ceiling, gallery plants and passenger leaves, which retain their original collections.

## Rebuild and check

Start with [R](BRIEFING.md). Run from this directory in Blender 5.3.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/R/OATC-R.blend --python-exit-code 1 -P support.py
/Applications/Blender.app/Contents/MacOS/Blender -b build/S/OATC-S.blend --python-exit-code 1 -P check_support.py
```

Append `-- 130 131` to the first command to render just those cameras. The generator always saves the complete scene before rendering. By default it generates 20 local PNGs, including the 2880 × 1620 level view. The saved scene opens on Meeting 2 with all new doors closed.

The second command opens the new doors and the two staff gallery doors in memory. It tests 19 hinged leaves, seven paired sliders and 17 straight path segments against mesh bounds from 0.21 to 6 ft high, with 0.95 ft clearance each side of the line. It excludes the exterior city and terrain. This screens for staging obstructions along the sampled paths. Camera rigs, passing actors, door sweeps and individual shots still need rehearsal. The blockout is for television production and has no building or accessibility certification.

No new external assets. Retain the [city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).
