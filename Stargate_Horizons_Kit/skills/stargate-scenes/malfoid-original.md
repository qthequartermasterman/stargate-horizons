---
name: malfoid-scenes
description: Read when the user wants a dialogue scene made of several clips that must cut together (one room, the same people, lines carried across cuts), before planning or writing any of its clips.
---

# Scenes: building a dialogue scene from separate clips

Every clip is generated on its own, and the engine remembers nothing from the last one. A scene cuts together only if
you carry the continuity yourself: in the images you attach and in the words you paste. This file gives the order of
work and the rules that made scenes cut. The tool's syntax is in its own guide (`VIDU.md`, `SEEDANCE.md`,
`ANY_VIDEO_TOOL.md`), the acting words are in `ACTING.md`, and each character's look and voice lines are in `CAST.md`.

Two words used below:
- **Plate:** a wide picture of the location with nobody in it, from one camera angle, attached as the room reference.
- **Saved character:** a character stored in the tool from `head.jpg` + `body.jpg`, written `[@Name]` (see
  `REFERENCES.md`). On a tool without them, attach the sheets as images instead.

**The running example.** Daphne sits in an armchair in a common room at night; Draconia stands at the tall window a few
steps away. Four lines:
1. DAPHNE: "You're up late."
2. DRACONIA: "I had reading to finish."
3. DAPHNE: "At two in the morning?"
4. DRACONIA: "It's a long book."

## 1. Plan the acting first, then the shots

Get the lines from the user, then write the acting beat by beat before choosing any camera: who speaks, what each body
does, where each person looks. One clear physical action per person per shot. Only then pick the shots that show it.

- Beat 1: Daphne looks up at Draconia. Line 1.
- Beat 2: Draconia keeps her arms folded and her eyes on Daphne. Line 2.
- Beat 3: Daphne tilts her head, unconvinced. Line 3.
- Beat 4: Draconia holds the look, a small dry beat. Line 4. Silence.

Time it honestly: one spoken phrase per beat of up to about 2 s; a pass and two short lines take about 5 s; about
10-12 s of speech fits a 15 s clip. When the beats fit, fill the clip.

## 2. One room, identical across every clip

Build the location once, before any clip:
1. **A top-down plan** (a sketch or a quick image): walls, door, window, furniture, where each person sits or stands,
   who must see what.
2. **Pick the camera side** (the 180-degree rule, section 5), then make **one empty plate per camera angle**, usually
   three: behind one person, behind the other, and a wide from the side. The side you never shoot never needs to exist.
   The plates must agree: the window on the same wall, the armchair in the same spot. Check each new plate against the
   plan and the others before any clip uses it.
3. **Optional, a staged anchor:** one still of the room with everyone in place, made from a plate plus the sheets.
   Attach it for positions only (where they are, how they look, the light), never as a frame to copy.

Plate rules, each learned from a failed clip:
- **Empty of people.** A plate with a character in it degrades that character's face; let the saved character or the
  sheets carry them.
- Wide, a named lens, no text.
- A door that opens during a shot is CLOSED in its plate.
- Don't name a light source near a face (a lamp, the fire): the model moves it into the picture. Write "a warm glow
  from somewhere out of sight".
- A plate whose two far ends look alike will morph.
- Anything the engine can't invent (a particular object, a page of writing) goes in as its own picture.
- Keep a prop list per clip: what's on the table, on the floor, in hands. If wands stay away, no wand word and no wand
  image go anywhere in that gen.

## 3. Fight the reference frame, or reproduce it on purpose

When a shot is written to match an attached image, the engine opens on that image and copies its framing. Usually you
want the opposite.

**Fight it (the default):**
- Word the image as consulted: "[Image 1] is where they are, how they look and the light, for that only: every camera
  here is new and close, never [Image 1]'s framing."
- Give every shot its own named camera and lens.
- Crop an unwanted object out of the image instead of naming it; naming it, even to forbid it, invites it.
- Write what is behind each person in that shot, with that plate's landmarks ("behind her, soft: the dark window
  glass").

**Reproduce it on purpose** when a first frame must be exact (an insert of a letter, a matched cut): "[Image 1] is this
shot's first frame."

## 4. Carry each character's end state

Before writing clip 2, look at the last frame of the clip 1 take the user kept and note, per person: where they are,
posture, hands, what they hold, where they look, hair and clothing. Clip 2 opens on exactly that.

End of clip 1:
- Daphne: in the armchair, leaning back, hands in her lap, looking up toward frame RIGHT.
- Draconia: standing at the window, arms folded, looking down toward frame LEFT.
- Props: no wands out, nothing in anyone's hands.

So clip 2's place line reads "[@Draconia] stands at the window, arms still folded, looking down at [@Daphne]."
- **A kept frame can be the next plate:** attach it together with the look plate, the look plate first.
- **A detail that drifts must be on screen in shot 1** of every clip (a loose strand of hair, a scarf end, a pin), so
  the engine sees it before it can lose it.

## 5. Shots that cut

- **Build from close-ups and inserts.** Medium shots lose face quality. Use a wide only to establish, briefly.
- **One mover per shot,** moving only TOWARD or AWAY FROM the camera. Left and right words for MOVEMENT fail with
  three people in frame, and walk people into walls. (Left and right for where someone LOOKS work; see below.)
- **Write walks against fixed landmarks:** "she walks from the door, past the fireplace, to the armchair", not "she
  crosses left".
- **Never the same framing twice in a row.**

**The 180-degree rule, in plain words.** Draw an imaginary line through the two people talking and keep every camera
on one side of it. Then Daphne is always on the left of the frame looking RIGHT, Draconia always on the right looking
LEFT, and the two shots read as two people facing each other. Put a camera on the other side and they swap sides and
seem to face the same way. Write every look as a screen direction ("looks UP toward frame RIGHT"); a reverse angle
across a cut is "the opposite angle".

## 6. Two speakers, voices, listeners

- **Over-the-shoulder singles.** Each line sits on a shot where only the speaker's face is on screen; the listener is a
  soft shoulder and hair at the frame edge.
- **An off-screen line lands on whichever mouth is on screen.** Never write a line for someone the camera can't see.
- **Voice refs:** a clip with one speaker gets only that speaker's ref (a second ref blends the voices). Two speakers
  get both refs, short single reads such as `voices/Draconia_voice_EN.wav` and `voices/Daphne_voice_EN.wav`.
- **Voice continuity across takes:** attach the same ref in every clip that character speaks in. With the ref
  attached, leave the written voice line out; with no audio input, paste the character's written voice line from
  `CAST.md` identically in every clip, accent included. Strong delivery cues (whispering, trembling, "the words
  costing her") pull a voice off its usual sound: write a plain "says:" and put the feeling in the body (`ACTING.md`).
  Small drift between takes is normal and the edit hides it.
- **Cast only who the camera sees.** A named or attached person tends to appear. In a one-person clip, give the partner
  as an eyeline only ("toward frame RIGHT, past the edge of the frame") and leave their sheets out.
- **Say where each listener looks** in every beat. A listener in frame with no direction turns to the speaker.
- **Look-alikes in one frame get a guard line,** or the engine gives one face twice:
  `CRITICAL: [@Goyle] AND [@Crabbe] ARE TWO DIFFERENT YOUNG MEN, EACH WITH HIS OWN FACE AND HAIR THE WHOLE TIME.`
  Give heights in words too: "[@Draconia]'s head comes only up to the shoulders of [@Goyle] and [@Crabbe]."

**Clip 1 of the example** (kept short, 10 s, so the join is easy to see; in a real scene fill the clip). Attach, in
this order:
- [Image 1]: the staged anchor (section 2). With only an empty plate, write "[Image 1] is the room and its light, for
  that only" instead of the first sentence of THE PLACE.
- [@Daphne] and [@Draconia] as saved characters, or each one's `head.jpg` and `body.jpg` as images
- [Audio 1]: `voices/Draconia_voice_EN.wav`
- [Audio 2]: `voices/Daphne_voice_EN.wav`
- Settings: 10 s, 16:9. Fill the bracketed CAST.md slots before pasting.

```
Photorealistic cinematic film, played completely straight. Real-time, no slow motion. 3 SHOTS, 2 HARD CUTS.

THE PLACE: [Image 1] is where they are, how they look and the light, for that only: every camera here is new and close, never [Image 1]'s framing. A stone-walled common room at night. [@Daphne] sits in the armchair; [@Draconia] stands at the tall window a few steps away, her arms folded. [@Daphne] looks UP toward frame RIGHT at her; [@Draconia] looks DOWN toward frame LEFT at [@Daphne].

[Daphne's identity line from CAST.md]
[Draconia's identity line from CAST.md]
[Audio 1] is [@Draconia]'s voice. [Audio 2] is [@Daphne]'s voice.

SHOT 1 (0-3s): OVER [@Draconia]'s SHOULDER onto [@Daphne], 85mm, shallow focus. [@Draconia]'s shoulder and hair are a soft blur at the RIGHT edge of the frame; [@Daphne]'s face is big in the frame. THE CAMERA HOLDS STILL. [@Daphne] looks up at her and says: "You're up late." HARD CUT.

SHOT 2 (3-6s): the opposite angle, OVER [@Daphne]'s SHOULDER onto [@Draconia], 85mm. [@Daphne]'s hair is a soft blur at the LEFT edge of the frame; behind [@Draconia], soft: the dark window glass. THE CAMERA HOLDS STILL. [@Draconia], arms folded, looking down at her, says: "I had reading to finish." HARD CUT.

SHOT 3 (6-10s): the same angle as SHOT 1. [@Daphne] tilts her head, unconvinced, and says: "At two in the morning?" Then she holds her look up at [@Draconia], silent, until the end.

Sound: quiet room tone and the two voices only. No music. No captions, subtitles or on-screen text.
```

Clip 2 opens on SHOT 3's angle with Daphne repeating "At two in the morning?", cuts to the opposite angle for "It's a
long book.", and ends on about 2 s of Draconia holding the look in silence.

## 7. Chunk the scene

- A clip is at most about 15 s on most hosts (as of late 2026; check yours). Split the scene into clips of about
  10-12 s of speech each.
- **Overlap at the cut points:** each clip opens by repeating the last line of the clip before, on the same framing,
  so the edit has a handle on both sides. Each join loses about 2-5 s to the overlap; plan for it.
- **Silent headroom:** after the last line, about 2 s of held look with nobody speaking ("Then she holds her look,
  silent, until the end."). The edit needs room to cut, and a funny line needs that beat after it.
- **The order of work:**
  1. Lock the text.
  2. Make the plan and the plates.
  3. Test ONE clip and settle the open questions on it: does the voice hold, is any face withheld (`MODERATION.md`).
  4. Plan every clip on paper: the overlaps, the end states, shot sizes that never repeat back to back.
  5. Generate one clip at a time, since each opens on the last one's end state.
  6. Redo only what broke.
- Name the kept takes in story order (`01_up-late_a.mp4`, `02_long-book_a.mp4`) so the edit is easy.

## 8. Mixing in the edit

The takes are raw material: use part of a take, stitch across takes, trim the heads.
- **One engine's picture, another's sound.** If engine A gave the better picture and engine B the better line or sound
  effect, lay B's audio under A's picture.
- **A mispronounced line:** re-run only that shot on another engine and cut it in. If a re-run made from a frame of
  the take drifts off model, re-run the shot on the scene's usual inputs instead.
- **Music goes on in the edit.** Ask for no music in every clip, or it jumps at every cut.
