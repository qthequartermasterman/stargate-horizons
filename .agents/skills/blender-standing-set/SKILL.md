---
name: blender-standing-set
description: Plan, generate, review and refine reusable Blender television sets from story and visual references. Use for floor plans, architectural blockouts, director-led room revisions, walk-and-talk tests, continuity checks and production detailing in Stargate Horizons or similar episodic projects.
---

# Blender standing sets

Build a persistent location that actors can inhabit across episodes. Judge a design by the scenes it supports. Keep one spatially consistent master and make camera choices reproducible.

## Find the current decision

- Start at the repo root. Inspect the worktree, show bible, reference register, location notes, set direction and latest approved revision. For this show look under `project/`, `Stargate_Horizons_Kit/references/` and `Stargate_Horizons_Kit/production/sets/<location>/`. Check actual files against any older register entries.
- Identify what is approved, provisional, rejected or deferred. Preserve approved decisions unless the producer revises them. Separate the authority of a layout from the mood of a photograph. For OATC, approved original images carry more weight than photographic drafts.
- For new work, resolve only choices that change the design. Establish footprint, era, headcount, access, recurring cast, story uses, exterior views, delivery framing, directing style and asset constraints. Recommend a concrete default and explain its story consequence. Resume existing work at the first unresolved decision.
- Respect the requested stage. When asked for notes, update continuity documents only. When asked to batch secondary rooms, deliver them together. A question about why a layout works calls for an explanation before changing it.

## Plan before dressing

1. Draw a dimensioned, north-up 2D plan with labeled rooms, windows, column grid, door swings, furniture footprints and movement paths. Agree on world origin and units. Document conversions to Blender meters.
2. Trace character journeys. Check what a visitor can see, how staff enter, how an object moves between rooms, where people pause, and whether an arrival can be revealed in a motivated camera move. Consider who sees whom through glass, including from seated height.
3. Establish the exterior once. Orient real geography, horizon, tower height, sunlight and sightlines consistently across rooms. Distinguish measured data from invented development. Preserve sources and attribution.
4. Review the plan with the producer before locking architecture when approval is requested. Give alternatives only for choices that matter, with comparable views and one focused question.

## Build in Blender

- Inspect existing scripts and Blender version first. Run the documented build from its expected working directory. Use a fresh process and the correct predecessor scene. Keep deterministic Python generators, scene names, dimensions and rebuild instructions. Write each candidate to a separate ignored output path. Preserve hand-authored changes before regenerating.
- Build the shell and circulation first. Block priority sets at human scale, then secondary spaces. Use consistent materials and shared fixtures. Add clothed scale stand-ins on separate toggles. Save the usable master with review figures and guides hidden before applying temporary render states.
- Give walls and ceilings removable collections. Place door pivots at hinges, wire sliding panels and group shades by room. Keep controls keyframeable. Parent furniture parts to movable roots. Separate episode inserts, papers, displays, board contents and handheld props so they can change without rebuilding the room.
- Keep personal dressing tied to character behavior. For example, offset monitor arms can protect a conversation eyeline while letting a reclusive team member accumulate extra screens. Keep technology and signage within what occupants know.
- For this project use original work or free assets cleared for commercial use. Record provenance, license, modifications and attribution. Flag unresolved rights before integrating an asset.

## Direct a review

- Render inexpensive stills before detail work. Compare a north-up overhead with entry, seated, reverse, and occupied wide views. Show both states of important doors, blinds and screens. Use matching lens, height, lighting and cast positions when comparing layout variants.
- For Horizons compose and deliver 16:9. Check optional centered 2:1 guides without baking them into renders. Favor smooth, purposeful movement. Test the start, handoff of attention and end of each walk-and-talk. Use a moving preview when timing matters. Avoid an unmotivated orbit.
- Inspect the actual renders. Look for blocked faces, awkward headroom, reflection leaks, clipping, inaccessible props and contradictory geography. Fix issues and rerender affected views. Reopen the saved file in a fresh process to verify controls, parentage, references and default states. Test representative paths with relevant doors open and record what clearance was checked. Treat staging tests as production guidance.
- Publish a small local HTML gallery with named comparisons, full-size links and a plan. Check every link. Provide inline frames and absolute workspace links to the review, scene and plan. State the main decision, any untested assumptions and what is still provisional. Record approvals and reasons in set and room notes.

## Finish and reuse

Review the complete floor for continuity before the photoreal pass. Establish one hero room as the material and lighting benchmark. Compare required lighting setups, then extend room by room. Separate permanent set geometry, lighting, characters, cameras and episode dressing. Test a linked shot with an updated master and verify that local animation survives before rolling out the workflow.

Track scripts, review source, checks and documentation. Keep generated blends, renders, caches and other large binaries out of Git here. Follow the user's current commit and push instructions and preserve unrelated changes.

## Working example

For OATC start with `Stargate_Horizons_Kit/production/sets/oatc/SET.md`. Study S combines the full floor. Read `SUPPORT.md` for its predecessor, build and validation commands. Use `support.html` for the room index, `walk.html` for motion and `framing.html` for composition. Earlier studies retain their original staging. Check for newer revisions before choosing a master. If local builds are absent, follow predecessor instructions back to the first available input.
