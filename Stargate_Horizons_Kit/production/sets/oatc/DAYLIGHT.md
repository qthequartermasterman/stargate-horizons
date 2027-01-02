# U | West bullpen daylight

[Review the frames](daylight.html) locally after rendering. U is a lighting and finish study awaiting director review. Keep [S](SUPPORT.md) as the full-floor master. No changes to T’s camera move.

## Director review

- **140 · Four desks** looks west from just beyond Owen’s return. Check whether faces could hold attention against the windows. The four stations overlap deliberately. Marcus and Maya sit across from Elena and Owen.
- **Compare** uses the same fixed 28 mm camera for both images. Drag the divider or use the arrow keys. Both views omit the shift extras.
- **141 · Bench** uses a second fixed 25 mm camera. Check Owen’s mix of institutional equipment and personal additions. His issued screen remains on its arm beside the vertical monitor and old silver panel. A magnifier, iron, open circuit board and parts bins occupy his return.

Treat this as a daylight benchmark. The floor outside the west bay retains its earlier finishes. Before close photography, break up repeated façades, fill in the streets, refine the plants and dress visible case paperwork. Check seated faces and monitor glare with performers before extending the look to the other lighting setups.

## Rebuild from this directory

Start with build/S/OATC-S.blend. Use Blender 5.3, Python 3 and curl. The first step needs internet access on a cold cache.

```sh
python3 daylight_assets.py
blender -b build/S/OATC-S.blend --python-exit-code 1 -P daylight.py -- compare
```

Append `metal` for Apple Silicon GPU rendering. Append `preview` for half-resolution tests without saving the scene. A full run saves build/U/OATC-U.blend with image files packed and 140 active. It writes 140_Daylight.png and 141_Bench.png. The compare option also writes 139_Blockout.png. All three final renders use Cycles, 48 samples, 1920 × 1080. Keep build outputs local.

Use the existing MOVE chair roots and TURN monitor pivots for blocking. The new mesh backs and display fittings follow them. The repair station dressing remains in floor coordinates. Move it with the return if redressing. The afternoon sun provides the key. The sky texture supplies ambient light, with its brightest values limited to avoid a second hard shadow. West glazing mixes transparency with a small reflection. The low buildings share the master’s Denver coordinate system and elevation datum. Tree placement is approximate.

## Asset credits

- Keep the [geographic credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work) with derived work. Additional low roof sections come from [Building Roofprints 2024](https://data.drcog.org/MapDetail/building-roofprints-2024), Regional Data Catalog, Denver Regional Council of Governments (DRCOG), data.drcog.org, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Filtered below 45 feet, projected, extruded and shaded. The first U download returned 10,545 features before site exclusions.
- [Poly Haven CC0 assets](https://polyhaven.com/license) include [Kloofendal 48d Partly Cloudy Pure Sky](https://polyhaven.com/a/kloofendal_48d_partly_cloudy_puresky) by Greg Zaal and Jarod Guest, [Oak Veneer 01](https://polyhaven.com/a/oak_veneer_01) by Jenelle van Heerden and [Concrete Wall 004](https://polyhaven.com/a/concrete_wall_004) by Charlotte Baglioni and Dario Barresi. Only the sky comes from the panorama. Denver and the Front Range are geometry.
