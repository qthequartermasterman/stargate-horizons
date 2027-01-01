# R · Operations briefing

[Compare ten camera tests](briefing.html) · [North-up floor plan](build/R/118_Plan.png)

## Proposal for review

Retain the 24 × 30 ft room immediately west of Stair B. The north gallery door opens beside row B. Four rows of eight face west, with daylight from the south and a central aisle at least 3.7 ft wide between tabletops. The room seats a multi-team operation. An all-hands meeting for 75–100 staff needs another venue or a remote feed.

The low console, walnut fins and acoustic panels frame a roughly 12 ft wide display. The presenter can step away from the cart and into the aisle. The rear wall has two writing boards with removable sample cards. The seating banks stagger in opposite directions on alternate rows. Camera 116 tests the innermost seat of the south bank in row D. Heads still overlap part of the lower display. Place essential graphics high and use an insert for small text.

## Shooting

- 112 compares a full room and an empty room from the same position. 113 and 119 cover a speaker and front-row response.
- 114 looks back at the audience. 115 tests the same angle with and without daylight through the south shades. 116 substitutes the camera for audience mark 29.
- For a late arrival, follow the presenter's glance to 117. Give the arriving actor a beat in the doorway. Camera 118 shows the door swing and the route around the seating.

## Build and controls

From this directory, start with the [Q scene](KITCHEN.md) in Blender 5.3.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/Q/OATC-Q.blend --python-exit-code 1 -P briefing.py
```

The script saves build/R/OATC-R.blend on camera 112 and renders half-resolution previews locally. Append `-- 112 116` to regenerate selected views. The door starts closed and shades raised.

- Set Open on OPEN • Briefing from 0 to 1. Blinds • Operations briefing on the scene controls just these four shades. They provide visual cover only.
- Enable R • Stand-ins for viewport and render to stage the audience, presenter and late arrival. Remove the arrival mark for a closed-door scene. Figures are scale proxies.
- MOVE • Briefing table roots carry notes and cups. Chairs, presenter cart and figures move separately. Rows A–D run front to back. Tables 1–4 run north to south.
- Replace the placeholder map on R • Operations feed independently of the glass conference room. Final equipment, graphics, lighting and finishes remain open.

No external assets added. Retain the [city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).
