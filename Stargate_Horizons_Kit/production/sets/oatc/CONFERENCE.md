# Glass conference room • L approved layout

[Review the conference room](conference.html). This study starts from the I episode set and leaves the J walk rehearsal separate. It retains the 34 × 26 ft glass enclosure, the entrance and the existing conference shade control. The D furniture collection stays hidden. The ten-seat arrangement, seating positions and glass enclosure are approved.

## Staging

A 14 × 5 ft walnut table seats ten. Its center is three feet east of room center, leaving the west approach open from the sliding door. In the six-person test Whitaker and Barrett take the north and south ends. Marcus and Maya sit along the west side across from Elena and Owen. The four remaining chairs let guests join without displacing the team.

Start with 61 for Denver through the west glass. Use 55 to play the exchange across the table, 56 and 57 for the two leads and 60 when someone directs attention to the map. The freestanding display angles in from the northeast to leave a clear background immediately behind Whitaker. Compare 53 and 58 with shades raised and lowered before blocking a private exchange. These are visual privacy tests only.

## Build and controls

Build [I](BULLPEN.md) first. From this directory run

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/I/OATC-I.blend --python-exit-code 1 -P conference.py
```

Open `build/K/OATC-K.blend`. Append `-- 53 58` to the build command for just the interior and exterior privacy tests. The previews use 960 × 540 Cycles. All graphics and dressing are temporary. See [geographic credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).

- Enable **K • Six seats** for rendered stand-ins. The marks are independent of the chairs.
- Use **MOVE • Conference** controls for the individual chairs, plant, table and magnetic board. The cups and portfolios have separate **PROP** controls parented to the table.
- Use **MOVE • AV cabinet** for the display and **MOVE • Tripod** for the lamp. Swap the map on the **K • Briefing feed** material.
- Keyframe **Open** on **SLIDE • Conference door** from 0 to 1. Raise the conference shades before sliding the door. Keyframe the scene property **Blinds • Conference** from 0 for raised to 1 for lowered.

## L • Approved west lounge

[Compare the plan and matched views](conference.html). Use `build/L/OATC-L.blend` as the conference room baseline. Build L separately from I to keep K intact. The low two-cushion sofa sits beside the west glass. The coffee table leaves about 7 ft 3 in to the chair backs at their current marks.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/I/OATC-I.blend --python-exit-code 1 -P conference.py -- lounge
```

Open `build/L/OATC-L.blend`. Hide **L • Lounge** for a clear floor. The sofa, coffee table and plant have individual MOVE controls. Each coaster moves with the table and can be repositioned separately. Cameras 62 and 63 cover the sofa and entrance. Use 55, 59 and 61 for comparisons with K.
