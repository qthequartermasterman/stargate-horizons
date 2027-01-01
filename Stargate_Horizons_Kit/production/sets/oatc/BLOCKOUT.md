# OATC architectural review D

[Review the set locally](review.html) after building. [Set direction](SET.md) records producer decisions. The downtown view at Site B is approved. The producer approved the executive suite arrangement in revision D. Furnishings and finishes remain provisional. Use **Show A** on the original ten views to compare when the earlier renders are available. The original generator is in commit 43554c3.

## Revision D · Shared executive lounge

The producer chose the wide window for Barrett. Reception now spans 52 × 11 ft. The former records room opens into a conversation area, with the seating along the gallery windows and the appliance counter and copier on the east wall. A small adjustment to Barrett’s door keeps it clear of the counter. The existing central records room now holds file cabinets. Whitaker’s office retains the approved C layout.

Start with cameras 21 (lounge), 22 (appliances), 20 (Barrett’s seated view), 15 (Whitaker’s seated view) and 11 (overhead). Camera 20 has a second render with **Blinds • Barrett interior** lowered. The appliances and framed mountain studies are set dressing proxies. Use **Show C** for older shots 01–19 when available.

## Revision C · Reception sightline

The reception front has 33 ft of glazing across a 39 ft wall, with a 21 in sill. The wood door remains opaque. A 5 ft 3 in interior window beside Whitaker’s library frames the bullpen. Her monitor moved to the left. Three library bays remain, two beside the window and one beyond the door. The waiting area is still visible to people walking past when the inner shade is down.

Compare cameras 15 and 16 for the seated view and its reverse. **Blinds • Director interior** controls the inner opening. Cameras 18 and 19 test **Blinds • Gallery** on the corridor side. Both controls are independent of the outside windows. Use **Show B** on shots 01–14 for the previous version when available locally (generator at 0f8db4f).

## Changes from A

- The 210 × 160 ft floor defines the fictional tower. Its 33,600 sq ft gross footprint is unchanged. The geodata supplies the surroundings only. No parcel fit, zoning or structural study has been performed.
- Four main desks now have centers 9 ft apart across and 12 ft between rows, down from 11 and 19. Four visiting analyst positions use the north window bay. The south bay has informal seating. Low storage, mobile boards and a clear west view keep the table usable for standing ensemble shots.
- The two offices share one 39 × 11 ft reception with a sofa, chair and secretary. The remaining 13 × 11 ft held records and a copier until revision D. The gallery entry is offset from the two office doors. Whitaker occupies the northwest corner. The library and rug distinguish her office from Barrett’s.
- Each side has a private 7 × 8 ft restroom on the common plumbing wall and a built-in closet facing into its office. Approximate remaining areas before interior finishes are 477 sq ft for Whitaker and 363 for Barrett, subtracting the WC and 3 × 6 ft wardrobe from each 19 ft deep suite. The figures are schematic.
- In Blender, use Scene Properties → Custom Properties → **Blinds • [zone]**. Zero is raised, one is lowered. Keyframe these values for animated drops. Whitaker, Barrett, executive reception and the glass conference room have separate controls. The other meeting rooms share a control. **Lower shades** in the viewer switches to separate Cycles tests for the briefing room and Whitaker’s office. The shades provide visual cover only.
- Private door leaves, fixtures, built-ins and furniture are blocking volumes. The two overhead previews hide lintels and executive door leaves to show passageways.

## Site B

The proposed fictional tower is centered at 39.7451° N, 104.9640° W. The floor is 81 m above sampled terrain. The west-facing 72° study uses a level eye 1.6 m above the floor and a cylindrical projection. Copper marks the three tallest roof sections. Angular envelopes simplify occlusion. Use the perspective cameras for actual set views.

A brings downtown closer and stacks the tallest pair around due west. C pushes that pair farther left and makes the skyline smaller. B leaves a break around west with towers either side. The table camera uses the center pier in that break. Whitaker's desk faces into the room, so a diagonal across the desk shows downtown better than a straight view toward the north wall.

The local XY approximation uses metres east and north relative to the site. The mountain grid uses a local Web Mercator scale and approximate curvature drop. Roof sections use ground elevation and height in feet. The study omits roof sections below 45 ft, inner rings and the immediate tower footprint. The fetch covers the downtown view, with limited coverage east of the building. The proxy is for composition. It does not establish a surveyed parcel, street detail or final landmark silhouettes.

## Rebuild

Run from this directory with Python 3, curl, Pillow 10.1+ and Blender 5.3.1. With uv installed, the second line supplies Pillow.

```sh
python3 fetch.py
uv run --with 'pillow>=10.1' python skyline.py
/Applications/Blender.app/Contents/MacOS/Blender -b --python-exit-code 1 -P blockout.py
```

Downloads are cached. Use a fresh build directory after changing the query. The generator replaces build/D/OATC-D.blend and renders twenty-two 960 × 540 Cycles previews plus seven privacy tests. Append `-- 01 03` to render just those two shots. Save manual Blender edits separately before rebuilding. Keep generated binaries, renders and downloaded data out of Git.

The floor is 210 × 160 ft with an 11.5 ft ceiling. Blender coordinates use metres, with the floor center at the origin. Plan input uses feet from the northwest corner, positive south on the page. Use the numbered collections to fly walls, glass, ceiling or scale figures. For 06 and 11 hide the ceiling and Denver collections. For 10 also hide the west facade. The generator handles these switches during review rendering.

The standing and seated figures are scale references. Furniture, boards, glass, lighting and materials are temporary. Rooms such as stairs, restrooms and mechanical spaces are reserved volumes. No character rigs, detailed props, articulated doors, final branding or seasonal lighting yet. Review circulation, desk distances, column placement and camera lines before detailing.

## Source credits to retain with derived work

- [Building Roofprints 2024](https://data.drcog.org/MapDetail/building-roofprints-2024), Regional Data Catalog, Denver Regional Council of Governments (DRCOG), data.drcog.org. [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Filtered, reprojected and extruded for this study. [Catalog terms](https://data.drcog.org/About/).
- [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) via AWS, Terrarium zoom 10. Decoded, resampled and projected into a terrain mesh. United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. [Attribution notes](https://github.com/tilezen/joerd/blob/master/docs/attribution.md).

## Barrett sightline studies

Whitaker’s office in C is approved. The [original options for Barrett](barrett.html) are archived for comparison. After the geographic build step, run the Blender command above three times, appending one argument pair per run, `-- door`, `-- window` and `-- wide`. These render to build/barrett without saving over the scene. Each test shifts the gallery post 2.25 ft west, adds a standing figure in the aisle and increases transparent bounces for the layered glass. All options keep both private restrooms and wardrobes.
