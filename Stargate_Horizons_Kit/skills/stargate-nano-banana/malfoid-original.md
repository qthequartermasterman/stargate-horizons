---
name: malfoid-nano-banana
description: Read when the user makes a Malfoid still with Google's Nano Banana 2 or Nano Banana Pro (Gemini app, AI Studio, Freepik, Civitai or another host), such as a keyframe or start frame for video, an empty location plate, or an edit of a frame.
---

# Nano Banana for Malfoid stills

Google's Nano Banana models are the kit's main tool for stills: start frames for image-to-video, empty location plates,
and edits of a frame. As of late 2026 that means Nano Banana 2 (and 2.1), a cheaper Lite on some hosts, and Nano Banana
Pro (slower, better at crowded scenes and exact layouts). Names change; check the host. They read plain sentences and
hold a face from a reference well. For text in the picture, new head sheets or remastering a soft video frame, see
`GPT_IMAGE.md`. For an object that refuses to go away, see `SEEDREAM.md`.

## 1. Ask first

Before the first prompt, find out (two or three questions at a time):

1. **Which host and which model?** Nano Banana 2 for most frames; Pro when a scene with several people keeps failing.
2. **How does it attach images, how many, and how does a prompt point at one?** By order ("Image 1", "the first
   image"), by tag (`@img1`), or not at all. Rewrite every `[Image N]` into that syntax. (As of late 2026 the model takes
   up to 14 images; many hosts allow fewer.)
3. **Does it have aspect-ratio and resolution settings?** Set them there: 16:9 and the highest resolution offered for
   video frames. A ratio or "4K" typed into the prompt does little. If there is no setting, end the prompt with "Make it
   a wide 16:9 image." On an edit, the output usually takes the shape of Image 1.
4. **Is it a chat app (the Gemini app)?** Start a new chat for each picture, so "Image 1" can't mean an earlier image,
   and put "Generate this image using my prompt verbatim:" before the prompt.

Then, per picture, give the user: the files to attach, in order; the settings; the prompt in a code block. On a fix,
re-send the whole prompt, never a fragment to splice in.

## 2. Writing for it

- **A brief to a cinematographer, in plain sentences.** The first sentence says what the image is and its look: "A
  cinematic wide film still, shot on an ARRI Alexa Mini with a 32mm lens."
- **Trust the references.** Don't describe a face, hair or outfit the images already show: the model blends your words
  with the picture and the likeness drifts. Describe only what is new: where she is, her pose, her expression, the light.
  The one exception is the short identity line from `CAST.md` (face, eyes, hair): it is the proven wording and always
  goes in, exactly as written.
- **Small details drop out unless written every time:** a necklace, a hair ornament, glasses, gloves, a scar. Name each
  one in every prompt where it should show.
- **About 250 words at most.** Past that, late instructions fade. Put the critical things first and repeat the one that
  must survive in the last line.
- **One look line per scene, pasted word for word into every shot,** e.g. `Kodak 5219 film stock, fine grain, gentle
  halation, rich deep shadows, photorealistic.` A paraphrase drifts the look.
- **Facing and gaze in frame terms only:** "facing the RIGHT edge of the frame". Never mix "her left" with "frame
  left"; they are opposites.
- **"Anamorphic" can bring black bars.** Ask for the effects instead (shallow depth of field, oval bokeh) and add "a
  full-bleed frame, edge to edge, no black borders".
- **Never name a lamp, not even to forbid it;** you get lamps. Write "a warm glow from somewhere out of sight".
- **Say what IS there.** "Dark bookcases filling the right of the frame to its edge", not "no windows". One short
  exclusion at the end is fine: "No people. No text, no watermark."
- **Hands break when they hold small things.** Keep them still and empty: in a lap, at the sides, on a chair arm.
- **The anime look:** call the image "an illustration" in a named style and restate the style in the last line.
  "Frame", "screenshot" or "screencap" bring letterbox bars and fake subtitles. Use `anime_head.jpg` / `anime_body.jpg`
  where the character has them.

## 3. Reference order and roles

Attach the image the picture is BUILT ON first, then the people. Then say in the prompt what each image is for, and
only that:

- **From scratch, one character:** "[Image 1] is the woman: use ONLY her head, her face and her hair. [Image 2] is her
  uniform only." ([Image 1] = `head.jpg`, [Image 2] = `body.jpg` or an outfit sheet.)
- **Into a plate:** "[Image 1] is the room and the camera." Then each character's head and outfit, in the order the
  prompt mentions them, the main character first.
- **When a sheet's angle or studio light leaks in:** "[Image 2] gives only her face and hair, NOT the angle of her head
  or its lighting."
- **Every person in frame needs her own appearance images.** A person with none tends to come out as a copy of someone
  else.
- **Three to five images is the sweet spot;** past about six, faces blur together.
- **The full `head.jpg` sheet works;** the model doesn't copy its two-panel layout. If a host copies it anyway, use
  `head_front.jpg`.
- **Call people "the first woman", "the second woman", "the young man",** not by name; character names can trip
  filters (`MODERATION.md`).
- **Hosts with saved characters:** a saved `[@Draconia]` replaces her head and body pair. How to build one:
  `REFERENCES.md`.

## 4. Placing characters into a plate

The best keyframes come from an EMPTY plate of the room plus each character's sheets. A plate with a character already
in it degrades her face; leave her out and let the sheets carry her.

- **Hold the plate:** "Keep [Image 1] exactly as the room and the camera", naming two or three landmarks to place people
  against.
- **One line per person:** where (against a landmark, not "on the left"), which way she faces in frame terms, what she
  is doing, her expression.
- **Give them the room's light,** not the studio light of the sheets: say where the light falls on them.
- **Size:** "at the right size for the chair and the room".
- **Wides with three or more people go wrong** (figures too big, faces mush). Make the close and two-person frames
  first; do the wide last.
- **When it won't put people where you need them, composite:** cut them out of a take in any free editor (Photopea,
  GIMP), paste them at the right size and place on the plate, then run a heal edit: "[Image 1] is this exact frame: keep
  everyone exactly as they are, at exactly their size and in exactly their place. Only repair a rough composite so it
  looks like one real photograph: no cut-out edges or halos, feet resting naturally on the floor, their edges taking the
  scene's light, grain and focus."

### Example 1: two characters into a plate (a start frame)

Attach, in this order:
- [Image 1] the user's empty plate of the bedroom (made as in section 7)
- [Image 2] `references/draconia/head.jpg`
- [Image 3] `references/draconia/body.jpg`
- [Image 4] `references/pansy/head.jpg`
- [Image 5] `references/pansy/body.jpg`

Settings: 16:9, highest resolution (2K or more), Nano Banana 2 or Pro.

```
A cinematic wide film still, shot on an ARRI Alexa Mini with a 32mm lens. Keep [Image 1] exactly as the room and the camera: the low vaulted stone bedroom, the four-poster with green velvet hangings, the window of dark green lake water behind it, the washstand and the small dark-framed mirror on the right wall. [Image 2] is the first woman's face and hair, [Image 3] her uniform. [Image 4] is the second woman's face and hair, [Image 5] her uniform. The first woman stands at the mirror on the right wall, in profile, facing the RIGHT edge of the frame, looking at her own reflection, still and composed, lips closed. The second woman sits on the foot of the four-poster, turned toward her, talking brightly, her hands resting in her lap. Each is exactly as in her own images. The cool green light from the lake window falls across them both; the corners of the room sink into deep shadow. Evening. Kodak 5219 film stock, fine grain, gentle halation, rich deep shadows, photorealistic. A full-bleed frame, edge to edge, no black borders. No other people. No text, no watermark.
```

## 5. Edits

The shape that works: **"Use [Image 1] as the frame. Change only this: ... Keep everything else exactly the same."**

- **Describe the end state, not the move:** "the trunk is gone: bare flagstone floor where it stood".
- **Removals stay short.** A long description of the thing to remove keeps it in the picture.
- **Several changes go in ONE edit,** numbered ("Change only these three things: 1. ... 2. ... 3. ..."). Replace an
  object in one edit, not remove-then-add.
- **Keep the original.** Chained edits (an edit of an edit of an edit) degrade: contrast climbs, skin turns waxy, grain
  and detail vanish. For each fix, go back to the clean original and make ONE edit carrying every correction so far. A
  full redo works the same way: the original images, the same model, the note folded into the prompt; never feed the
  last output back in.
- **Iterate on the best take's prompt.** Rebuilding the whole approach mid-way usually makes things worse.
- **When it adds the thing you asked it to remove** (asked to remove a scarf end, it drew a second one, three times):
  stop rewording after two failures. Run the same short edit on another model (`SEEDREAM.md` deleted it first try), or
  paint it out by hand in an editor.

### Example 2: cleaning up a plate (an edit)

Attach, in this order:
- [Image 1] the plate to fix
- [Image 2] another view of the same room that shows the washstand and mirror

Settings: the same ratio as Image 1, highest resolution.

```
Use [Image 1] as the frame. Change only these three things, using [Image 2] (the same room seen from its other end) as the guide:

1. The dark wooden trunk at the foot of the bed is gone: bare flagstone floor where it stood.
2. The opening in the stone wall on the RIGHT of the picture is filled in: solid rough grey stone wall, the same stonework as the wall around it.
3. Against that stone wall on the RIGHT stand the washstand and the mirror from [Image 2]: the white marble-topped washstand with the white jug and basin on it, and above it, hanging on the wall, the mirror in its plain dark frame.

Keep everything else exactly as it is in [Image 1]: the four-poster bed, its green velvet hangings, the window of lake water in its deep stone recess, the writing table on the left, the walls and arches, the light and the colours. No people anywhere. No text, no watermark.
```

## 6. A tiny face in a wide frame

A face that fills only a sliver of a wide frame comes out smeared, and asking the whole frame to fix it rarely helps.
Fix the face at full size:

1. In any image editor, crop a square around the head, about an eighth of the frame's width.
2. Edit the crop at 1:1, with [Image 1] = the crop and [Image 2] = the character's `head.jpg`:

```
[Image 1] is a close crop of a film frame. Keep it exactly: the framing, the pose, the angle of her head, the light, the colour and the grain. Repair only her face so it is sharp and clean, her face and hair exactly as in [Image 2]. [Image 2] gives only her face and hair, NOT the angle of her head or its lighting.
```

3. Paste the result back over the original as a layer, scale it to fit exactly, feather (soften) its edges, and nudge
   the colour until the seam disappears.

## 7. Consistent plates of one location

Plates made one angle at a time each invent their own room: a table switches sides, a window appears over a door. To
keep one room:

- **Make and approve ONE master plate first:** wide, empty of people, a named lens, no text.
- **Get the other angles FROM it,** with the master as [Image 1]: "The camera turns, the room does not. This is the room
  in [Image 1] seen from a new angle: the camera now stands beside the fireplace and looks across the room toward the
  sofa. The fireplace is behind the camera and out of frame." Then say, left to right, what the new frame shows.
- **Or make three angles in one generation:** set a tall 9:16 ratio and ask for "three photorealistic film stills of
  the room, stacked in one tall image and divided by solid black bars; each is a full 16:9 frame filling the whole
  space between its bars, no letterbox", with one line each for TOP, MIDDLE and BOTTOM. Crop them apart after. One
  generation keeps them in agreement.
- **To keep a feature out of an angle,** say it is behind the camera. Don't drop the plate image: the room's identity
  goes with it.
- **Keep a clean version of every plate.** Dress copies (props, a lit fire) from the clean one, never from each other;
  when a feature must go, start from the clean plate that never had it.
- **The same look line on every plate of the room.**
- How plates are used across a video scene (each camera side, doors, matching far ends): `SCENES.md`.

## 8. Refusals

See `MODERATION.md`. One Google-specific habit: change the wording before sending a refused prompt again; repeating
the identical blocked prompt over and over can get flagged.

## 9. Fix table

**Rule:** a reroll fixes a fluke. If the same thing fails twice, it isn't luck: compare with the last prompt that
worked and undo what changed.

| Symptom | Fix that worked |
|---|---|
| Face drifts from the sheet | Delete any words describing her face, hair or clothes; scope the image ("use ONLY her head"); drop extra images. |
| A person comes out as a copy of another | Give every person her own head and outfit images, each scoped to her. |
| Necklace, glasses or hair ornament missing | Name it in this prompt, every time. |
| Black bars | Remove "anamorphic", "frame" or "screencap" wording; add "a full-bleed frame, edge to edge, no black borders". |
| Lamps keep appearing | Remove every lamp word; "a warm glow from somewhere out of sight". |
| Faces the wrong way | Frame terms, wrong side named: "faces the RIGHT edge of the frame, not the left". Still wrong: flip a copy of the head sheet left to right (check side partings; never flip lettering). |
| Characters look pasted on, studio-lit | Say where the room's light falls on them; "not the studio light of the reference sheets". |
| Picture grows contrasty and waxy | Chained edits. Back to the clean original; one combined edit. |
| It adds what you asked it to remove | Another model, or paint it out (section 5). |
| Group wide: figures too big, faces mush | Close shots first, wide last; composite and heal (section 4); fix faces (section 6). |
| A small prop renders huge | Give its size in words ("about the size of a deck of cards"); else crop, edit, paste back. |
| Bad hands, again | Change the pose: hands empty and resting. |
