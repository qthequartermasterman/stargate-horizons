---
name: malfoid-seedance
description: Read when the user makes Malfoid video clips with Seedance 2.0 or 2.x on any host (Dreamina, CapCut, OpenArt, Higgsfield, fal, Magnific, ElevenLabs...) by hand in a web UI.
---

# Seedance 2.0 for Malfoid clips

The published Malfoid Seedance clips were 2.0 at 720p, 5 to 15 s, with saved characters built from the kit's sheets, a voice ref per speaker and long director-style prompts (400 to 600 words is normal). Also read `ACTING.md` (feelings), `SCENES.md` (one room across clips, chunking, end states), `REFERENCES.md` (saved characters), `MODERATION.md`. Much of the prompt craft in `VIDU.md` also works here; syntax, filters and limits don't carry across tools.

## 1. Ask about the host first

Limits change month to month ("as of late 2026, check your host"). Ask:
1. Which host and exact model (2.0, 2.0 Fast, 2.5, mini, lite)? A mini or lite tier may be a lighter model. The published clips used 2.0.
2. Saved characters called by name in the prompt (OpenArt and Magnific have them)? Plain uploads tagged by order (@Image1, @Audio1)? One image only (then `ANY_VIDEO_TOOL.md`)?
3. Audio refs: how many, named or numbered?
4. Image count, durations, resolutions, ratios? (ByteDance listed up to 9 images and 3 audio files, 4 to 15 s; hosts often allow less.)
5. Does it refuse a realistic face? Test one `head.jpg` first.
6. A sound switch? Leave it on: dialogue rides the same audio pass.

Rewrite the placeholders:
- **Saved characters:** built by the user per character and outfit from `references/<name>/head.jpg` + `body.jpg`; `[@Draconia]` becomes that tag. If the host refuses a name, name it by look ("Platinum-Haired Woman") and keep real names inside spoken lines only.
- **Plain images:** each character's `head.jpg` goes first (then `body.jpg` or an outfit sheet if slots allow), staging images shift up, and the cast line takes the look line: `[Image 1] is DRACONIA, <look line from CAST.md>: fed up and worn out, dry.`
- **Audio:** `[Audio 1]`, `[Audio 2]` in attach order (or `DraconiaVoice` where the host names audio).

Hand over each gen as settings, "attach these, in this order", then the prompt.

## 2. The prompt, in order

1. `Live-action film footage, cinematic: <place, time of day>. Real-time, no slow motion. 4 SHOTS, 3 HARD CUTS. Everyone speaks English.` (`ONE CONTINUOUS SHOT.` for a oner; Japanese for the `_JA` voices.)
2. The cast, one line each; the VOICES line.
3. `THE LOOK:` lens, depth of field, grain, light direction.
4. CRITICAL lines in capitals: how many people, each image's job, who is where and looks which way in frame terms, who speaks.
5. The shots: time range, size, angle, camera, then timed beats.
6. `All motion natural and weighty.`, the audio line ending in the no-music block, and the no-captions line (both examples show them).

## 3. The cast line carries the acting

`[@Name] is NAME, <look line>: <state clause>.`
- The look line is the character's `CAST.md` cast line minus its `[@Name],` opening (e.g. "a woman with a sleek dark bob"); with no saved character, use the identity line instead. With a saved character it can shrink to where they are ("seated in his wingback, sitting back").
- The state clause is the mood for the whole gen. Rewrite it every gen so the mood travels. One scene: "dry and flat; hooked now, and hiding it under the dryness." -> "the dryness gives way, and she is delighted despite herself." -> "the fun drains a little as the danger lands, and concern rises under the dryness."
- Name the feeling with the effort to hide it, sized small. Silence goes here too: "She never speaks in this video; her lips stay closed." Per emotion: `ACTING.md`.

## 4. VOICES

`VOICES: DAPHNE speaks in the voice of [Audio 1], small, thick and breaking; THE YOUNG MAN speaks in the voice of [Audio 2].`
- No ref: write the voice (the `CAST.md` written voice line). Goyle's kit ref holds only half a second of speech; his published line used "GOYLE speaks once, in a quiet, low young man's voice." instead.
- Refs fill silent time with their own words: use the short (about 3 s) refs; keep each beat as long as its words.
- For crying, the published take used `voices/Daphne_voice_EN_tearful.wav`.
- Name the language (and accent) so separate gens cut together.

## 5. Give every image a job

With no role line, Seedance tends to use an image as the first frame: a moving still. One sentence per image, every shot a new camera closer than the image:
- **Staged anchor** (user-made still of them in place, `SCENES.md`): `[Image 1] IS THE ANCHOR: WHERE THEY SIT AND HOW THE ROOM LOOKS, CONSULTED ONLY, NEVER A FRAME OR A CAMERA. EVERY SHOT IS A NEW CAMERA, MUCH CLOSER.`
- **Plate** (the empty room from one camera's side): `[Image 2] IS WHAT IS BEHIND HER, FOR THE LOOK ONLY.` / `ONLY FOR THEIR DESIGN.`
- **Top-down map:** `A PLANNING MAP, NOT A PICTURE TO REPRODUCE: NEVER SHOW ITS COLOURS, CIRCLES, LINES OR TEXT.`
- **None made?** Delete the words naming them; say in one sentence where everyone is.

## 6. Shots and timing

- Declare the count, then `SHOT 2 (4.6-7s): a CLOSE SHOT on ...`, then timed beats. `HARD CUT.` between shots, `END.` on the last beat.
- Six shots in 15 s held. Vary size and angle each cut; a repeat is "the same camera as SHOT 1".
- About 2 to 3 spoken words per second, plus a short beat after the line for the edit.
- `Camera locked steady` while anyone talks; looks and turns go before the line.
- `EACH QUOTED LINE IS SPOKEN WORD FOR WORD BY THE ONE NAMED FOR IT, ON HIS OR HER OWN VISIBLE MOUTH; THE OTHER'S LIPS STAY CLOSED.` One speaker per shot is safest; crop a confusable look-alike out of frame.

## 7. Strong points, and what to restate

- **Strong:** full crying while talking, face to camera (example 2), and slow, subtle change ("Slowly and subtly, concern grows in his face", example 1). Give such a change 2 to 4 s.
- **Gaze and head turns under-execute.** Restate them in frame terms every beat ("his eyes on her, off to frame RIGHT, just off the lens"), give each turn its own window, add "NOBODY LOOKS INTO THE LENS."
- **A sound that isn't a word must be a spoken line.** A grunt or exhale written as action stays silent; write `GOYLE, a short closed-mouth grunt: "Hmph."` A breath only seen can stay an action. (Both first seen on a mini tier.)
- **Restate what must keep moving** in each shot: "snow falling outside, steadily and visibly moving past the glass".

## 8. Face filters and the faceless storyboard

- ByteDance's own apps (Dreamina, CapCut) have refused realistic face uploads on sight. Others take big, sharp sheets but may block small, soft faces that read like film actors, or check the finished video.
- **Scribble over small faces** on an anchor and add: `[Image 1] IS A MARKED-UP REFERENCE: THE RED SCRIBBLES OVER THE FACES IN IT ARE ONLY MARKS ON THE PICTURE, NEVER IN THE VIDEO; THE FACES COME ONLY FROM THE CHARACTERS. NO RED MARKS ANYWHERE IN THE VIDEO.`
- **A refused finished video is a rate, not a verdict:** rerun the identical inputs once more before changing anything (`MODERATION.md`).
- **One face keeps getting blocked:** shoot that character from behind, face never seen, and keep the other face in shot (example 2).

**Faceless-sketch storyboard**, for hosts that refuse every realistic face upload (realism then comes from the text):
1. Make one image (`GPT_IMAGE.md`): a loose graphite storyboard at the video's ratio, 4 to 6 numbered panels of different sizes and angles, every person a gestural sketch with no real face, a terse camera note per panel ("CU - HER FACE - CRYING"), no dialogue.
2. Upload it plus face-free refs (a room plate). The people live in the text now: use each `CAST.md` look line.
3. Open with the realism, then the board's job: `Photorealistic live-action film. IMPORTANT: [Image 1] is a graphite storyboard that is a shot-by-shot BLOCKING AND CAMERA GUIDE ONLY: follow its framing, camera angles, eyelines and shot order, but render full-colour photorealistic live action; never reproduce the pencil style, panels, borders or monochrome look.`
4. Describe the scene's action, never "pan across the storyboard" (that films a comic page). Fit beats to the exact duration; when beats change, redraw the board.
Faces hold less steady this way; use it only where the host forces it.

## 9. Fixes

| what came back | fix |
|---|---|
| a moving still copying an image | role line "never a frame or a camera"; every shot closer than the image |
| wrong mouth speaks, or both | "on his or her own visible mouth; the other's lips stay closed"; one speaker per shot |
| extra words, or the ref's own words | "THE ONLY WORDS IN THIS VIDEO ARE THE QUOTED LINES"; beats only as long as their words |
| extra people, or two men merge | "THERE ARE ONLY TWO PEOPLE IN THIS VIDEO"; "TWO DIFFERENT YOUNG MEN, EACH WITH HIS OWN FACE AND HAIR" |
| a crier goes blank on the reverse | keep her face in shot, or restate the crying in that shot's beats |
| output looks like a sketch | open with "Photorealistic live-action film", then the board line |

## 10. Example 1: one shot, a written voice, concern growing

Settings: Seedance 2.0, 5 s, 720p, 16:9. Attach, in order:
- Saved characters `[@Goyle]` (casual) and `[@Draconia]` (winter, no coat). Without saved characters: `references/goyle/head.jpg`, `references/draconia/head.jpg` first, each `[Image n]` up by two.
- `[Image 1]`: user-made anchor: the two seated side by side in dark green wingbacks by a stone fireplace, Goyle nearer the fire.
- `[Image 2]`: user-made plate: the view from beside her chair across to his.
- No audio (his voice is written).

```
Live-action film footage, cinematic: an old castle's common room on a quiet Christmas morning: two dark green leather wingback chairs beside a big carved stone fireplace, a fire burning low. Real-time, no slow motion. ONE CONTINUOUS SHOT. Everyone speaks English.

[@Goyle] is GOYLE, seated in his wingback, sitting back, his forearms on the armrests: quiet and still. [@Draconia] is DRACONIA, seated beside him, nearest the camera, only a soft sliver of her blonde hair in frame.
VOICES: GOYLE speaks once, in a quiet, low young man's voice.
THE LOOK: 85mm lens, shallow depth of field, gentle film grain; the fire's warm light on his face; low-key, rich and quiet.
CRITICAL: THE SHOT IS A CLOSE-UP ON GOYLE OVER DRACONIA'S SHOULDER, THE ANGLE OF [Image 2] BUT FAR TIGHTER: ONLY A SOFT SLIVER OF HER BLONDE HAIR AT THE FRAME RIGHT EDGE; HIS FACE SHARP; PLAIN STONE WALL BEHIND HIM. [Image 1] IS THE ANCHOR: WHERE THEY SIT AND HOW THE ROOM LOOKS, NEVER THE CAMERA.
CRITICAL: HIS EYES STAY ON DRACONIA, OFF TO FRAME RIGHT, JUST OFF THE LENS, THE WHOLE TIME. THE QUOTED LINE IS SPOKEN WORD FOR WORD BY GOYLE ON HIS OWN MOUTH. EVERYTHING ON HIS FACE IS SUBTLE.

THE SHOT:
(0-2.4s) GOYLE looks at her in the silence. Slowly and subtly, concern grows in his face: his brows draw together very slightly, his eyes soften.
(2.4-3.2s) GOYLE, gently: "You all right?"
(3.2-5s) He holds his eyes on her, still, in the silence; the fire crackles. END.

All motion natural and weighty.

Audio: the quiet of the room; the fire crackling and settling. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```

## 11. Example 2: two speakers, crying while talking, his face never seen

Settings: Seedance 2.0, 12 s, 720p, 16:9. Attach, in order:
- Saved characters `[@Daphne]` and `[@Harry]` (name his by look, e.g. "Green-Eyed Man", if refused). Without saved characters: `references/daphne/head.jpg`, `references/harry/head.jpg` first, each `[Image n]` up by two.
- `[Image 1]`: user-made anchor, night: her on a stone window seat under a tall window at frame left; him standing a few paces off at frame right, by the foot of a staircase.
- `[Image 2]`: user-made plate: the window and its seat, seen from where he stands.
- `[Audio 1]`: `voices/Daphne_voice_EN_tearful.wav`
- `[Audio 2]`: `voices/Harry_voice_EN.wav`

```
Live-action film footage: an old castle at night: the entrance hall, a window seat at the foot of the grand staircase. Real-time, no slow motion. 4 SHOTS, 3 HARD CUTS. Everyone speaks English.

[@Daphne] is DAPHNE, a woman with long, straight golden-blonde hair: she has been crying alone, upset, ashamed to be seen.
[@Harry] is THE YOUNG MAN: gentle and awkward with her.
VOICES: DAPHNE speaks in the voice of [Audio 1], small, thick and breaking; THE YOUNG MAN speaks in the voice of [Audio 2].
CRITICAL: EVERY SHOT IS A NEW CAMERA, CLOSER THAN ITS IMAGE: [Image 1] GIVES ONLY WHERE THEY ARE; [Image 2] IS WHAT IS BEHIND HER. EVERY SHOT IS FROM HIS SIDE, BEHIND HIM; HIS FACE IS NEVER SEEN.
CRITICAL: THEY STAY PUT: SHE STAYS SEATED ON THE WINDOW SEAT AT FRAME LEFT, HE STANDS AT HIS STOP AT FRAME RIGHT, THE FLOOR CLEAR BETWEEN THEM. EACH QUOTED LINE IS SPOKEN WORD FOR WORD BY THE ONE NAMED FOR IT: HER LINES ON HER OWN VISIBLE MOUTH; HIS LINES IN HIS VOICE, HIS BACK TO US, WHILE HER LIPS STAY PRESSED CLOSED. HIS PERFORMANCE IS RESTRAINED AND UNDERPLAYED; HIS HANDS STAY IN HIS POCKETS.
CRITICAL: THE HALL STAYS AS IT IS: TALL WINDOWS IN DEEP ARCHED RECESSES WITH STONE WINDOW SEATS AND FADED CUSHIONS; SNOW FALLS OUTSIDE, STEADILY AND VISIBLY MOVING PAST THE GLASS; TORCHES BURNING LOW. The light: cold moonlight through the windows.

SHOT 1 (0-4.6s): a CLOSE SHOT on DAPHNE over THE YOUNG MAN's left shoulder: his shoulder and dark hair soft at the RIGHT edge; her on the window seat, facing him, her face wet with tears; behind her, the tall window, snow falling outside, steadily and visibly moving past the glass.
(0-2.4s) DAPHNE, her voice breaking, to him: "I've just made it worse, haven't I?"
(2.4-4.6s) It goes: she breaks down sobbing, tears running down her cheeks, her hand pressed to her mouth.
HARD CUT.
SHOT 2 (4.6-7s): a CLOSE SHOT from just behind THE YOUNG MAN's left shoulder, his face never seen: his dark hair and shoulder close at the RIGHT edge; beyond him, DAPHNE on the window seat, crying, her face wet, looking up at him.
(4.6-5.2s) Her shoulders shake with a sob.
(5.2-7s) THE YOUNG MAN, his back to us, quickly, quietly: "You haven't. It's not you." Her lips stay pressed closed, her eyes on him.
HARD CUT.
SHOT 3 (7-9s): the same camera as SHOT 1.
(7-9s) DAPHNE, through her sobs, her breath hitching: "You don't know that."
HARD CUT.
SHOT 4 (9-12s): the same camera as SHOT 2, his face never seen; beyond him, DAPHNE, crying, her face wet, looking up at him.
(9-10s) THE YOUNG MAN, his back to us, quietly: "I do." Her lips stay pressed closed.
(10-10.8s) A beat; he holds still; her eyes search his face.
(10.8-12s) THE YOUNG MAN, low: "It's me." Her lips stay closed; she stares up at him, her face wet. END.

All motion natural and weighty.

Audio: the hall's hush at night; her sobs; their voices low and close; the low hiss of the torches. The hard cuts are silent: no whoosh, swish or transition sound. NO MUSIC. NO BGM. NO SOUNDTRACK. Absolutely zero music throughout.

No captions, subtitles, on-screen text or watermark.
```
