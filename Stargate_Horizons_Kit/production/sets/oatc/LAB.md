# P · Device lab and evidence

[Review the camera tests](lab.html) · [North-up plan](build/P/100_Plan.png) · [Set continuity](SET.md)

## Proposed blocking

Plan A’s north rooms keep their footprints and existing door openings. The shared staff gallery runs below them in the overhead. The lab is 39 × 30 ft, intake is 21 × 30 ft and storage is 24 × 30 ft.

- A field agent enters intake from the gallery and hands the case across the counter. The clerk can turn toward the north photography stand, then take the case west to examination or east to storage. This is the only route into storage. The separate lab door lets a principal arrive mid-examination.
- Three instrument bays and two prep stations leave the 11 × 4½ ft central island clear of fixed displays. Play the explanation on the north side of the island. Follow a glance down to the exhibit, then return to the other character’s reaction. The reverse looks back at the gallery entrance.
- The compact power module is an original, unbranded sample prop inspired by section 10 of the [world bible](../../../../project/world-bible-v4.txt). Its owner, manufacturer and connection to any case remain open. The display traces and wall cards are placeholders.
- Six storage units leave a cross aisle aligned with both internal doors. The cases at different stations demonstrate independent staging options. For an episode, hide unused copies and follow the chosen prop through the scene.

## Rebuild and controls

Start with the [O scene](ARRIVALS.md) and run in this directory with Blender 5.3.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/O/OATC-O.blend --python-exit-code 1 -P lab.py
```

The script saves build/P/OATC-P.blend locally and generates ten half-resolution tests. Append `-- 94 95` to render a subset. The saved scene opens on camera 94 with the doors closed, shades open and P • Stand-ins hidden. Enable the collection in viewport and render for the four scale figures.

- Use Open from 0 to 1 on OPEN • Device lab, OPEN • Intake, OPEN • Lab to intake and OPEN • Evidence. Camera 98 tests the long sightline with both internal doors open. Camera 100 shows all four open.
- Blinds • Evidence on the scene controls the corner shades separately. Cameras 99 and 103 show them lowered. The lab retains the North control.
- MOVE • roots position individual fixtures. Dressing is independent of benches. Select PROP • Power module for the complete pack. Adjust overhead task lights separately if repositioning an island.

This is a staging study. Final equipment, labels, light levels, exterior detail and access hardware remain open. Retain the [city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work). No new external assets.
