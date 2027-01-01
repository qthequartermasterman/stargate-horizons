# P · Device lab and evidence

[Review the camera tests](lab.html) · [North-up plan](build/P/100_Plan.png) · [Set continuity](SET.md)

## Approved blocking

Plan A’s north rooms keep their footprints and existing door openings. The shared staff gallery runs below them in the overhead. The lab is 39 × 30 ft, intake is 21 × 30 ft and storage is 24 × 30 ft.

- A field agent enters intake from the gallery and hands the case across the counter. The clerk can turn toward the north photography stand, then take the case west to examination or east to storage. This is the only route into storage. The separate lab door lets a principal arrive mid-examination.
- Three instrument bays and two prep stations leave the 11 × 4½ ft central island clear of fixed displays. Play the explanation on the north side of the island. Follow a glance down to the exhibit, then return to the other character’s reaction. The reverse looks back at the gallery entrance.
- The compact power module is an original, unbranded sample prop inspired by section 10 of the [world bible](../../../../project/world-bible-v4.txt). Its owner, manufacturer and connection to any case remain open. The display traces and wall cards are placeholders.
- Six storage units leave a cross aisle aligned with both internal doors. The cases at different stations demonstrate independent staging options. For an episode, hide unused copies and follow the chosen prop through the scene.

## Equipment direction

The producer wants the forensic lab in *Bones* and Rodney McKay’s lab in *Stargate Atlantis* as creative references. Bring the two influences together at the same bench. From *Bones*, take the care with which investigators handle, document and compare evidence. From McKay’s lab, take the sense that someone has adapted an extraordinary instrument to answer a question its designers never anticipated.

Age the technology of *Stargate SG-1* and *Atlantis* forward roughly fifteen years. This is the room where viewers should most strongly recognize that engineering tradition. Let a once-experimental instrument look like a mature commercial product, complete with ordinary service labels and a worn adapter for its predecessor.

This room gives the audience its clearest view of the uneven future of *Stargate Horizons*. Let a technician treat a remarkable capability as routine while struggling with a familiar practical nuisance. Keep the hardware human-built and the classified lineage invisible. A specialist can understand the instrument without knowing what made it possible.

One possible beat for detailing is a compact scanner mapping a sealed power module’s internal layers while Owen uses a hand-marked shim and a mismatched bench clamp to keep the exhibit steady. Give the actor a physical adjustment to make and the audience a legible result. The scanner is a design suggestion pending review. Preserve the island sightlines and the gallery entrance in the reverse.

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
