---
name: malfoid-gpt-image
description: Read when the user makes a Malfoid still with OpenAI's GPT Image 2 (ChatGPT images, or a host such as Civitai or fal), such as a new composition, text in the picture (a sign, a letter, an end card), a head sheet, or a remaster of a soft video frame.
---

# GPT Image for Malfoid stills

OpenAI's image model: as of late 2026, GPT Image 2 in ChatGPT and the API, and GPT Image 2.5 on some hosts (Civitai,
for one, lists one variant for new pictures and another for edits; check your host). In this kit it does four jobs:

- **New compositions,** when no frame or plate exists yet.
- **Text in the picture:** signs, letters, labels, end cards. Its strongest skill.
- **Head sheets** for a new look or a new character.
- **Remasters:** turning a soft frame from a video clip into a clean still.

For putting characters into a plate, or an edit where the face must hold exactly, Nano Banana usually holds a likeness
better (`NANO_BANANA.md`).

## 1. Ask first

1. **ChatGPT, or another host? Which model?**
2. **How does it attach images, and how does a prompt point at one?** Rewrite every `[Image N]` into that syntax. Does
   it have a separate edit mode or edit model? Size and quality settings? (Quality high for any text or face.)
3. **If it's ChatGPT:**
   - It rewrites prompts. Put `Generate this image using my prompt verbatim:` on the first line, then the prompt.
   - **One chat per character, and per job.** In a long chat, "Image 1" can drift to an earlier picture and an earlier
     face leaks in. Several takes in one chat can also come back nearly identical; a new chat gives a fresh take.
   - **Aspect ratio:** if there's no size setting, end the prompt with "Make it a wide 16:9 image." (or "a tall 9:16
     image"). It may still return 3:2; crop to 16:9 in any editor before using it as a video start frame.
   - **Instant vs Thinking** (Thinking on paid plans, as of late 2026): Instant for a single frame or an edit; Thinking
     for multi-panel sheets and dense text.
   - Attach the images in the same message as the prompt, in the prompt's order.

Then, per picture, give the user: the files to attach, in order; the settings; the prompt in a code block. On a fix,
re-send the whole prompt.

## 2. Writing for it

- **Concrete visual facts in plain sentences.** "Stunning, masterpiece, 8k" do nothing. A named lens, a named light
  source and "real skin texture, fine film grain" do a lot. Use the word "photorealistic".
- **Label every attached image by number and role** at the top: "[Image 1] is the frame to edit. [Image 2] is her head
  reference, for her face and hair only."
- **Don't re-describe what a reference shows.** A colour word beats the reference: to keep the colour the image shows,
  say nothing about it; name a colour only to change it. The exception is the short identity line from `CAST.md`, which
  always goes in exactly as written.
- **Facing and gaze in frame terms:** "her head turned toward the RIGHT side of the frame". Never mix "her right" with
  frame directions.
- **It invents freely.** To match an existing clip, start from a real frame (section 6), not a description.
- **No transparent backgrounds** (as of late 2026): generate on plain black or white and cut out later.

## 3. Edit or regenerate

- **Edit** (ChatGPT: open the image and use its edit or select tool; elsewhere: the edit mode or edit model) when the
  picture is right except for one thing. Write it in three parts: **Change:** exactly what changes. **Preserve:** the
  list of what stays (camera, framing, faces, poses, room, light, colour). **Constraints:** photorealistic, match the
  grain, no text, no watermark. Repeat the preserve list on every edit.
- **Regenerate** when the composition itself is wrong.
- **Never stack edits.** An edit of an edit of an edit comes out over-contrasted and crunchy. Go back to the clean
  original and make one edit that carries every change so far.
- **Don't flip an image to fix which way someone faces:** it mirrors any lettering.
- **One wrong letter on a good image:** edit with the SAME model: "Keep this image exactly the same. Correct only the
  text so it reads exactly: ...". Another model changes the whole look.

## 4. Text in the picture

- **The exact text on its own lines, in quotes,** introduced by "it reads exactly:". End with "No other text anywhere."
- **Spell hard names letter by letter:** "The first word is spelled D-a-p-h-n-e."
- **Name the lettering:** "elegant handwritten dark ink", "gold serif capitals", "white chalk on a slate board".
- **Make it physically possible:** a cover title only shows if the book is closed, cover up.
- **Keep handwriting to a few lines.** For a full letter, make a few lines legible and let the rest fall out of focus.
- **Background signs you don't need to read:** say they are blurred or illegible rather than inventing words.
- **An end card:** plain black, the exact title in quotes, its typeface, size and place ("centred, white serif
  capitals"), "No other text."
- Quality high. Check every word before using the picture.

### Example 1: a handwritten note (an insert shot)

Attach: nothing.
Settings: landscape (16:9 if offered, else 3:2 and crop), quality high.

```
A photorealistic close insert shot from directly above, 50mm lens: a single sheet of cream parchment lying on a dark oak writing table, a black quill resting beside it and a few small drops of dark ink on the wood. Warm light falls from the top left; the wood around the parchment sinks into soft shadow.

On the parchment, in elegant handwritten dark ink, on three lines, it reads exactly:
"Daphne,
Library. Midnight.
D."
The first word is spelled D-a-p-h-n-e.

The parchment fills most of the frame, flat and sharp from edge to edge. Real paper texture with fine fibres, the ink bleeding very slightly into them, fine film grain. No other text anywhere. No watermark.
```

## 5. Head sheets

The kit's head-sheet layout (two floating heads on black: a three-quarter front and a rear) is set out in
`REFERENCES.md`. The wording that holds it on this model:

- **"each a floating head"**, and **"In both views her neck fades softly into the black background halfway down its
  length, and below that there is only black."**
- **Take only the head from the identity image:** "nothing below her neck carries over".
- **Describe what IS there.** Writing "no shirt" or "no clothing" tends to backfire; the fade wording above does the
  job.
- **Never use a picture that shows a top or collar as a layout reference:** the top comes along with the layout.
- **A front view leaves the back undefined.** Say in words how the hair sits from behind (a bun, a braid, how long), or
  the rear panel gets a generic guess.
- Landscape (3:2 or 16:9), quality high.

### Example 2: a head sheet for a new hairstyle

Attach: [Image 1] `references/daphne/head.jpg`
Settings: landscape, quality high.

```
[Image 1] is the head reference of a young woman. Use it for her face and her hair colour only; nothing below her neck carries over.

A photoreal head reference plate of the young woman from [Image 1]: one image, a plain pure black background, two panels side by side at the same scale, each a floating head.
LEFT: a three-quarter front view of her head and neck, her face turned three-quarters toward the RIGHT edge of the frame, looking off toward the right side of the frame, a calm, neutral expression.
RIGHT: a straight rear view of her head and neck, showing her hair from directly behind.
In both views her neck fades softly into the black background halfway down its length, and below that there is only black.

Her hair is now worn up: swept back from her face into a smooth, low chignon at the nape of her neck, two loose strands framing her face. From behind, the chignon sits low and centred, the hair above it smooth and sleek. Keep her face exactly as in [Image 1]. Soft studio light with a subtle rim light on her hair; true skin texture.

Exactly two views of one head. No border, edge to edge. No text, no labels, no watermark.
```

### Example 3: a character in a scene (a start frame for video)

Attach [Image 1] = `references/draconia/head.jpg`, [Image 2] = `references/draconia/body.jpg`. In a new chat, put
"Generate this image using my prompt verbatim:" in front. With a room plate, attach it FIRST and say "Keep [Image 1]
exactly as the room and the camera", then number the sheets after it.

```
[Image 1] is the head reference of the woman, for her face and hair only, NOT the angle of her head or its lighting. [Image 2] is her school uniform, for the clothes and her figure only.

A photorealistic cinematic film still, 50mm lens, shallow depth of field: a long stone corridor in an old castle on a cold winter evening. The woman from [Image 1] — her face, her green eyes and her pale platinum-blonde hair in a loose, messy updo — wearing the uniform from [Image 2], stands in the right half of the frame, seen from the waist up, three-quarters toward the camera, her eyes on something down the corridor to the LEFT of the frame. Her face is cool and still, her lips closed. Beyond her, soft, grey stone walls, a flagstone floor and tall arched windows of cold blue-grey light. Real skin texture, fine film grain. She is the only person in the image. No text, no watermark. Make it a wide 16:9 image.
```

## 6. Remastering a video frame

To turn a soft frame from a finished clip into a clean still (a start frame for the next clip, or a plate), grab the
frame, then attach [Image 1] = the frame and [Image 2] = the character's `head.jpg`. Remasters tend to brighten and
add contrast, so the prompt says so. For an empty plate, delete the [Image 2] sentences.

```
[Image 1] is a frame from a video clip. [Image 2] is the head reference of the woman in it, for her face and hair only, NOT the angle of her head or its lighting.

Remaster [Image 1] as a clean, sharp, high-detail film still. Keep EVERYTHING exactly the same: the camera, the framing, every person, face, expression, pose and costume, the room, and above all the same lighting and colour grade: the same exposure, the same shadow depth, the same colours. Do not brighten it, add contrast or regrade it. Only the image quality changes: real skin, hair and fabric texture, crisp edges, no video softness or smearing. Her face and hair exactly as in [Image 2].

Fine film grain. No text, no watermark.
```

One change on top of a remaster is fine ("Change only this: ..."); more than one, do the remaster first and edit the
clean result once.

## 7. Fix table

**Rule:** a reroll fixes a fluke. If the same thing fails twice, change the cause.

| Symptom | Fix that worked |
|---|---|
| ChatGPT changed my prompt | The verbatim line on top; a new chat. |
| An earlier character leaks into the face | A new chat for each character. |
| Takes look nearly identical | A new chat (or reload the page) for each take. |
| Text misspelt | Quality high; the text alone on its own lines; spell it letter by letter; fix one letter with a same-model edit. |
| Head sheet grows a shirt or collar | The floating-head fade wording; drop any image that shows a top. |
| Face drifts across edits | Back to the clean original; repeat the full preserve list. |
| Picture looks over-contrasted and crunchy | Stacked edits. Back to the clean original; one combined edit. |
| Remaster changed the light | "Above all the same lighting and colour grade... Do not brighten it, add contrast or regrade it." |
| Colour differs from the reference | Delete the colour word; the image carries it. |
| Wrong shape | Set the size, or crop to 16:9. |
| Refused | `MODERATION.md`: describe characters instead of naming them. |
