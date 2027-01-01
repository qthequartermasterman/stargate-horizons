# OATC • Supporting personnel study M

[Compare the two shifts](staffing.html) or [open the floor view](build/M/70_Plan.png). This is a proposal for the surrounding desks and the number of background people visible in recurring shots. The figures are static proxies. Clothing colors and desk contents are placeholders.

## Capacity

| Area | Workstations | Day seated | Busy seated |
| --- | ---: | ---: | ---: |
| North of the four leads | 4 | 2 | 3 |
| South of the field station | 8 | 5 | 6 |
| Shared investigations A | 20 | 9 | 13 |
| Shared investigations B | 20 | 10 | 14 |
| Shared investigations C | 20 | 9 | 13 |
| Supporting desks | **72** | **35** | **49** |

The four lead desks, two executive offices and one secretary bring the floor to 79 desk positions. The headcount target is 75–100 people. At the upper end, some people would need to work in specialist spaces, share desks or be off the floor. This count excludes lab benches, public reception, sofa and meeting seats. No staff assignments or shift policy are established here.

The day setup adds five standing people for 40 background figures. The busy setup adds 14 seated and four standing people, bringing the background count to 58. Amber team marks can appear separately. The four north positions and eight support positions share the office hardware with the southern groups. The low dividers preserve long views. Boxes, binders and active or dark screens suggest different work habits.

## Use in Blender

Build [L](CONFERENCE.md) first. From this directory run

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/L/OATC-L.blend --python-exit-code 1 -P staffing.py
```

Open `build/M/OATC-M.blend`. The saved scene shows the day shift. Enable **M • Additional staff** in both viewport and render for the busy version. Toggle **M • Team marks** separately for the four leads. Toggle both staffing collections off for an empty floor. The desk and chair controls are separate from the CAST controls so actors can stand up or change seats. Each has a matching area and position number. Duplicate linked screen data and its material before changing a single insert.

M inherits the conference lounge and uses the gallery plant position tested in J. The walk animation remains in its own scene. The 20 previews include paired shots 65, 66, 69 and 71. Append `-- 66 71` to rebuild just those two pairs. Generated media stay local. Retain the [geographic credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).

## Visibility check

The plant beside the tripod lamp accounts for most of the obstruction from Barrett’s seat. The Barrett tab compares the approved plants with that one plant reduced to 0.61 scale from 1.13. The Plant test and Sofa tabs also show an alternative with all three plants at 51% of their original sizes. The saved scene retains all original scales. Append `-- plants single` to rerender these tests.
