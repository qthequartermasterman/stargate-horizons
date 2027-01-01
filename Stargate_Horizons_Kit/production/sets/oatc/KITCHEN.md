# Q · Staff kitchen and break room

[Review eight frames](kitchen.html) · [North-up plan](build/Q/110_Plan.png)

## Approved layout and atmosphere

The producer approved Q at blockout and identified a WeWork kitchen as the reference for the room’s atmosphere. Carry the spruce cabinetry, natural wood, warm pendant lighting and cinnamon booth upholstery into detailing. Keep the island inviting for a quick conversation and the long table comfortable for a shared meal.

Keep Plan A’s 40 × 30 ft southeast corner, north staff entrance and west counter. Replace the three square tables with an eight-seat table for team meals, a four-seat table at the southeast windows, three island stools and a four-person booth. That gives 19 seats for staggered breaks. The booth is within earshot of the room.

Two refrigerators sit north of the eight-foot island. Roughly four feet separate the worktop and refrigerator fronts. The west counter holds two microwaves, two brewers, a sink and a landing area. The route to the windows runs east of the stools.

## Staging

- Cameras 104 and 105 cover the kitchen and a conversation across the island. A passing character can stop at the south end without going behind the counter.
- Cameras 106 and 107 put the lunch table and booth conversations at seated height. In the lunch frame, someone sitting in the booth is visible in the distance. The reverse relationship gives a reason for a glance or pan.
- Cameras 108 and 109 check the doorway in both directions. Camera 110 clips the ceiling for a plan. Camera 111 looks east across the window seating.

## Build

From this directory, start with the [P scene](LAB.md) in Blender 5.3.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/P/OATC-P.blend --python-exit-code 1 -P kitchen.py
```

The script saves build/Q/OATC-Q.blend with camera 104 active and generates half-resolution previews. Append `-- 106 107` to render selected frames. Enable Q • Stand-ins for viewport and render to see the six marks. Keyframe Open on OPEN • Break room from 0 to 1. The gallery entrance opens in 108–110.

MOVE • roots control loose furniture. PROP • roots control mugs, lunches and fruit separately. Reposition the dressing and pendants separately when moving tables. The booth is built in. Appliances, notices, outdoor detail and finishes are placeholders. Appliance doors remain fixed at this stage.

No new external assets. Retain the [city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).
