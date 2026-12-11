---
name: malfoid-vidu
description: Read when the user makes Malfoid video clips on Vidu by hand, either reference-to-video with saved characters (the Omni / Q3-style multi-reference mode, the main engine) or image-to-video from a still (Q4-style) for reaction close-ups and line fixes.
---

# Making Malfoid clips on Vidu

Most published Malfoid clips came from Vidu's **reference-to-video** mode (saved characters, a scene still or two, short
voice refs, timed shots); a smaller set came from **image-to-video**, where one still is frame one. As of late 2026 Vidu
called the reference model **Omni** (Q3 generation, pro tier) and the image-to-video model **Q4**; names move, so check
the user's screen. Much of the prompt craft in `SEEDANCE.md` also works here; platform facts don't carry across tools.

Read with: `CAST.md` (identity and voice lines), `ACTING.md` (wording per feeling), `SCENES.md` (one room across clips,
chunking), `REFERENCES.md`, `MODERATION.md`.

## 1. Ask first

Two or three at a time:

1. **Which screen and model?** Reference-to-video (several images, saved characters) or image-to-video (one still)?
2. **Saved characters?** Can they save one (Vidu has called these subjects or elements) and call it with `@`?
3. **Audio?** Does the reference screen take audio files? How many, how long in total?
4. **Limits:** duration, aspect ratios, resolution, references per gen, prompt length. A "prompt enhance" switch?
5. **Scene stills:** do they have a still of the place (and of the shot, for a first frame)? If not, make them first with
   `NANO_BANANA.md` or `SEEDREAM.md`; `SCENES.md` says which a scene needs.

Then, per gen, hand over: the attach list in order, one per line; the settings; the prompt in its own code block, with
`[@Name]`, `[Image 1]` and `[Audio 1]` rewritten into the user's syntax (`START_HERE.md`). On a fix, give the whole
prompt again, never a fragment.

## 2. Which mode for which shot

- **Reference-to-video** (the main mode): dialogue, two or more people, several shots in one gen, voice refs.
- **Image-to-video** (section 12): a reaction close-up or b-roll from a still you like, or re-reading one mispronounced
  line from a frame of the take. If it drifts off the face, go back to a reference-to-video oner (section 6).

## 3. Build the saved characters (once per character, per outfit)

1. **Images:** `references/<name>/body.jpg` as the main image, plus `references/<name>/head.jpg`, as JPEG (big PNGs have
   timed out at upload). Each outfit is its own saved character (`yule_ball.jpg` with `yule_ball_head.jpg`; `casual.jpg`,
   `winter.jpg` and the rest with `head.jpg`). Anime gets its own from `anime_body.jpg` + `anime_head.jpg`; never mix
   anime and realistic in one gen.
2. **Style:** realistic (or anime) if the screen asks.
3. **Name:** the character's name, or a neutral one ("Green-Eyed Man", "Bushy-Haired Woman"; `CAST.md` has one for each) for a face that gets
   refused (`MODERATION.md`). Check the spelling: saved names have not been editable.
4. **Description**, if there is a field: the look read off the sheets (hair, eyes, clothes); no age, franchise or house
   names. It costs the prompt nothing.
5. **Test it:** one short take before a batch.

In the prompt she then gets her cast line from `CAST.md` and nothing more about her looks: extra adjectives fight the
reference.

## 4. The prompt shape (reference-to-video)

The published prompts run in this order:

1. **The look line**, then the counts and the language:
   `Live-action film footage: an old castle library, on a winter night. Real-time, no slow motion. 3 SHOTS, 2 HARD CUTS. Everyone speaks English.`
   For a grave scene: `Photorealistic live-action film footage, a prestige drama played completely straight: <place>.`
   The plain form suits playful scenes. Anime adds `Motion is crisp and snappy: each figure hits a pose hard and holds a beat.`
2. **The cast:** each cast line from `CAST.md`, copied exactly, one per line, with the scene's mood after a colon or in
   the next sentence (`ACTING.md`). Cast only who the camera sees.
3. **CRITICAL lines**, all caps, one per thing that must hold all clip: who is alone, who stays seated, that every quoted
   line is spoken in order by the one named for it, hands, what is behind each person. A state stated once reverts; hold
   it here and repeat it in the beats where it matters.
4. **THE PLACE**, from where the characters are: who is LEFT and RIGHT, who faces whom, where each looks, the light. Then
   a line per person with a gaze and a state, ending "her lips closed whenever she isn't speaking".
5. **Image-role lines:** one sentence per image saying its job (section 7).
6. **Voices:** refs attached, nothing; no refs, the written voice line from `CAST.md` after each cast line; no speech,
   `Nobody speaks.` and a CRITICAL that everyone's lips stay closed.
7. **Timed shots and beats** (section 5), `HARD CUT.` between shots, `END.` on the last beat.
8. `All motion natural and weighty.`
9. **The audio line**: the sounds of the place, then the no-music stack, word for word:
   `Audio: their two voices, clear in the quiet library; the faint hush of the room. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.`
10. `No captions, subtitles, on-screen text or watermark.`

Stay under about 4,000 characters (the cap was 4,096 as of late 2026; some screens allow less).

## 5. Shots, beats and timing

- **The form:** `SHOT 1 (0-2.2s): <framing>, <lens>, the camera parked, <whose shoulder>; behind <her>, <what is there>. <where she looks>.`
  then timed beats, `(0-0.4s) ...`.
- **Each shot gets its own named camera.** Parked cameras and hard cuts; close-ups and inserts hold quality better than
  medium shots.
- **Beats of 0.5-2 s,** one tell or one spoken phrase each. A line gets its own beat, opened by a short cue ending in a
  colon (`[@Daphne], a lazy hum through her smile:`), then `Her lips close; the faint smile stays.`
- **Time it honestly.** A look and two short lines take about 5 s; keep speech to 10-12 s of a 15 s clip. Fill the clip
  when the beats fit, and leave a second after the last line for the edit.
- **Cuts:** one is very reliable, two are fine, more risk faces drifting. Drift's first fix is fewer shots.
- **Screen sides** in capitals ("toward frame LEFT"); a reverse angle flips them, so say so.
- **One mover per shot,** only toward or away from the camera, against fixed landmarks. "Her right" and left/right walks
  failed with three people in frame.
- **Every listener in frame gets a gaze and a state,** or they turn to the speaker.
- **An off-screen line lands on whichever mouth is on screen:** show the speaker, or no mouth at all.
- **Written text never goes in double quotes:** Vidu speaks anything quoted. Write "it reads, in ink:".

## 6. One-take oners

`ONE CONTINUOUS SHOT.` in the look line; "the camera", singular, one behaviour all take; a CRITICAL that the camera stays
on her; no edit words (punch-in, insert, cutaway, "every camera here"), which invite a cut. The oner is also the fallback
when image-to-video drifts off a face: same saved characters and still, one shot.

## 7. Fight the frame, or reproduce it

Every image has a job. Say which.

- **Fight it (the default).** The image gives place, look and light; every camera is new:
  `THE PLACE: [Image 1] is where they are, how they look and the light, for that only: every camera here is a new, closer angle.`
  Then write no beat that matches the image's composition: a shot whose beat matches it copies its framing, shot by
  shot. Crop unwanted objects out rather than naming them, and place the camera so the unwanted framing is impossible.
- **Background plates** keep reverse angles in one room:
  `[Image 2] is what is behind [@Lisa], seen from [@Daphne]'s side; [Image 3] is what is behind [@Daphne], seen from [@Lisa]'s side.`
- **Narrow jobs:** `[Image 2] is only for how he lounges and how he holds the map.`
- **Reproduce it, on purpose,** when a first frame must be exact: `THE PLACE: [Image 1] is the shot.` or `SHOT 1 is framed
  exactly like [Image 1].`, with beat one matching it. Use it to continue from the previous clip's last frame (that frame
  goes in with the look still, look still first) or for a cut that must match.
- **Order:** plain scene still first, sheets after; the first image pulls hardest.
- **The image sets the mood:** a sad close-up as first image made a voice come out flatter and deeper.
- **Calm stills:** dust or debris caught mid-air can make the clip stall on it.

## 8. Voices

- **With a voice ref attached, leave out the written voice line** ("DAPHNE'S VOICE: ...") and keep every acting word.
  With no ref, it goes in after her cast line.
- **Don't describe the refs in the prompt.** Attach them under the character's name (the `voices/` files already are)
  and write as if there were no audio: language in the look line, lines in quotes.
- **One speaker: attach ONLY her ref.** A second ref along blended the voices.
- **Two speakers: both refs,** each line on a shot where only the speaker's face shows (over-the-shoulder singles,
  example 1). In a two-shot they blended.
- **Short single-read refs, about 3 s** (the `voices/` files). A long or multi-line ref swamps the partner and fills
  silent seconds with its own words. `Pansy_voice_EN_solo.wav` is longer, for when she speaks alone;
  `Daphne_voice_EN_tearful.wav` is for crying.
- **A silent clip gets no refs,** or someone starts talking.
- **Delivery cues:** mild ones work ("dry", "lightly", "Delighted, she says:"). Strong ones just before a line (quiet,
  whisper, murmur, trembling, shaky) bend the voice; write a plain "She says:" and keep the feeling physical. A whisper
  the scene needs is fine. A question: "asks, pleasantly, her voice lifting at the end:".
- **No audio slot?** The written voice line from `CAST.md`. Many published clips used only that. Small drift between
  clips is normal.
- **Total audio** was capped at about 15 s per gen as of late 2026.

**Pronunciation hints go OUTSIDE the quotes,** as their own sentence: `[@Daphne] pronounces Draconia as dra-KOH-nee-uh.`
Known: Draconia dra-KOH-nee-uh; Malfoy MAL-foy, rhyming with boy; Lisa LEE-suh; Durmstrang DERM-strang. An invented
word: `[@Red-Haired Man] says Skroot as one short word that rhymes with root.` Fleur came out "floor" (no tested hint). If a hint
fails, re-run that shot on image-to-video (section 12).

## 9. Settings that worked (as of late 2026; check the screen)

- Reference-to-video, 16:9, 1080p (720p fine). 15 s at most; inserts and short exchanges 6-12 s.
- Prompt enhance or auto-rewrite OFF if there is a switch: it rewrites the timed beats.
- About 7 references per gen (saved characters and images share the count).
- Two takes per prompt, and judge neither alone: takes vary a lot, dialogue audio most of all.

## 10. Example 1: two speakers, both voice refs, fighting the frame

A published three-shot exchange at a library table. Attach, in this order:
- `[@Daphne]`: saved character from `references/daphne/body.jpg` + `references/daphne/head.jpg`
- `[@Lisa]`: saved character from `references/lisa/body.jpg` + `references/lisa/head.jpg`
- `[Image 1]`: the user's still of the two at the table, Daphne seated at the left, Lisa at the right, a night library
- `[Image 2]`: the user's still of the bookcases behind Lisa's seat, seen from Daphne's side, no people
- `[Image 3]`: the user's still of the room behind Daphne's seat (a free-standing bookcase, empty reading tables), no people
- `[Audio 1]`: `voices/Daphne_voice_EN.wav`
- `[Audio 2]`: `voices/Lisa_voice_EN.wav`

Settings: reference-to-video, 16:9, 6 s, two takes. With only the first still, delete the sentences about `[Image 2]`
and `[Image 3]` and the CRITICAL about what is behind each, and describe each background in words.

```
Live-action film footage: an old castle library, on a winter night. Real-time, no slow motion. 3 SHOTS, 2 HARD CUTS. Everyone speaks English.

[@Daphne], a woman with long, straight golden-blonde hair: she plays it cool.
[@Lisa], a woman with a messy jet-black pixie cut and light freckles: unhurried and hard to impress.
CRITICAL: THESE TWO ARE ALONE AT THE TABLE; BOTH STAY SEATED THE WHOLE TIME, LOOKING AT EACH OTHER.
CRITICAL: EVERY QUOTED LINE IS SPOKEN, IN ORDER, WORD FOR WORD, EACH BY THE ONE NAMED FOR IT; THE OTHER'S LIPS STAY CLOSED; AFTER THE LAST LINE, BOTH STAY SILENT TO THE END.
CRITICAL: [@Daphne] KEEPS HER FAINT, LAZY SMILE AND HER HANDS TOGETHER IN HER LAP; [@Lisa]'S HANDS STAY FLAT ON THE TABLE; THE TABLE IS BARE.
CRITICAL: BEHIND [@Daphne] IS EXACTLY [Image 3]'S VIEW, THE FREE-STANDING BOOKCASE AND THE EMPTY READING TABLES; BEHIND [@Lisa] IS EXACTLY [Image 2]'S VIEW, THE BOOKCASES PACKED WITH OLD BOOKS; EVERY LAMP STAYS OUT OF FRAME.

THE PLACE: [Image 1] is where they are, how they look and the light, for that only: every camera here is a new, closer angle. [@Lisa]'s table at the back of the library at night: [@Daphne] sits at the LEFT, [@Lisa] at the RIGHT, facing each other across the bare table; [@Lisa] looks LEFT, [@Daphne] looks RIGHT. [Image 2] is what is behind [@Lisa], seen from [@Daphne]'s side; [Image 3] is what is behind [@Daphne], seen from [@Lisa]'s side. The light: warm lamplight from out of frame, and the cold blue of the night.
[@Daphne] sits across the table from [@Lisa], playing it cool: her hands resting together in her lap, her head turned toward [@Lisa], watching her with lazy amusement, her lips closed whenever she isn't speaking.
[@Lisa] sits across the table at the RIGHT, annoyed, leaning forward with both hands flat on the table, her eyes on [@Daphne]; her lips closed whenever she isn't speaking.

SHOT 1 (0-2.2s): a CLOSE-UP on [@Lisa], 85mm, shallow focus, the camera parked, over [@Daphne]'s shoulder, her golden hair a soft blur at the LEFT edge of the frame; behind [@Lisa], soft, exactly [Image 2]'s view: a wall of dark bookcases packed with old leather books right behind her, a narrow dark gap at its left, and at the RIGHT edge a stone wall in the cold blue light of the night windows. She looks toward the LEFT, her eyes on [@Daphne].
(0-0.4s) Leaning forward on her hands on the table, [@Lisa] glares at [@Daphne].
(0.4-2.2s) [@Lisa], dry, said like a statement: "You're unbelievable, you know that?"
HARD CUT.
SHOT 2 (2.2-3.4s): a CLOSE-UP on [@Daphne], 85mm, shallow focus, the camera parked, over [@Lisa]'s shoulder, her black hair a soft blur at the RIGHT edge of the frame; behind [@Daphne], soft, exactly [Image 3]'s view: a tall, dark free-standing bookcase just behind her; to its left, rows of empty reading tables and chairs going back to a far wall of bookcases; to its right, more empty tables and the tall pointed archway of the far door, pale. She looks toward the RIGHT, her eyes on [@Lisa].
(2.2-2.6s) Her faint, lazy smile, [@Daphne] looks at [@Lisa], only half listening.
(2.6-3.4s) [@Daphne], a lazy hum through her smile: "Mm."
HARD CUT.
SHOT 3 (3.4-6s): the CLOSE-UP on [@Lisa] again, over [@Daphne]'s shoulder, the same view of [Image 2] behind her; she looks toward the LEFT.
(3.4-3.8s) [@Lisa] leans in a little more, annoyed.
(3.8-5.4s) [@Lisa], flat and pointed: "She had her wand in your neck."
(5.4-6s) Her lips close; she keeps glaring at [@Daphne], toward frame LEFT. END.

All motion natural and weighty.

Audio: their two voices, clear in the quiet library; the faint hush of the room. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```

The cast lines lose their voice sentence (refs attached); each line sits on the speaker's own single.

## 11. Example 2: one speaker, a oner, reproducing the frame

A published held moment: she opens her eyes, turns her head, gives one order. Attach, in this order:
- `[@Draconia]`: saved character from `references/draconia/body.jpg` + `references/draconia/head.jpg`
- `[Image 1]`: the user's first-frame still: Draconia standing at the left in front of a carved stone fireplace, seen
  from the waist up, firelight from the right, a young man's head and shoulder from behind, soft and dark, in the
  right foreground
- `[Audio 1]`: `voices/Draconia_voice_EN.wav`

Settings: reference-to-video, 16:9, 9 s, two takes.

```
Photorealistic live-action film footage, a prestige drama played completely straight: a vaulted stone common room deep under a lake, in the evening. Real-time, no slow motion. ONE CONTINUOUS SHOT. Everyone speaks English.

[@Draconia], a woman, a few strands of her platinum updo loose. Cool and dismissive: her face is a bored, posh, superior mask with a subtle annoyance under it, not happy; she never smiles. Tonight the annoyance under it is fury, held down hard.
CRITICAL: ONE CONTINUOUS SHOT, THE CAMERA PARKED, HOLDING EXACTLY THE FRAMING OF [Image 1] FROM START TO END: [@Draconia] STANDING AT THE LEFT IN FRONT OF THE CARVED STONE FIREPLACE, SEEN FROM THE WAIST UP, AND THE SOFT DARK HEAD IN THE RIGHT FOREGROUND; ONLY THESE TWO ARE IN FRAME.
CRITICAL: [@Draconia] STAYS EXACTLY WHERE SHE STANDS IN [Image 1]; ONLY HER EYES AND HER HEAD MOVE.
CRITICAL: SHE SPEAKS ONLY THE QUOTED LINE, WORD FOR WORD; BEFORE IT AND AFTER IT, HER LIPS STAY CLOSED.
CRITICAL: [@Draconia]'S GAZE IS OPEN AND CLEAR WHENEVER HER FACE IS ON SCREEN, FROM THE MOMENT SHE OPENS HER EYES.

THE PLACE: [Image 1] is the shot. The young man in the RIGHT foreground is seen from behind, his head and shoulder a soft dark blur, as in [Image 1]; he stays as he is. The fire burns off screen to the RIGHT; its warm light falls on her face from the RIGHT.

THE SHOT: a MEDIUM SHOT on [@Draconia], framed exactly like [Image 1], the camera parked low by the sofa; behind her, the carved stone fireplace.
(0-1s) Exactly [Image 1], but her eyes are closed: she stands very still, composed, breathing evenly.
(1-1.8s) She opens her eyes, unhurried; the fury has gone from her face, only cold resolve left.
(1.8-2.6s) She turns only her head, toward the young man in the RIGHT foreground, her eyes coming down to him.
(2.6-5s) [@Draconia], low and deliberate, every word measured, to him: "I need you to do something for me."
(5-6.6s) She holds his eye, her lips closed, still, waiting for his answer.
(6.6-8s) She keeps holding his eye, her breathing even, her face cool and controlled.
(8-9s) She holds, very still, her eyes on him toward frame RIGHT. END.

All motion natural and weighty.

Audio: her voice, low and close, in the quiet stone room; then only the crackle of the fire. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```

Beat one is the still with one change (reproduced mode); one small move per beat; a hold at the end.

## 12. Image-to-video (Q4-style)

The still IS frame one. As of late 2026 it took one image, no saved characters and no voice refs, and ran 5-16 s
depending on the plan. Use it for reaction close-ups, b-roll and re-reading a line: it tends to pronounce names better.

- Everything that must stay the same must be in the still. A person or prop added by text comes out generic.
- Change ONE thing (a line, a smile growing, eyes filling). Never ask for less than the still shows: asking a smiling
  frame for a fainter smile made her drop it.
- One camera, locked off, one continuous shot; no edit words. A CRITICAL that the still's brightness and colour hold.
- Only someone visible speaks. Write "THE YOUNG WOMAN is the woman in [Image 1]", then her `CAST.md` cast line without
  its opening `[@Name], `, then her written voice line with "DAPHNE'S" made "HER".
- Pack the seconds: long beats with tiny actions come out slow and floaty.
- A sharp still looks good; a grabbed video frame can look soft (upscale it, or keep only the audio).
- Face drifts off the character: back to reference-to-video as a oner (section 6).

**The line fix:** grab a frame of the reference-mode take just before the line and run that shot here. Keep the clip if
it looks right; otherwise lay its audio under the original picture in the editor. (Q4's multi-image reference mode, where
offered, blended every image's background, so dialogue scenes stayed on Omni.)

A published line fix, Daphne saying a name the reference mode had garbled:

Attach:
- `[Image 1]`: a frame of the earlier take: Daphne seated at a library table, close, her friend's dark hair a soft blur
  in the right foreground

Settings: image-to-video, 5 s, two takes.

```
Live-action film footage: a quiet corner of an old castle library on a winter afternoon. Real-time, no slow motion. ONE CONTINUOUS SHOT.

[Image 1] is the shot, and the clip opens exactly on it: a close-up of the young woman with long, straight golden-blonde hair, seated at a library table, a faint smile, her eyes on her friend across the table toward frame RIGHT, whose black hair and shoulder are a soft dark blur in the RIGHT foreground; behind her, soft, the bookshelves.
THE YOUNG WOMAN is the woman in [Image 1], a woman with long, straight golden-blonde hair: she plays it cool. HER VOICE: a low, smooth, unhurried, posh English voice, a woman; she never raises it.
She sits across a small library table from her friend, playing it cool: her hands resting together in her lap, her head turned toward her friend, watching her with lazy amusement, her lips closed whenever she isn't speaking.
She pronounces Draconia as dra-KOH-nee-uh.
CRITICAL: ONE CONTINUOUS CLOSE-UP ON HER: THE CAMERA IS LOCKED OFF AND HOLDS STILL, AND SHE STAYS FRAMED EXACTLY AS IN [Image 1] FROM START TO END.
CRITICAL: SHE IS THE ONLY ONE WHO SPEAKS; HER FRIEND IN THE RIGHT FOREGROUND STAYS SILENT AND STILL.
CRITICAL: SHE STAYS SEATED, HER EYES ON HER FRIEND AT FRAME RIGHT THE WHOLE TIME.
CRITICAL: THE BRIGHTNESS AND COLOUR OF [Image 1] HOLD FROM THE FIRST FRAME TO THE LAST: SOFT GREY-WHITE DAYLIGHT ON HER FACE, THE BOOKSHELVES BEHIND HER SOFT, EXACTLY AS BRIGHT AS [Image 1].

(0-1s) Exactly [Image 1]: she lets a little silence go by, a faint, lazy smile, her lips closed, her eyes on her friend.
(1-2.6s) She says, lightly: "So did Draconia."
(2.6-3.6s) She smiles at her friend, a little wider, her lips closed.
(3.6-5s) She holds the look, the smile staying, her eyes on her friend at frame RIGHT. END.

All motion natural and weighty.

Audio: her voice, clear in the quiet library; the faint hush of the room. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```

## 13. When Vidu refuses

More in `MODERATION.md`.
- **Refused at submit:** resend the identical prompt once, then change one suspect word at a time, resending the whole
  prompt. Nationality words and real insignia have tripped it; violence alone has not.
- **Rendered, then withheld:** a rate, not a verdict. Run the identical job once more; if it fails again, suspect the
  face or the reference image, not the wording.
- **Famous faces:** neutral saved-character names, THE YOUNG MAN or THE YOUNG WOMAN in the prose, real names only inside
  spoken lines.

## 14. Fix table

| what went wrong | fix |
|---|---|
| voices blended, or she sounds like someone else | one speaker, only her ref; two speakers, both short refs on singles (section 8) |
| ref words fill the silence | about 3 s refs; beats only as long as their words; "BOTH STAY SILENT TO THE END"; no refs on silent clips |
| a name mispronounced | hint outside the quotes; then image-to-video for that shot, keep its audio |
| image-to-video face off-model | reference-to-video oner on the usual inputs |
| clip copies the still's framing | "for that only: every camera here is a new, closer angle"; a named camera per shot |
| clip stalls on a pose | calmer still; a hard cut; a beat no image shows |
| a oner cuts | oner header, "the camera" singular, camera CRITICAL, no edit words |
| listener turns to the speaker | a gaze and a state for each listener |
| wrong mouth speaks an off-screen line | put the speaker on screen |
| a state slips back mid-clip | CRITICAL at the top plus the same words in the beat |
| someone walks into a wall | one mover per shot, toward or away from the camera, against landmarks |
| two look-alikes merge | `CRITICAL: <A> AND <B> ARE TWO DIFFERENT YOUNG MEN, EACH WITH HIS OWN FACE AND HAIR THE WHOLE TIME.` |
| a wand comes out that should stay away | no wand word and no wand image anywhere in the gen |
| hands fiddle with a quill | cut small-prop business |
| face painted red | drop "blush" and "flush"; act it out (`ACTING.md`) |
| overacted | size words ("very slightly"); grave scenes only: `CRITICAL: HER PERFORMANCE IS RESTRAINED AND UNDERPLAYED: HER FACE CHANGES ONLY VERY SLIGHTLY.` |
| voice pushed off its sound | plain "She says:", acting physical |
| faces drift across shots | fewer shots; no extra adjectives |
| music | the full stack, word for word |
| slow, floaty motion | shorter beats, more action per second |
