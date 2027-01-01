# OATC architectural review A

[Review the ten cameras, site comparison and plan](review.html) locally after building. [Set direction](SET.md) records producer decisions. Plan A is approved. Site B and this architectural pass await review.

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

Downloads are cached. Use a fresh build directory after changing the query. The generator replaces build/OATC-A.blend and renders ten 960 × 540 Cycles previews. Append `-- 01 03` to render just those two shots. Save manual Blender edits separately before rebuilding. Keep generated binaries, renders and downloaded data out of Git.

The floor is 210 × 160 ft with an 11.5 ft ceiling. Blender coordinates use metres, with the floor center at the origin. Plan input uses feet from the northwest corner, positive south on the page. Use the numbered collections to fly walls, glass, ceiling or scale figures. For 06 hide the ceiling and Denver collections. For 10 also hide the west facade. The generator handles these switches during review rendering.

The standing and seated figures are scale references. Furniture, boards, glass, lighting and materials are temporary. Rooms such as stairs, restrooms and mechanical spaces are reserved volumes. No character rigs, detailed props, articulated doors, final branding or seasonal lighting yet. Review circulation, desk distances, column placement and camera lines before detailing.

## Source credits to retain with derived work

- [Building Roofprints 2024](https://data.drcog.org/MapDetail/building-roofprints-2024), Regional Data Catalog, Denver Regional Council of Governments (DRCOG), data.drcog.org. [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Filtered, reprojected and extruded for this study. [Catalog terms](https://data.drcog.org/About/).
- [Mapzen Terrain Tiles](https://registry.opendata.aws/terrain-tiles/) via AWS, Terrarium zoom 10. Decoded, resampled and projected into a terrain mesh. United States 3DEP (formerly NED) and global GMTED2010 and SRTM terrain data courtesy of the U.S. Geological Survey. [Attribution notes](https://github.com/tilezen/joerd/blob/master/docs/attribution.md).
