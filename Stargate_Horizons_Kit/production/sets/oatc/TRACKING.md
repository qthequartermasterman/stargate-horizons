# T · Arrival

[Director review with synchronized plan](tracking.html) · [Silent take](build/T/OATC-Arrival.mp4) · [Shot scene](build/T/OATC-T.blend)

A single 24 mm camera follows Marcus from passenger car S3, past reception, through the north staff door and along the gallery. His glance toward Owen leads the camera into the bullpen. Marcus briefly crosses the sightline as Owen swivels. Whitaker, seen earlier at the west end of the gallery, approaches in the background.

## Director feedback

The route and shift of attention to Owen work. The camera moves a little more than the director prefers. Keep T as a blocking reference. For future coverage, try settling earlier and letting Owen’s turn and Whitaker’s approach play within a held frame. Reframe when a story beat needs it.

## Review beats

| Time | Check |
| --- | --- |
| 0–8 s | Can we read the office identity as Marcus turns out of the elevator bank? |
| 8–17 s | The staff door opens automatically as a blocking cue. Badge use and physical contact are deferred. |
| 17–37 s | The north gallery plays in real time. Consider dialogue here. The glass room and executive reception orient the viewer before the turn. |
| 37–46 s | The camera follows between the columns and workstations. Watch when Owen first attracts attention. |
| 46–53.2 s | The camera continues beyond Marcus as he slows. Judge the foreground crossing and Whitaker’s separation in the final frame. |

There are 1,277 frames at 24 fps. Marcus travels about 231 ft, reaching 4.95 ft/s. The blue, ochre and teal stand-ins are procedural blocking figures. Owen’s hands indicate typing. Exact finger contact, facial performance and clothing dynamics await final rigs.

The MP4 uses Blender Workbench at 960 × 540. Its transparent window proxies are hidden for visibility. The separate Cycles stills use the scene materials and lights. The reception lettering remains provisional. The shot file is a self-contained copy of S with baked object keys. Updating the floor requires a rebuild. S remains the master.

## Rebuild from S

Run in the set directory with Blender 5.3. The checks generate the local map data. The last step uses the same imageio-ffmpeg dependency as study J.

```sh
blender=/Applications/Blender.app/Contents/MacOS/Blender
"$blender" -b build/S/OATC-S.blend --python-exit-code 1 -P tracking.py
"$blender" -b build/T/OATC-T.blend --python-exit-code 1 -P check_tracking.py
"$blender" -b build/T/OATC-T.blend --python-exit-code 1 -P track_preview.py -- cycles 31 130 365 530 790 999 1132 1194 1240 1277
"$blender" -b build/T/OATC-T.blend --python-exit-code 1 -P track_preview.py -- movie
uv run --with imageio-ffmpeg python track_encode.py
```

For quick checks omit movie and pass frame numbers. The map uses S camera 136. The shot check samples camera rotation, door timing and static object bounds along the camera and two walking paths. This covers the lens center with a small margin and estimates body clearance. It does not validate a physical dolly or individual limb contact. Keep the [inherited city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work).
