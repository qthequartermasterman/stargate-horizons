---
name: malfoid-seedream
description: Read when the user makes Malfoid stills, outfit or reference sheets, or a one-object removal with ByteDance Seedream (5.x or 4.5) on Dreamina/CapCut, Jimeng, fal, Civitai, Magnific, Freepik or any other host.
---

# Seedream: Malfoid stills, sheets and removals

Seedream (ByteDance) made many of the kit's outfit sheets (the ball sheets, the shirt-and-tie sheets) and most of the
stills in the Malfoid Crossover Kit (a separate free kit). Use it for three jobs:

1. **Character stills** from the kit's sheets, live action or drawn.
2. **Clean reference sheets:** a character in a new outfit, or a sheet of background extras. It holds the three-panel
   layout, the black background and the face steadily.
3. **Deleting a stubborn object.** Another model, asked to remove one scarf end, added a second one three times; a
   short Seedream delete edit removed it on the first try.

**Its weak spot:** it can refuse, or fail silently (no image, no reason), when a character's combined look reads as a
famous one (round glasses + messy black hair + a forehead scar did it twice). Reroll once, then make that image on
another model (`GPT_IMAGE.md`, `NANO_BANANA.md`). More in `MODERATION.md`.

## Ask first (once per user)
- **Host and version.** Seedream 5.5 / 5.0 (some hosts sell "5 Pro" and "5 Lite") or 4.5. As of late 2026 it is on
  Dreamina and CapCut, Jimeng, fal, Civitai, Magnific, Freepik, OpenArt and others; names and menus change, so check.
  ByteDance's own apps (Dreamina, Jimeng) have rejected realistic face uploads, the kit's sheets included; if the
  user's host does, try another host of the same model (`MODERATION.md`).
- **References:** how many images per gen (many hosts take 10 or more) and how a prompt points at one: by order
  ("Image 1"), by tag (`@image1`), or not at all. Rewrite every `[Image N]` into that.
- **Options:** aspect ratios and resolutions; an edit mode (one image in, one change out); a negative-prompt field.

**Settings:** 16:9 for stills and sheets, the highest resolution offered (4K where there is one). If the host shows a
guidance (CFG) slider, 5.5 to 7; most web UIs hide it.

## The identity line
Every character prompt binds the person to her head reference first, then adds what is new:

`The woman from [Image 1] — her face, her green eyes and her pale platinum-blonde hair in a loose, messy updo — wearing ...`

- The words between the dashes are the character's identity line from `CAST.md`, pasted exactly. Changing them is the
  fastest way to lose the likeness. For a man: "The man from [Image 1] — ... —".
- Extras go AFTER the line, never inside it ("... messy updo, a smear of soot on one cheek").
- Hair drifting? Add "exactly as in [Image 1]" after the hair.
- Drawn look: write "drawn in that style and still clearly her" right before the first dash.
- Two of her, or her black background in the scene: add "She is the only person in the image.", describe the setting
  more fully, or switch to `head_front.jpg`.

## Reference order for a still
1. **`[Image 1]` = the head:** `references/<name>/head.jpg`. Use `head_front.jpg` on tools that copy the whole picture
   or take one identity image; `anime_head.jpg` for a drawn look where it exists; `yule_ball_head.jpg` with the ball
   gown where it exists.
2. **`[Image 2]` = the outfit:** `body.jpg` for the school uniform, or an outfit sheet (`casual.jpg`, `yule_ball.jpg`,
   `quidditch.jpg`...). Itemise the outfit in words too; words and picture reinforce each other. If the sheet is there
   only for her figure, add "(nothing of the school uniform in [Image 2] carries over)".
3. **Then the rest, one job each, said in the prompt:** a room still ("[Image 3] is the room only"), a style screencap,
   a prop.

Two images per character is the proven count; each extra image dilutes the others. A second character's head and sheet
come next, with "two different women, each with her own face and hair". `REFERENCES.md` lists every file.

## Style frames
Seedream weighs early words most. For plain live action, the binding goes first and a camera line closes the prompt
(Example 1). For any other look, open with one style sentence, then the binding.

| Look | Style frame |
|---|---|
| Live action, the school world | Close with: "A medium shot from the waist up, at her eye level, shallow depth of field, [the light], film grain." No lens or camera brand names. |
| Live action, another world | Open with: "A photorealistic cinematic still from a [genre, era, setting] film, shot on 35mm film: [grade and light], a shallow depth of field and fine film grain." |
| Anime | Open with: "A frame from a [era] Japanese anime series, in the exact art style of [Image 3]: [3 to 5 concrete traits: line weight, shading, palette, eyes, backgrounds]." Close with: "Rendered throughout in clean hand-drawn cel animation, painterly, not photoreal." With no screencap, the anime sheets are the style: "in the exact drawing style of [Image 1]". |
| Cartoon or stylised game | Open with: "A frame from a [era, kind of] animated series, in the exact art style of [Image 3]: [outlines, flat colour, shapes, eyes]." |
| Cover or poster | Open with: "A [kind of] cover in the exact style and layout of [Image 3]: ..." Every piece of text in "double quotes", then "No other text." |

The style screencap goes after the character's images. A screencap of a lower-profile character from that franchise
passes more often than one of its famous lead.

## Writing rules that held
- **Plain sentences, not tag lists.** Stills of about 100 to 140 words held well. Sheet prompts run longer and are fine,
  because they are lists. Edits stay short.
- **Say each thing once, positively.** One short exclusion for what the style would add is fine ("No text.").
- **An ordinary, absorbed moment reads as real:** reading, waiting, listening; eyes off the camera; one natural light
  with a reason to be there; the background "softly out of focus".
- **Simple hands:** empty, resting, or out of frame. Hands juggling two things break.
- **Write "pale pink", not "blush":** blush words redden faces.
- **Describe roles, not famous names.**

## Clean sheets
The layout and the head-sheet standard are in `REFERENCES.md`. On Seedream an outfit sheet is a FRESH gen from two
images, never an edit of an edit:
- `[Image 1]` = `body.jpg` (layout, poses, scale, black background, her figure).
- `[Image 2]` = `head.jpg`, or a new head sheet made first if the hairstyle changes.
- Name the three panels, itemise the outfit "identical in all three panels", end with "No text, no labels, no
  watermark." Example 2 is complete.
- No body sheet for this character? Any sheet can be `[Image 1]` "for the layout only; take nothing of that person".
- One small change to a finished sheet (a recolour) is fine as a single edit of the clean sheet.

## Deleting a stubborn object (edit mode)
Attach the image as the only reference. The template, filled in, is the whole prompt:

```
Edit [Image 1]. In the [panel or area], delete the [object, exactly: its colour and which side, "the viewer's left"]. In its place show [what is behind it]. Keep [the parts that must stay] and everything else exactly the same.
```

- Name exactly what goes, what shows in its place, and what stays.
- It works on another model's image (that is the point), but check that the face and the rest came through unchanged.
- If it fails, rerun from the original, not on top of the failed edit. Edits stacked on edits go "deep-fried":
  crunchy texture, drifting colour.

## Fix table
A reroll fixes a fluke. The same failure twice needs its cause changed.

| Symptom | Fix |
|---|---|
| No image, or a vague error | Reroll once; take famous names out; then another model (`MODERATION.md`). |
| Two of her, or a black background | `head_front.jpg`; "She is the only person in the image."; describe the setting more. |
| The school uniform leaks into a new outfit | "(nothing of the school uniform in [Image 2] carries over)" plus the outfit itemised; or attach the outfit sheet instead of `body.jpg`. |
| Hair drifts toward a role's hair | "exactly as in [Image 1]" after the hair; drop extra images; the anime head for drawn looks. |
| Face drifts toward a costume picture's face | Grey out the face on the costume picture (realistic pictures only). |
| Looks posed or staged | An ordinary, absorbed activity; eyes off the camera; one motivated light. |
| Bad hands, again | Empty or hidden hands; nothing held. |
| A prop is invented or wrong | A clearer, larger picture of the exact prop ("every part as shown"); or drop the prop. |
| One wrong letter in a text | Edit mode, same model: "Keep everything exactly the same. Correct only the text so it reads exactly ..." |
| An object won't go away on another model | The delete edit above, on Seedream. |
| An edited image looks crunchy | Start again from the clean original, one change per edit. |
| Faces too red | Remove "blush" and similar words. |

## Example 1: a live-action still (Draconia in uniform)
- Attach [Image 1]: `references/draconia/head.jpg`
- Attach [Image 2]: `references/draconia/body.jpg`
- Settings: 16:9, highest resolution

```
The woman from [Image 1] — her face, her green eyes and her pale platinum-blonde hair in a loose, messy updo — wearing the school uniform from [Image 2]: a long black hooded robe worn open, a dark V-neck jumper with green-and-silver trim, a white shirt with a green-and-silver striped tie, a grey pleated skirt and black tights. She sits at a long oak table in an old stone library at night, reading a heavy open book, both hands resting flat on its pages, the faintest frown of concentration. The only light is a brass reading lamp beside her, warm on one side of her face; the tall shelves behind her fall softly out of focus into shadow. A medium shot from the waist up, at her eye level, shallow depth of field, film grain. No text.
```

## Example 2: a fresh outfit sheet (Sally-Anne, winter clothes)
- Attach [Image 1]: `references/sally-anne/body.jpg`
- Attach [Image 2]: `references/sally-anne/head.jpg`
- Settings: 16:9, highest resolution (4K where offered)

```
[Image 1] is her character reference sheet: three photoreal views on a black background. Keep its three panels and their layout, the poses, the scale, the black background and the soft studio light. [Image 2] is her head reference. The sheet shows the woman from [Image 2] — her face, her hazel eyes and her caramel honey-brown hair in a thick braid over one shoulder — with her figure as in [Image 1]. Change only her clothes; nothing of the school uniform in [Image 1] carries over.

HER WINTER OUTFIT, identical in all three panels: a knee-length camel wool duffle coat with wooden toggles, worn open; a cream cable-knit roll-neck jumper; dark brown corduroy trousers; brown leather lace-up ankle boots.

LEFT, the headless view: full length, three-quarter front, the outfit on an invisible woman with no head and no neck; the roll-neck stands around an empty opening. Arms relaxed at her sides, hands empty.
MIDDLE, the rear view: full length from straight behind, with her head and her braid.
RIGHT, the close-up: her head and shoulders, cropped at the chest, her face turned three-quarters toward the left edge of the frame, a warm, easy smile, lips closed.

Lit like a fashion lookbook: diffused key light, a subtle rim light, the real texture of wool and knit, crisp focus. The two full-body figures are the same scale with their feet level. No text, no labels, no watermark.
```
