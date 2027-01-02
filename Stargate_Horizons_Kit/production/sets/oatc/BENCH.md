# V | Owen’s workstation

[Compare 141 and 142, then open the repair insert](bench.html) · [Floor plan](plan-A.svg)

The director liked the atmosphere of U but found the desk plastic and staged. Preserve the facing cluster, the three different screens, both laptops, the tower, the adjustable arm and the permanent repair return. This study tests the scale of equipment, how each surface catches light and the signs of a single repair in progress. Approval is pending.

142 matches 141’s position and 25 mm lens. Lights, exposure, focus and materials change together. 143 uses a 46 mm lens focused on the card. Judge the wood edge, keycaps, metal stand and shadows under the tools at full size. All frames are direct Cycles renders. Other desks and background furniture remain at U quality.

## Production

Use the MOVE controls for the keyboard, mouse, stoneware, log, repair station, filter, loose parts and acquisition card. The log and removed components suggest a capacitor replacement. Clear or swap these between cases. The board is a scenic prop. Check cable slack when moving the station or keyboard. Cables have fixed curves. The iron and its lead still need separate performance controls for a pickup. The chair and monitor controls carry over. No actor reach or animation test is included.

V is a separate full-floor file with shot-specific fill and reduced overhead lighting. Keep S as the floor master. The two views are lighting studies for this workstation only.

## Rebuild

Start from [U](DAYLIGHT.md) and keep its original 141_Bench.png for comparison. Run from this directory with Blender 5.3.

```sh
blender -b build/U/OATC-U.blend --python-exit-code 1 -P bench.py
blender -b build/V/OATC-V.blend --python-exit-code 1 -P bench_check.py
```

Append `-- metal` to the first command for Apple GPU rendering. Add `preview` after the separator for half-resolution tests without saving, or `save-only` to update the local scene without rendering. A full run saves the packed study and both 1920 × 1080 frames under build/V. Keep generated assets out of Git.

All new geometry, lettering and procedural finishes are original. The inherited oak, concrete, sky, Denver and terrain assets retain [U’s source credits and terms](DAYLIGHT.md#asset-credits).
