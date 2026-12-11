---
name: malfoid-acting
description: Read when a video shot needs a feeling on a face or in a voice, to pick wording that already rendered in finished Malfoid clips.
---

# Acting by emotion

For you, the user's LLM: where a feeling goes in a video prompt, then a recipe per emotion with wording from takes that made the final cuts of the published films. Prompt structure and attaching: the engine guides (`VIDU.md`, `SEEDANCE.md`, `ANY_VIDEO_TOOL.md`). Listeners and continuity: `SCENES.md`. Looks and written voices: `CAST.md`.

**Reading the examples**
- Double quotes = kept wording: copy it word for word into the slot it came from, changing only names and screen sides. Backticks = a pattern, a failure or an untested lever, as labelled.
- `(1.5-3s)` is the original beat window; re-time it to your shot.
- `[@Daphne]` = a saved character; rewrite it into the user's syntax (`START_HERE.md`). Names are examples: any recipe fits any character, under whatever names the user saved (`MODERATION.md`).
- Unmarked = Vidu reference-to-video. **[Seedance]** = Seedance 2.0, which names people in capitals (LISA, DAPHNE) as its cast line ties each reference to a capitalised name (`SEEDANCE.md`). **[i2v]** = image-to-video from a start frame.
- Negatives in keepers ("she never smiles", "SAYS NOTHING") sit in locked state lines or CRITICAL lines. Everywhere else, say what IS there.

## 1. Honest caveats
- A prompt says what was asked for, not what rendered. A kept take proves the take was usable, not that this exact line made the face.
- Engines miss beat timings by 1-2 s. Kept means used in a finished edit, not praised.
- Most evidence is Vidu reference-to-video; Seedance and image-to-video wording is newer and thinner.
- Fear, a convincing head shake and a woman's loud shouted anger have no kept wording. Tell the user; any attempt is a test.

## 2. The grammar: four slots

1. **The state clause in the cast line**: the mood for the whole clip, after the colon. `[@Daphne], <identity line from CAST.md>:` then "shy and kind, quietly embarrassed."
   - On Seedance, rewrite it every clip so the mood travels across a scene. Across a scene: "dry and flat; hooked now, and hiding it under the dryness." -> "dry by nature; here the dryness gives way, and she is delighted despite herself." -> "dry and flat; the fun drains a little as the danger lands, and concern rises under the dryness."
   - An undertone goes in ONCE, here, never in every line cue: "the faintest trace of being put out with her friend, which she keeps to herself, fading as she gets curious."
2. **The line cue before each quoted line**, ending in a colon: "[@Pansy], eager:" / [Seedance] "DRACONIA, dry, exasperated:" / "[@Daphne], softly, kindly, sympathetic:". Change it every line.
3. **The physical tells in the beats**: one tell per beat, inside 0.5-2 s: a swallow, the jaw, the chin, a breath out through the nose, where the eyes go.
4. **The written voice.** The voice sentence from `CAST.md` can end on this clip's mood: "here it is hushed, almost a whisper, small and close to breaking", "light and pleased with herself." With no voice ref it carries the whole delivery; with a ref attached, drop the voice sentence and let the cue and tells carry the mood (or an emotional ref, 3.10). Crying, laughter and anger are half sound, so add a sound line: "her breath hitching", "a wet sniff", "one stifled sob".

**Rules for every emotion**
- **Size it small, in words**: "very slightly", "a fraction", "only just", "small and held in", "and is gone", "barely". Over-acting is the common failure.
- **The restraint CRITICAL, for grave scenes only** (it flattens playful amusement): "CRITICAL: HER PERFORMANCE IS RESTRAINED AND UNDERPLAYED: HER FACE CHANGES ONLY VERY SLIGHTLY."
- **Write the feeling with the effort to hide it** (read from the keepers, not tested): "on the verge of tears, but none falls" / "He is hurt and quietly furious, and he is holding it in."
- **Write a change as a change**, both ends and the turn: "The smile goes: not a crumple, the light just leaves her face." / "It dawns on her; a slow, sly smile spreads."
- **The eyes do the work; the head stays put**: "Her head stays perfectly still; her lids lower a fraction, and her gaze slides to the RIGHT of the frame". Give the eyes a place in every beat, and each eye move its own time window: a tell sharing its second with a head turn gets lost.
- **Closed lips**: "her lips closed whenever she isn't speaking", or after a line, "Her lips close; the faint smile stays." Every listener in frame gets a gaze and a state (`SCENES.md`).
- **A smile never goes in a CRITICAL line.** Say a smile once per beat.
- **Positive wording** outside locked and CRITICAL lines.
- **Linked reactions go in one clip**, cause and reaction together. **The mood carries** from clip to clip.
- **Time lines honestly.** A pass and two short lines take about 5 s; when the beats fit, use the full 15 s. Make each beat as long as its words (a voice ref fills spare silence with words of its own). End holds 5 s at most, with a breath after the last line for the edit.

**What breaks acting anywhere**
- `blush` and `flush` paint the face red. Act embarrassment out (3.12).
- With a voice ref attached, strong delivery words just before a line (`quiet`, `whisper`, `murmur`, `trembling`, `shaky`) can bend the cloned voice. If it drifts, write a plain `She says:` and keep the acting physical. Mild cues passed: "dry", "cool", "Delighted, she says". A whisper the scene needs is fine.
- A mood in the start image moves the voice: a sad close-up as the first image came out flatter and deeper.
- `mostly to herself` and `into the middle distance` turn her eyes off the person she is playing to.
- A big feeling as one fixed face reads as pulling a face; give it a sequence (3.10).

## 3. Emotion by emotion

### 3.1 Cool mask
**Recipe:** a composed state sentence, upright and unhurried, the eyes on one place: the base other feelings leave and return to. Lingering medium shots soften it.
- "Cool and composed: her face is a calm, posh mask that gives nothing away, not happy; she never smiles."
- "She is composed, her chin level, every pin in place."
- "Her face is doing nothing at all: a calm, practised blank, not a flicker."
- Returning [Seedance]: "[@Draconia]'s face closes back into its mask, her lips pressed together."

### 3.2 Contempt (bored, dismissive, superior)
**Recipe:** heavy lids, level brows, a still closed mouth. Every move slow, one small eye move or one scoff per beat, the head still: superiority with no effort in it.
- "Cool and dismissive: her face is a bored, posh, superior mask with a subtle annoyance under it, not happy; she never smiles."
- "(5.5-7s) Her gaze rolls up toward the ceiling, faintly put out; her head does not move."
- "(0.6-1s) A small, subtle scoff through her nose, her lips barely parting."
- The once-over, each eye move in its own window: "(2.5-3.5s) Her eyes drop clearly all the way down the girl to her shoes, her eyelids lowering as they go. (3.5-4s) Her eyes flick straight back up to the girl's face"

### 3.3 Smug, satisfied, sly
**Recipe:** one corner of the mouth, slowly. Call it "small", "slow" or "one-sided" and let it land once, at the end of a beat. Once per clip at most; a smile that looks put on is the failure.
- "(1.5-3s) The corner of her mouth curls into a small, satisfied smile."
- "(4.5-5.5s) A slow, one-sided smirk spreads across her lips."
- [Seedance] state: "composed, privately pleased with herself; she shows very little; a faint closed-lip smile."
- Hidden, on a man: "The edge of his cheek lifts, very slightly: the ghost of a smile he does not let her see."

### 3.4 Lazy amusement and interest
**Recipe:** amused but unmoving; she watches the other person, and the smile is a choice. Put it in every beat of hers (without it she reads as gloomy); skip the restraint CRITICAL. On a start frame that already smiles, ask for more, never less: `She smiles a little wider, her lips closed`.
- "watching her with lazy amusement, her lips closed whenever she isn't speaking."
- "The faintest smile, slow and lazy, her lips closed; her face settles into a cool, lazy composure; only her eyes show she is thinking."
- Interest: "when something interests her, her eyes come up and stay on it and a small, lopsided smile shows at one corner of her mouth, never a grin"
- [Seedance] "a reluctant flicker of amusement at the corner of her mouth, held back."

### 3.5 Genuine smile, warmth, shyness, tenderness
**Recipe:** smaller than you think: only at the corners of the mouth, the eyes going down or away. When the feeling must read as real, write only the feeling, never a motive.
- "the faintest hint of a genuine smile, only at the corners of her mouth."
- Shy: "(11.5-12.8s) A smile comes; she tries to put it away, but it stays a little, genuinely pleased."
- "(1.5-3s) The instant she sees his face, the hard look is gone, wiped away; in its place is a helpless, aching tenderness she cannot hide."
- Slipping out, as a cue: "[@Draconia], a beat slower than she means, soft, almost tender, as if it slips out by accident, her eyes down on the basin:"

### 3.6 Delight, glee, excitement
**Recipe:** energy in the body (leaning in, talking with the hands) and a delighted word in the cue, a new cue every line. `bursting` and `scandalised` came out sounding panicked.
- State: "delighted with every word of the story, grinning, talking with her hands."
- Cues: "Gleeful:" / "Grinning:" / "[@Pansy] pounces on it, delighted:"
- "[@Pansy] lights up, as though she has been handed a present."
- [Seedance] "(8.0-10.5s) LISA says nothing, her lips closed: delighted despite herself, the smile breaking through, a small shake of her head, her eyes on DAPHNE."

### 3.7 Laughter, from a snigger to helpless
**Recipe:** pick the size in words, give the hands and shoulders something to do, and put the laugh in the sound line too. A wordless laugh needs a CRITICAL saying so. Build helpless laughter across the clip: she fights it, it wins, it takes her again.
- Snigger: "[@Crabbe] sniggers over his porridge, spoon in hand, shoulders shaking: light, natural laughter."
- Polite, wordless: "a polite little laugh, soft and not loud, her fingertips over her mouth, surprised at herself" with the CRITICAL "[@Daphne] SAYS NOTHING; SHE ONLY LAUGHS, SOFTLY, BEHIND HER HAND."
- Burst: "[@Pansy] bursts out laughing, doubling forward in her own chair, both hands to her face."
- Helpless: "She tries not to laugh, and fails." / "(6.5-7.5s) She cannot hold it: her hand falls away from her mouth to her side and she bursts out laughing." Sound: "her muffled snorts, loud in the silence; then her laugh, bright and helpless"

### 3.8 Annoyance to held-in fury
**Recipe:** pick the rung, and write "held in" at every rung above plain annoyance. The jaw, the lips and the breath through the nose carry it; the body stays still.
- **Annoyance:** "(3.2-3.8s) [@Lisa] lets out a short, frustrated huff through her nose, her jaw tight."
- **Frustration:** "Her frustration stays small and held in: her jaw tightens, her lips thin, nothing more."
- **Fury, held in:** added to the 3.2 mask line: "Tonight the annoyance under it is fury, held down hard." / "(4.2-4.6s) Her face set in a subtle, held-in annoyance; her jaw clenches and her eyes go hard."
- **Letting it go:** "(1-1.8s) She opens her eyes, unhurried; the fury has gone from her face, only cold resolve left."
- **Open anger:** "offended and indignant, her jaw set and her lip curled." / a shout, in the voice line: "here shouting, raw and furious, close, loud and clear." Every angry woman kept was held in or glaring.

### 3.9 Hurt, holding it together
**Recipe:** the brows and chin give it away; she swallows it; she looks away or up; the voice goes small (slot 4).
- "The inner ends of her brows lift and her chin tightens: on the verge of tears, but none falls."
- "(7.9-9.5s) She tips her head back and looks UP toward the ceiling, blinking hard, holding the tears in." with the CRITICAL "SHE IS ON THE VERGE OF TEARS, HER LASHES WET, BUT NO TEAR FALLS."
- "She has composed herself: her face set and still, chin level, but her gaze is far away and glassy and her jaw is tight."
- Small [i2v]: "(4.5-6s) It stings: a slight tightening along her jaw, and she swallows once, barely."

### 3.10 Crying
**Recipe:** state the history and that no one is watching. Build the face part by part (brow, chin, mouth, tears, breath) as a sequence: crumple, smother, gasp, try to stop. Add a sound line full of breath. For big sobs, hide half the face (pillow, knees, hand). When the crier shares a scene, keep her face in shot or restate the crying in each shot's own beats, or she sits there neutral.
- Alone: "She has been crying for hours. Nobody is watching her and she is not performing for anyone: she is hiding her face in the pillow." / "(2-4s) The visible half of her face crumples: her brow knots and pulls up in the middle, her chin dimples and quivers, the corner of her mouth drags down and opens."
- Sound: "Audio: her raw, ragged sobbing, smothered and muffled in the satin; her breath catching, hitching and shuddering; a muffled wail into the pillow; a wet sniff"
- Seen after crying: "Her eyes are red-rimmed and swollen, her skin blotchy, tear tracks shining on her cheeks, the tip of her nose pink, wet strands of hair stuck to her cheeks."
- Talking through sobs [Seedance]: "(2.4-4.6s) It goes: she breaks down sobbing, tears running down her cheeks, her hand pressed to her mouth."
- Tearful without the word crying [Seedance], with `voices/Daphne_voice_EN_tearful.wav` attached: "Her eyes are red-rimmed and glassy, the skin under them pink and raw; she keeps swallowing and pressing her lips together; she sniffs; her breath hitches between words; she can't hold his eyes for long."
- **Engines:** full sobbing while talking to camera was kept only from Seedance (wording or engine, untested). There a long full-sob retake was blocked by moderation where the tearful cues passed. For a crying voice, a ref cut from a take that already cried is the newest lever (`REFERENCES.md`).

### 3.11 Shock, startle, caught off guard
**Recipe:** one sharp move (head snap, flinch, freeze) at an exact time, then stillness. Name what drops or stops: a book, an apple, chewing.
- "(7.6-8.6s) She starts, her head snapping toward the LEFT, her eyes wide." / "(8.6-10.2s) The book slips from her hands and falls out of frame below; she stays frozen a beat, listening."
- "She flinches, and in that same instant her fingers spring open and the bitten apple drops out of the bottom of the frame."
- Small: "(8.9-10.2s) Caught off guard, she goes still for a moment."
- Disbelief [i2v]: "He has just seen something he cannot believe and does not understand, and he is genuinely confused: his brows lifted a little and drawn together, his lips just parted."

### 3.12 Embarrassment, awkwardness, unsure
**Recipe:** no blush words. Act it: the eyes drop, a hand goes to the neck, the voice stumbles, a silence runs on.
- "He hears what he just said; his eyes drop to his clasped hands." / "(1-1.8s) He rubs the back of his neck, awkward."
- "The bravado cracks: she talks too fast, her smile wavers, her gaze keeps searching his face."
- [Seedance] "(1.5-3.5s) The silence stretches; she keeps her eyes on him, a flicker of uncertainty, her lips pressed closed; a slow blink." / cue: "[@Harry], gentle, awkward, low, with a break after the first word:"

### 3.13 Thinking, suspicion, realisation
**Recipe:** stillness first, then the eyes: narrowed "very slightly", "a thought behind them". For the realisation, one flick of the gaze and "it dawns on her".
- "(4.2-5.8s) Still lazily amused on the surface, she goes very still; her eyes narrow very slightly, a thought behind them."
- Suspicion: "(1.5-3s) Her gaze narrows on the boy, just past the camera: suspicious, her lips set in a thin line."
- "(10.5-12s) Her gaze flicks to the glass and back to him: it dawns on her." / "(0-2s) It clicks; her brows lift a fraction, and she mutters:"

### 3.14 Worry and concern
**Recipe:** let it grow slowly across the beat: the eyes soften, the brows come together "very slightly". On Seedance, write it growing in the state clause too.
- [Seedance] "Slowly and subtly, concern grows in his face: his brows draw together very slightly, his eyes soften."
- [Seedance] "The weight of it lands: the amusement slowly leaves LISA's face"
- "She watches him, worried, her lips closed."
- Wary: "Her face appears in the strip of light, close: wary, holding her breath, her gaze searching the dark room."

### 3.15 A performed emotion (a character faking a feeling)
**Recipe:** name the act in the state ("putting on") only when the audience should see through it; otherwise write the feeling alone (3.5). One kept take, on Seedance: thin evidence.
- "she is putting on being upset, her eyes wet and red-rimmed, a little teary, her face sad and a little hopeful."
- "(5.5-8s) The awkward silence holds; she watches him, teary, patient, a little worried, her lips closed; a tear catches on her lower lashes"

### 3.16 Whispered urgency
**Recipe:** the tension in the state, the whisper in the cue, "barely moving her lips", and a face and body as urgent as the voice.
- "[@Lisa] is desperate to be gone, tense, whispering; her lips closed whenever she isn't speaking."
- "(1-1.8s) [@Lisa], an urgent, desperate whisper, barely moving her lips, to [@Daphne]:"
- "(1.2-2.4s) [@Draconia], her hand dropping from her lips, in a whisper, barely a breath:"

### 3.17 Answering with a gesture (nod, shake, a look)
**Recipe:** people keep looking at the person they answer. Natural speed, with the brows, lips, blinks and breath alive.
- The wording that got the nod [i2v]: "the way a person keeps looking at someone while answering them with a nod or a shake of the head"
- **Failed:** a frozen body plus mechanical move words (`turns a short way toward frame LEFT and back`, `his face unchanged`) read as a robot turning its head.
- **The shake is open.** Untested lever, a CRITICAL that times it: `THE WAY PEOPLE SHAKE THEIR HEAD TO SAY NO: TWO OR THREE SMALL, QUICK TURNS, LEFT, RIGHT, LEFT, RIGHT, ALL IN ABOUT ONE SECOND`.
- A look that answers [Seedance]: a kept silent beat, planned as eyes on the other person, the faintest smile and `Her look says she did. (silent)` (untested wording).

### 3.18 Fear
**Open: no kept wording, no levers tried.** Nearest: "wary, holding her breath" (3.14) and "She sees him: her eyes go wide with horror, red-rimmed and streaming." To try it, combine the shock recipe with the held-in tells of 3.9, as a test.

## 4. Engine notes (as of late 2026; check the user's host)
- **Vidu reference-to-video (saved characters):** most of the evidence. Timed beats, CRITICAL lines in capitals; the written voice carries delivery when no voice ref is attached (`VIDU.md`).
- **Image-to-video from a start frame:** begin `Exactly [Image 1]: ...` and change ONE thing. Never ask for less than the frame shows (asking a smiling frame for `the faintest smile` made her drop it). With no saved character a face can drift off model; then go back to reference-to-video.
- **Seedance 2.0:** the acting lives in the state clause, rewritten each clip to carry an arc. Slow-growing changes and sobbing while talking rendered here, and an emotional voice ref works. From a smaller side test, unconfirmed: write a grunt or exhale as a spoken sound (`Hmmph`), and restate head turns and gaze in frame terms (toward frame LEFT), as they can under-execute (`SEEDANCE.md`).
- **Anime styles:** the same wording works. Add "Motion is crisp and snappy: each figure hits a pose hard and holds a beat" so each tell lands as a pose.
- **Any other tool:** the four slots carry over: the state in the character description, a cue before each line, the tells in time order (`ANY_VIDEO_TOOL.md`).
