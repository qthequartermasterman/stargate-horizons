# OATC • West bullpen

[Review 17 frames](bullpen.html) locally after building. [Full floor D](review.html) remains the architectural baseline. The executive suite is unchanged. The character props and day lighting are proposed for producer review.

## Approved team cluster

G is the desk baseline. Use the I scene below for episode dressing. It includes the approved desk cluster, field station and monitor layout. Keep the four close enough for a seated exchange. The outer aisles carry foot traffic. See the build sequence below.

## Original E blocking

The two parallel pairs follow Plan A. Each pair faces north. In D and E the centers are 9 ft apart across each row and 12 ft between rows. The gap from worktop to worktop is 9 ft before chairs. The clear aisle leads the eye west from the evidence table. Dialogue across rows requires turning or standing. The table gives the four a place to gather when the investigation shifts from individual work to a shared problem.

Shots 01 and 02 have matching versions 32 and 33 with scale figures. Shots 15 and 20 test the two leadership sightlines. The amber and teal figures are proportion guides. Show the 15 • Scale figures collection in the viewport and render to use them in other shots. The saved scene opens without them.

## Set dressing and continuity

- Marcus has an interview report open, a modest pile awaiting signatures, a coffee mug, a framed landscape and three coins. The keepsakes imply no specific biography.
- Maya keeps the ledger and a location study side by side, with indexed binders, a calculator and paired reports.
- Elena has an inspection scope, sample rack, reference journals and spectral comparison screen.
- Owen uses a portrait session log, an event graph on the standard arm-mounted display and a thicker silver 4:3 signal screen. The left laptop is active. A closed spare sits on the right and the tower is below it. Shot 34 rolls the chair aside for a hardware insert. The return is a permanent electronics bench.
- The rolling table has a clear center for episode dressing. The cases, folders, sample bins and mobile boards are staging props. Screen graphics and paperwork are fictional placeholders. No episode evidence, actual personal data or classified imagery is included.

Select the seven empties named **MOVE •** to position each chair, case board or the table with its contents. New collections begin with E. For camera tests the new screens use packed images, some shared. Duplicate a material and its image for a unique insert. The office uses an afternoon light pass. The tower facades are procedural stand-ins on the existing geographic geometry. Streets, low-rise buildings, secondary desks and surrounding rooms need further detailing. This pass is for composition and continuity, not final photography.

## Build

Generate D with [the floor instructions](BLOCKOUT.md) first. From this directory run the following with Blender 5.3 and Pillow 10.1 or later.

```sh
uv run --with 'pillow>=10.1' python bullpen_graphics.py
/Applications/Blender.app/Contents/MacOS/Blender -b build/D/OATC-D.blend --python-exit-code 1 -P bullpen.py
```

This writes build/E/OATC-E.blend and 960 × 540 Cycles previews. Append `-- 27 28 34` to render just Owen’s cameras. Always start from D. Save hand edits separately. The generated directory stays local. No additional downloaded assets are used. Retain [the underlying geographic credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).

## Opposing desk study

[Compare the desk orientations](facing.html) with the overhead angle, four seated stand-ins or the original team camera. The amber stand-ins are interchangeable scale references. Marcus faces Elena and Maya faces Owen. Facing keeps the 9 ft gap between the tops. Cluster brings the two rows in 4 ft 3 in each, leaving a 6 in gap. Furniture and dressing move together. The west aisle is lost in the cluster.

Build E first. Run the following from this directory to generate two separate scenes and the comparison frames in build/facing. The original parallel shot 23 comes from E.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/E/OATC-E.blend --python-exit-code 1 -P facing.py
```

## F • Approved field station

[Compare the open and furnished bay](field.html#field). Behind Elena and Owen the chairs are roughly 19 ft from the lounge along the window side. Owen’s return takes some of that depth. The cart leaves about 9 ft from the chair backs to its nearest edge. Keep the roughly 8 ft behind Marcus and Maya clear for actors and camera moves.

The 8 ft worktop gives the team somewhere to pack gear while discussing a lead. The route board reuses the existing map as a placeholder. Move each assembly with `MOVE • Field cart` or `MOVE • Route board`. Hide their F collections independently for coverage.

After the desk comparison, generate the approved layout in `build/F/OATC-F.blend` and six review frames with

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/facing/OATC-Cluster.blend --python-exit-code 1 -P field.py
```

## Seated sightlines

Run the following after F for the team and leadership views in [the review](field.html#field). The two temporary 40 mm cameras sit just forward of the seated marks at the same 4.27 ft eye height as the leadership cameras. Stand-ins are approximate. Check again with the cast rigs before locking monitor heights.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/F/OATC-F.blend --python-exit-code 1 -P sightlines.py
```

## G • Approved corner monitor arms

[Review the displays](field.html#arms). The four primaries share a panel design. Each mount has three nested controls in G • Displays. Rotate SWING, ELBOW and TURN about Z to block a shot. Check clearance by eye when posing. These are manual pivots without collision limits or animated wiring.

Maya’s requested map display sits on its own stand beside her ledger. Use MOVE • Maya map to reposition it. Owen’s standard screen takes the event graph from the E ultrawide. His portrait log and silver 4:3 screen remain on their original mounts. The silver screen partly obscures Owen from Maya’s seat. Preserve this partial view and the clear seated sightline between Marcus and Elena in the default setup.

Generate G from F to write build/G/OATC-G.blend and eight frames. The F scene stays unchanged.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/F/OATC-F.blend --python-exit-code 1 -P arms.py
```

## H • Approved evidence table layout

[Compare the board positions](case.html). Keep the G table at 13 × 5 ft with its center clear. Marcus and Maya stand along the north edge, Elena and Owen along the south. These are sample marks. Both short ends remain open for an arrival or a move to the boards.

The approved boards sit 7.5 ft east of the table end at their centers, turned inward 18° each. Camera 44 looks through the opening toward the skyline. In the original positions, the back of a board blocks this particular angle. Camera 45 looks east from above the table. The three matched comparisons share lenses, marks and fictional paper inserts. The timeline and inventory are temporary graphics with no story continuity attached.

Build after G from this directory.

```sh
uv run --with 'pillow>=10.1' python case_prints.py
/Applications/Blender.app/Contents/MacOS/Blender -b build/G/OATC-G.blend --python-exit-code 1 -P case_review.py
```

Open build/H/OATC-H.blend. Use MOVE • Review table, MOVE • Board 78 and MOVE • Board 89 for independent placement. Board numbers refer to their original positions. Enable H • Marks for renders to show the four stand-ins and move each with its MARK control. Keep the original scale collection hidden to avoid duplicate people. H • Coverage contains the five cameras. The generated scene and nine stills stay local.

## I • Mobile boards and tabletop controls

Build H first. The first pass photographs four props from the set. The second packs those pictures into build/I/OATC-I.blend and generates six [review frames](case.html). The imagery, handwriting and smart board pages are fictional placeholders.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/H/OATC-H.blend --python-exit-code 1 -P board_photos.py
/Applications/Blender.app/Contents/MacOS/Blender -b build/H/OATC-H.blend --python-exit-code 1 -P boards.py
```

- Move the entire arrangement with MOVE • Review table. Its nine top-level PROP controls move four folders, two bins and three markers. Nested Report and Lid controls separate the reports and lids. Lift a prop before moving it across another one. For a handoff, preserve its world transform when changing parents.
- MOVE • Board 78 and MOVE • Board 89 carry their dressing. Each PROP • Board card carries its own magnet. Move the yellow notes individually. MOVE • Writing controls the editable curves on each board.
- MOVE • Smart board parks south of the physical pair. Keyframe its Signal view custom property from 0 (map) to 1 (plot). Use constant interpolation for a cut or linear for a dissolve. Time the change to the actor’s touch. There is no automatic touch detection. Replace the image textures in I • Map and signal for an episode.

## Walk-and-talk proposals

[Play or scrub five walks](routes.html) over the I floor. Start with the executive reception walk. Rehearse the plant beside the conference glass in single file and test a two-shot after the column. For the longer arrival, consider a cut in the north gallery. The map assumes 3.5 ft/s and omits pauses, door movement and acceleration. The lines are proposed paths for one person. Test the second actor and camera separately before locking a shot.

Regenerate the overhead plate after building I. The script changes only the in-memory view and writes build/I/Routes.png.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/I/OATC-I.blend --python-exit-code 1 -P routes.py
```

## J • Executive reception to the bullpen

[Review the continuous take](walk.html) with frame stepping or open build/J/OATC-J.blend. J is a blocking experiment derived from I. Only J moves the gallery plant from (26, 57) to (29.65, 62.1) ft. Use MOVE • Gallery plant to adjust the whole plant. The earlier map shows the I position.

Whitaker (teal) and Barrett (ochre) start outside executive reception already walking. They pass the first pier together. Whitaker looks toward the cluster at about 9.7 seconds. The 32 mm camera begins its pan just after her look and eases into the new composition. The last second holds for the team's response. The stand-ins have baked poses for judging movement and framing. The seated team is static. Replace the stand-ins with cast rigs for performance and recheck clearance in costume.

Run from this directory after building I. For a few test frames append `-- preview` to the Blender command. Render the complete sequence before encoding. The silent 640 × 360 Cycles proxy uses two samples per frame. The saved Blender scene retains the source render resolution. FFmpeg holds the last image for frames 337–360, matching the Blender timeline.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/I/OATC-I.blend --python-exit-code 1 -P walk.py
uv run --with imageio-ffmpeg python walk_encode.py
```
