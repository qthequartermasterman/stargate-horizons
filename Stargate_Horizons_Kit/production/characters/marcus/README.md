# Marcus Reed · likeness study 01

[Review the five views](review.html) after building. Compare against the [approved portrait, head and body](../../../references/characters/marcus/). Those images guide the proportions and framing only. All views are Cycles renders. This is a first casting pass pending approval.

## Rebuild locally

Run `python3 build.py` from this directory. Tested with Blender 5.3.1 on macOS with bundled Rigify, Python 3 and curl. Set `BLENDER` to override the executable. The first run downloads about 312 MiB, checks archive hashes and installs the extension in an isolated local profile. All binaries, temporary files and renders live under ignored `build/`. Save work in a separate file as rebuilding replaces the study.

- `marcus.py` fits MPFB shape keys, attaches the costume and generates Rigify. The provisional adult build measures about 1.85 m before hair. The stock suit stands in for the dark field jacket and practical trousers.
- `groom.py` grows seeded mesh ribbons on the fitted skin and transfers deform weights. Hairline, ears, chin and upper lip use millimetre thresholds specific to this fit. Recheck those boundaries whenever changing proportions.
- `study.py` saves `build/Marcus-Reed.blend` with packed textures, relaxed arms and the three-quarter camera. The tilted portrait pose is applied only for its render.
- `verify.py` reopens the packed file with automatic script execution disabled. It checks texture packing and measures mesh movement under head, jaw, eye, eyelid, brow, arm, finger and foot controls. The test poses are discarded.

Select Marcus.RIG in the Outliner, enable viewport overlays and enter Pose Mode. The arms start in FK. The embedded Rigify panel script can be skipped for basic posing. Hide the two dense groom meshes in the viewport for faster blocking if needed.

Before using this in an episode, review the eyes and brow, cheek and jaw proportions, then test a blink, speech, desk contact and seated deformations in close-up. Check facial hair during articulation and replace the stiff temporary jacket. Movement checks alone cannot establish likeness or animation quality.

## Sources

[MPFB 2.0.18](https://extensions.blender.org/add-ons/mpfb/) and Rigify are build tools. The [MakeHuman CC0 system pack](https://static.makehumancommunity.org/assets/assetpacks/makehuman_system_assets.html) supplies skin, eyes, brows, lashes, teeth, tongue, male_casualsuit05 and shoes04. See [MPFB model licensing](https://static.makehumancommunity.org/mpfb/faq/can_i_sell_models.html). The groom is generated locally. No third-party binaries are tracked.
