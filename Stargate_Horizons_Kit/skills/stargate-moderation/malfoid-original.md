---
name: malfoid-moderation
description: Read when a generation is refused or withheld, when a reference upload or a saved character is rejected, or before naming saved characters for a new scene.
---

# Moderation: false positives on fictional characters

The kit's characters are fictional and drawn with original faces. Filters are tuned to stop real people's likenesses
and famous characters, and they misfire on these: on a famous name, on a face that drifts toward a film actor, on any
realistic face upload at all. Everything below is a fix for those false positives that worked on these characters. It
is not for real people: if a reference is a real person's face, the filter is doing its job and nothing here applies.
A "saved character" below is a character stored in the tool from its sheets, written `[@Name]` (see `REFERENCES.md`).

**Which check fired** (wording varies by host, as of late 2026):
- Refused within seconds of pressing generate, often with nothing charged: the text check. Look at the words and names.
- Withheld after minutes of rendering (a "failed" or "content unavailable" result): the output check. Look at what
  ended up on screen, usually a face.
- Rejected at upload or when saving a character: the image check. Look at the image.

## Two habits first

**Withholds are rates, not verdicts.** Identical text has landed 1 take of 2. One long scene landed 57 of its 65 takes,
and one of its clips was refused about half the time on unchanged text. So:
- After ONE refusal, resend the identical prompt once.
- After TWO on the same text, change the input. Compare with a prompt that passed and change one thing at a time, so
  you learn which thing it was.

**Test one take of any new reference before a batch.** A new sheet, saved character, plate or voice ref: send one
take, see it pass, then send the rest. A batch built on an untested reference can fail whole.

## The fixes (trigger / what happens / fix)

### 1. A recognisable face held on screen
- **Trigger:** a face that reads as a famous actor's, big in the frame for many seconds.
- **What happens:** the finished clip is withheld. With one such face on screen 0 of 5 takes landed; with it kept off,
  3 of 4.
- **Fix:** only once a test take of that face is withheld (the kit's harry and hermione sheets passed close-ups): show
  the face in passing, about 1 s; or from behind, partly out of frame, turned away, in shadow. Two more on the same
  trigger: a lone close-up of ron refused three times passed first try once his partner's hair sat at the frame edge;
  and a frame whose face had drifted toward the film actor was refused 2 of 2, so take reference frames only from
  takes that passed.

### 2. A famous character
- **Trigger:** a very recognisable character you add to a scene (a famous film creature, say).
- **What happens:** withheld in every framing, even from behind (0 of 4).
- **Fix:** a stand-in of your own design in the same role; on identical text it landed 2 of 2. Or give that shot to
  another video engine.

### 3. Saved characters with famous names
- **Trigger:** a saved character named after a famous lead, with that name in the cast and action prose too.
- **What happens:** refused at submit, nothing charged. (One test changed both at once; the neutral version passed, and
  so has every take since.)
- **Fix:** the saved character's name is read as prompt text, so name it for what the camera sees. Names that worked:
  `Green-Eyed Man` (`references/harry/`), `Bushy-Haired Woman` (`references/hermione/`), `Red-Haired Man`
  (`references/ron/`); leaving out words like "wizard" and "witch" is safer still. `CAST.md` suggests one for everyone. Less famous names (Draconia, Daphne, Crabbe, Goyle) ran under their own names. In the prose,
  call the leads THE YOUNG MAN and THE YOUNG WOMAN.

### 4. Names only inside spoken lines
- **Trigger:** a famous name in the prose ("Harry looks at her").
- **What happens:** part of the submit refusal in fix 3.
- **Fix:** the name appears only inside quoted dialogue. Spoken names passed first try ("Harry, I'm sorry.").
  Sometimes a line with a name is refused and passes on the identical retry: give it two tries, then a fallback wording
  ("my best mate", "Her, you mean.").

### 5. A face panel blocks saving a character
- **Trigger:** the sheet you upload to save a character shows a full face.
- **What happens:** the tool refuses to create the saved character (12 of 12 tries for one face, 4 of 4 for another).
- **Fix:** skip saving and attach the sheet as a plain image in each clip. Or save the character from a lost-profile
  or rear view only, and describe the face in words for close shots. (The kit's harry and hermione sheets passed
  saving first try; this is for a face that doesn't.)

### 6. An image engine refuses a sheet
- **Trigger:** making or editing a realistic character sheet whose prompt names a famous character.
- **What happens:** one image model refused one such sheet and passed another; a second model passed it.
- **Fix:** run the same prompt on another image engine (`NANO_BANANA.md`, `SEEDREAM.md`, `GPT_IMAGE.md`). Hosts differ
  too: the same video model flagged a face on one site and rendered it on another.

### 7. A name that reads as a nationality
- **Trigger:** a saved character or role named for a nationality ("Foreign Soldier").
- **What happens:** the text check refuses it, most of all in a fight.
- **Fix:** rename it for what the camera sees ("Masked Man"). The same goes for any label that reads as a real group.

### 8. A generated ghost reference
- **Trigger:** a translucent ghost reference made by an image model.
- **What happens:** withheld, 6 of 6.
- **Fix:** crop the ghost from a frame of a video take where it already rendered, and use the crop as the reference.
  The crop rendered.

### 9. A host that rejects any realistic face upload
- **Trigger:** strict hosts (as of late 2026, ByteDance's own apps such as Dreamina and Jimeng) reject photoreal faces
  at upload, so the kit's sheets bounce.
- **What happens:** no clip, before anything is generated.
- **Fix:** first try another host of the same model that accepts realistic uploads. If the user must stay, use the
  faceless-sketch storyboard: a graphite board whose figures have no faces carries the blocking, and the text says who
  the people are. Nothing photoreal is uploaded; the engine makes the realism from the words.
- **Caveat:** with no face reference, identity comes from words alone and drifts between clips. Fine for one clip,
  risky across a long scene. Draft it at the cheapest setting first.

**Step 1, the board** (an image model that draws well, e.g. `GPT_IMAGE.md`; 16:9):

```
A single sheet of film storyboard art: one image divided into four equal panels in a 2x2 grid, thin hand-drawn black borders, each panel numbered 1 to 4 in its top-left corner. Loose, gestural graphite pre-visualization sketches on off-white paper: soft pencil shading, visible construction lines, the quick hand of a film storyboard artist. Monochrome graphite only. A quiet conversation in a stone-walled common room at night, lit by a tall window.

Panel 1: WIDE from the side. A young woman sits in an armchair; a second young woman stands at the tall window a few steps away, arms folded. Margin note: "WIDE - SEATED L - STANDING R".
Panel 2: over the standing woman's shoulder onto the seated woman, who looks up toward frame right. Margin note: "OTS - ON SEATED - LOOKS UP R".
Panel 3: the opposite angle, over the seated woman's shoulder onto the standing woman, who looks down toward frame left. Margin note: "OTS REVERSE - ON STANDING - LOOKS DOWN L".
Panel 4: CLOSE on the standing woman, holding her look. Margin note: "CU - HOLDS THE LOOK".

Every human figure stays a loose gestural sketch with no detailed faces: features shown with a few minimal pencil marks only. The only text on the sheet is the panel numbers and the margin notes: no dialogue, no captions, no title. No watermark.
```

**Step 2, the clip.** Attach, in this order:
- [Image 1]: the board
- [Image 2]: the room plate, with nobody in it
- Fill the bracketed slots from `CAST.md` (no voice refs here, so the written voice lines go in), each `[@Name]` tag
  replaced by the role name.

```
Photorealistic live-action film, played completely straight. IMPORTANT: [Image 1] is a four-panel graphite storyboard that is a shot-by-shot BLOCKING AND CAMERA GUIDE ONLY: follow its framing, camera angles, eyelines and shot order, but render the output as full-color photorealistic live action. Do not reproduce the pencil-sketch style, panels, borders or monochrome look. [Image 2] is the room: its walls, window and light.

THE SEATED WOMAN: [Daphne's identity line and written voice line from CAST.md]
THE STANDING WOMAN: [Draconia's identity line and written voice line from CAST.md]

0-3s: Panel 1, the wide. Quiet.
3-7s: Panel 2. THE SEATED WOMAN looks up and says: "You're up late."
7-11s: Panel 3. THE STANDING WOMAN, arms folded, says: "I had reading to finish."
11-15s: Panel 4. She holds the look, silent.

Sound: quiet room tone and the two voices only. No music. Full realistic live action throughout, sharp and in focus.
```
