---
name: malfoid-any-video-tool
description: Read when the user makes Malfoid video on a tool this kit has no guide for (Kling, Veo, Runway, Hailuo, Wan, LTX or another) - the principles that carried across engines, how to map the kit's placeholders, and what to ask about the tool.
---

# Malfoid video on any other tool

The published clips came from Vidu (`VIDU.md`) and Seedance 2.0 (`SEEDANCE.md`). If the user's tool is one of those, or
a host running one of them, use that guide. Otherwise use this page. The kit has no tested facts for other tools; what
follows is what held on every engine tried, so treat the first take on a new tool as a test.

## 1. Ask about the tool

Two or three at a time, then stop:

1. **Which tool and site, and which mode?** Text-to-video, image-to-video (the image is frame one), reference-to-video
   (images guide the look; the tool composes new frames), start and end frames?
2. **Images:** how many per gen? How does a prompt point at one (by order, a tag such as `@image1`, a name, not at all)?
3. **Saved characters:** can it save a character from images and call it by name?
4. **Audio:** does it make sound and speech itself? Does it take audio files as voice references?
5. **Limits:** longest clip, aspect ratios, resolution, prompt length, a prompt-rewrite switch (turn it off).

Then, per gen: the attach list in order, one per line; the settings; the prompt alone in a code block.

## 2. Map the placeholders

| kit placeholder | tool has it | tool lacks it |
|---|---|---|
| `[@Draconia]` (saved character) | build it from `references/<name>/body.jpg` (main) + `head.jpg` (`REFERENCES.md`) | attach the scene still first (if any), then `head.jpg` + `body.jpg`; write "The woman from [Image N]" (her head sheet's number) in place of the tag |
| `[Image 1]` ... | the tool's own tag or order words | describe the content in words |
| `[Audio 1]` ... | attach the `voices/` file | drop it; add the written voice line from `CAST.md` |
| one image slot only | - | reference mode: `head_front.jpg`; image-to-video: a still of the shot with her in it |

On video, the scene still goes first when there is one: the first image pulls hardest and a sheet makes a poor opening
frame.

## 3. The principles that carried across engines

- **Identity from the sheets, not adjectives.** Head sheet + body sheet, or a saved character built from them. In the
  prompt, one cast line per person from `CAST.md`, copied exactly; more description fights the picture.
- **Cast only who the camera sees,** and give every listener a gaze and a state, or they turn to the speaker.
- **Real names only inside spoken lines.** Write THE YOUNG MAN or THE YOUNG WOMAN elsewhere if a tool refuses names
  (`MODERATION.md`).
- **Say each image's job.** "for that only: every camera here is a new, closer angle" to fight a still; "is the shot" to
  reproduce it as frame one.
- **Timed beats.** `SHOT 1 (0-2s): <framing>` with beats of 0.5-2 s, one tell or one spoken phrase each, `HARD CUT.`
  between shots. Weaker tools: one shot per gen, cut in the editor.
- **One mover per shot,** moving toward or away from the camera. Screen sides in capitals: LEFT, RIGHT.
- **State that must hold gets said twice:** once at the top (a `CRITICAL:` line in capitals) and again in the beat.
- **Lines in double quotes, nothing else in double quotes.** Pronunciation hints outside the quotes: "She pronounces
  Draconia as dra-KOH-nee-uh." Hints are engine-specific; on some tools only a respelling inside the line works. Test
  a new name in one short clip first.
- **Positive, small wording:** say what is there; "very slightly", "a fraction"; no "blush" (it paints faces red);
  no hand business with small props. `ACTING.md` has the wording per feeling.
- **The audio line** names the real sounds, then:
  `NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.`
  Close with `No captions, subtitles, on-screen text or watermark.`
- **Voice refs, if supported:** one speaker gets only her own ref. Two speakers get both, each line on an
  over-the-shoulder single where only the speaker's face shows. Use the short refs in `voices/`; no refs on a silent clip.
- **No voice refs:** the written voice line from `CAST.md`. Accept small voice drift between clips, or lay one
  take's audio under another's picture in the editor.
- **No sound at all:** every published voice is the video engine's own speech. Use a silent tool for shots where
  `Nobody speaks.` (reactions, walks, b-roll), and make the dialogue shots on a tool that speaks.
- **Image-to-video rules:** everything that must stay the same is in the still; change one thing; never ask for less than
  the still shows; one locked-off camera, no edit words.
- **Two takes per prompt** before judging it. A refusal: resend once unchanged, then change one word at a time
  (`MODERATION.md`).

## 4. Skeleton: one image, no audio

For a tool that takes a single image and no audio, and treats it as frame one. Make the still first (`NANO_BANANA.md`, `SEEDREAM.md`
or `GPT_IMAGE.md` Example 3), with the character in it from her sheets. Fill the angle brackets. Her line is her `CAST.md` cast line
without its opening `[@Name], `, then her written voice line with the name made "HER" ("DAPHNE'S VOICE" becomes "HER
VOICE"; for a man, THE YOUNG MAN and "HIS VOICE"). Delete the "pronounces" line if no name in the line needs it.

Attach:
- `[Image 1]`: the user's still of the shot, the character already in place

Settings: image-to-video, 16:9, 5-10 s, two takes.

```
Live-action film footage: <the place, the time of day>. Real-time, no slow motion. ONE CONTINUOUS SHOT.

[Image 1] is the shot, and the clip opens exactly on it: <what the still shows: framing, who is where, where she looks, what is behind her>.
THE YOUNG WOMAN is the woman in [Image 1], <her cast line and voice line, adapted as above>.
She pronounces <name> as <respelling>.
CRITICAL: ONE CONTINUOUS SHOT: THE CAMERA IS LOCKED OFF AND HOLDS STILL, AND SHE STAYS FRAMED EXACTLY AS IN [Image 1] FROM START TO END.
CRITICAL: SHE IS THE ONLY ONE WHO SPEAKS.
CRITICAL: THE BRIGHTNESS AND COLOUR OF [Image 1] HOLD FROM THE FIRST FRAME TO THE LAST.

(0-1s) Exactly [Image 1]: <one small tell>, her lips closed.
(1-3s) She says, <a short cue>: "<the line>"
(3-4s) Her lips close; <the feeling, small>.
(4-5s) She holds, her eyes <where>. END.

All motion natural and weighty.

Audio: her voice, clear in <the place>; <one or two real sounds>. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```

If the single image is a **reference** rather than frame one, attach `references/<name>/head_front.jpg` and change four
lines, or the tool will copy a head on black:
- replace the "[Image 1] is the shot..." sentence with `THE PLACE: <where she is, what is behind her, the light>.` and
  a framing line, such as `THE SHOT: a CLOSE-UP on her, 85mm, the camera parked; she looks toward frame RIGHT.`;
- the first CRITICAL becomes `CRITICAL: ONE CONTINUOUS SHOT: THE CAMERA IS LOCKED OFF AND HOLDS STILL ON HER FROM START TO END.`;
- delete the BRIGHTNESS CRITICAL;
- the first beat starts `(0-1s) <one small tell>`, without "Exactly [Image 1]:".

Keep "THE YOUNG WOMAN is the woman in [Image 1], ..." as it is. For a silent clip, replace the spoken beat with a tell,
delete the voice line and the "only one who speaks" CRITICAL, and add `Nobody speaks.`

A full Vidu version of this shape, with a real line, is the image-to-video example in `VIDU.md`.
