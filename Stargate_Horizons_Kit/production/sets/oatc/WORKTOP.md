# W | Owen’s desk in close-up

[Compare the frames](worktop.html) · [Previous study](BENCH.md) · [Floor plan](plan-A.svg)

The director found V still looked plastic and requested a small feasibility test before extending the approach. These are unprocessed Cycles frames. No video enhancement has been applied. W is a standalone look study pending review.

## How to judge it

Switch frames with 1, 2 and 3. Each uses the same 53 mm camera at f/4.8, focus point, 16:9 framing, 64 sample limit and 1920 × 1080 output.

1. **144** shows V through the insert camera.
2. **145** holds V’s lighting and exposure. The worn binder, pencils, desk mat, wood finish, keyboard and loose log pages change together. Check the contact beneath the pencil, the cup’s reflection and the scale of the keys.
3. **146** holds those changes and adjusts lighting and exposure. Compare the edge of the mat and the pen shadow. The window-side light and cool return are off-camera fixtures for this shot.

The binder replaces the spiral log for the test. The measurements and waveform carry over to the loose pages. The compact keyboard uses 19.05 mm switch spacing. The new leather mat, binder and darker wood are candidates. Keep the current desk in continuity until a decision. The mouse, mug, monitors and surrounding floor have not had this treatment. The source props have detailed surface maps. The creators do not specify that these two models are photogrammetry scans.

## Production recommendation

Spend the extra work on objects that fill the frame or get handled. Keep background dressing simple until it earns a close-up. Render cost for this small sample is manageable. Matching, fitting and maintaining props for continuity still takes individual attention. The test does not establish a full-floor cost, animation quality or performance of a video filter.

Use MOVE controls for Pocket binder, Measurements, Stationery and Mechanical keyboard. The pencil travels with the binder and the pen with the measurements. Reparent for handoffs. Cables remain static. The reusable master stays at S. W contains a local full-floor copy for context.

## Rebuild

Start with [V](BENCH.md). From this directory use Python 3.10 or newer, curl and Blender 5.3. The first download requires network access.

```sh
python3 bench_assets.py
blender -b build/V/OATC-V.blend --python-exit-code 1 -P worktop.py
blender -b build/W/OATC-W.blend --python-exit-code 1 -P worktop_check.py
```

Append `-- metal` to the build on an Apple GPU. Append `-- preview all` for half-size tests of all three frames without saving. A regular run packs the images into build/W/OATC-W.blend and leaves 146 as the active view. Earlier frames regenerate from V. Keep the entire build directory local.

## Sources

The new assets come from [Poly Haven under CC0](https://polyhaven.com/license). Keep the [inherited credits](DAYLIGHT.md#asset-credits) for the full scene.

- [Binder Notebook](https://polyhaven.com/a/binder_notebook) by DaDrood. Used the closed version.
- [Stationery Supplies](https://polyhaven.com/a/stationery_supplies) by Mateusz Sadek. Placed the cup, pencils and pens individually.
- [Wood Table 001](https://polyhaven.com/a/wood_table_001) photographed by Dimitrios Savva and processed by Rico Cilliers. Reoriented the grain for the top and front edge and adjusted tint and reflectance.
- [Brown Leather](https://polyhaven.com/a/brown_leather) by Rob Tuytel. Recolored for the desk mat, adjusted grain depth and added stitching.

New key geometry, paper and stitching are generated locally. No new binary assets are tracked.
