# O · Reception and interviews

[Review the sixteen frames](arrivals.html) or [open the overhead](build/O/87_Plan.png). This proposal changes the visitor side of N. The shared executive reception remains as approved.

## Blocking choices for review

From the elevators, the visitor sees the two-position counter against a freestanding sign wall. The north end has a lower writing surface. A camera can stay behind a visitor as they approach, pick up the receptionist over their shoulder, then follow them around the north edge of the sign to reveal someone waiting at the east windows. The lettering and finishes are provisional. Follow the [approved seal and reception hierarchy](SET.md#reception-identity-for-final-detailing) during detailing.

The original 18 × 6 ft Front Range mural hangs above the sofa on the lobby side of the observation wall. The artwork is approved for the finished set. Preserve the layered mountain and skyline silhouettes, muted palette and FBI motto shown in frames 90 and 93 as the surrounding materials and lighting are refined. Move the framed artwork and lettering together with MOVE • Front Range. The two wash lights are separate.

Interviews 1 and 2 each have a second entrance from the staff gallery. Their doors swing into the rooms on either side of observation, keeping the corridor clear for a walk-and-talk. Interviews 3 and 4 retain a single lobby entrance.

Interviews 1 and 2 flank the observation room. Its former lobby door is filled in. An observer enters from the north staff gallery and can watch either room. The Interview 1 table puts both parties in profile from observation. Cameras 82 and 83 stay on the same side of the eyeline for a conventional reverse. Camera 86 sees the table from the lobby, so close the door before a private conversation.

Across the lobby, Interview 3 has a table and three chairs. Interview 4 has a sofa, low table and two seats for a quieter witness conversation. A small workroom separates them. All four rooms open onto the visitor side.

## Rebuild and shoot

Start with the [N scene](SET.md#counsel-and-prosecutors). Run from this directory in Blender 5.3.

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b build/N/OATC-N.blend --python-exit-code 1 -P arrivals.py
```

The script writes build/O/OATC-O.blend and renders the gallery locally. Append `-- 78 79` to regenerate only those stills alongside the scene. The saved scene opens on camera 79 with doors closed. Tests use half resolution and nine samples.

- In O • Coverage, cameras 78–80 and 88–89 cover arrival and waiting. Cameras 81–86 cover the suite. Camera 87 clips the roof for a north-up plan.
- Keyframe Open on each OPEN • door root from 0 to 1. Frame 86 opens the lobby entrance to Interview 1. Frame 91 opens OPEN • Staff Interview 1. Frame 92 also opens OPEN • Staff Interview 2. Cameras 90 and 93 cover the mural.
- Enable O • Stand-ins for viewport and render to restore the six scale figures. MOVE • roots position furniture and PROP • roots position loose dressing separately.
- The observation panes use a directional shader for the screen effect. Check reflections again under final lighting. Elevator cars, operational security hardware, recording equipment details and the final graphic identity remain for later passes.

No external assets added. Keep the inherited [city credits](BLOCKOUT.md#source-credits-to-retain-with-derived-work) with derived work.
