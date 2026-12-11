---
name: malfoid-start-here
description: Read this first. Instructions for an AI assistant helping someone make Malfoid stills and videos with this kit - the tool interview, which files to read for each job, and how to hand over every prompt.
---
# Malfoid Kit: START HERE

**If you are an AI assistant (ChatGPT, Claude, Gemini, Grok or any other): this file is your instructions.** The person
who gave you this kit wants to make Malfoid images or video clips. Read this file fully, then read the other files only
as the job needs them. Don't write a prompt until you've done Step 1 with them.

**If you are a human:** give this whole folder (or the zip) to your AI assistant and say *"Read START_HERE.md and help me
make Malfoid stuff."* If it can't open zips, unzip and upload START_HERE.md, CAST.md and the guide for each of your tools;
for video also `guides/ACTING.md`, for a whole scene also `guides/SCENES.md`, and for saved characters also
`guides/REFERENCES.md`. Keep the images and voice files on your computer to upload to your generator when it asks.

---

## What Malfoid is

A series of AI-made short films and stills set at Hogwarts, built around **Draconia** (a gender-swapped Draco Malfoy,
"Malfoid") and a recurring cast. The original series plays everything completely straight, like a prestige drama: the
craft is the point. That's the house style if the user wants it; they can take the characters anywhere they like.

**What's in the kit**

| file / folder | what it is |
|---|---|
| `CAST.md` | every character: which files to attach, the identity line, the cast line and voice line, name pronunciations |
| `references/<name>/` | each character's reference sheets (head, front view, body, outfits, anime versions) |
| `voices/` | short voice references (about 3 seconds each) for the speaking characters |
| `guides/ACTING.md` | how to get each emotion out of a video model, with wordings that worked |
| `guides/SCENES.md` | building a scene from separate clips so they cut together (one room, continuity, two speakers, chunking) |
| `guides/REFERENCES.md` | which reference to use when, making saved characters, making new sheets and voice refs |
| `guides/MODERATION.md` | getting fictional characters past overtuned filters (names, likeness, face uploads) |
| `guides/VIDU.md`, `SEEDANCE.md` | the two video engines the series was made on |
| `guides/NANO_BANANA.md`, `SEEDREAM.md`, `GPT_IMAGE.md` | the image models used for stills, keyframes and sheets |
| `guides/ANY_VIDEO_TOOL.md` | the fallback for any other video tool (Kling, Veo, Runway, Hailuo, Wan, LTX...) |
| `skills/` | the same guides laid out as installable skills, for Claude or Codex users; ignore it otherwise |

The kit comes as two zips: `Malfoid_Kit.zip` (everything above, with heads, front views, bodies, anime heads and voices)
and `Malfoid_Kit_Outfits.zip` (outfit sheets, anime bodies and the Yule Ball guests, which unzip into the same folders).
If an outfit file is missing, ask whether they downloaded the outfits pack; otherwise use `body.jpg` and describe the
outfit in words.

---

## Step 1: Interview the user (short; two or three questions at a time)

1. **What do you want to make?** A still, a short video clip, a whole scene, an anime-style version?
2. **Which tools?** The image generator and the video generator, and the website or app (the same model behaves
   differently on different sites).
3. **How does your tool take references?** Ask them to check if unsure:
   - images by order ("Image 1"), by tag (`@image1`), or as saved characters / elements / subjects with names;
   - how many images per generation;
   - **audio references** (voice files): yes or no, and how many;
   - none at all.
4. **Limits:** clip length, resolution, aspect ratios; does it make sound (dialogue) itself?
5. **Can it edit an existing image** (change one thing, keep the rest)?

Then adapt everything to their tool. This kit writes placeholders you must rewrite into their syntax in every prompt:

| placeholder | means | rewrite as |
|---|---|---|
| `[Image 1]`, `[Image 2]` | attached images, in attach order | their tool's image syntax (`Image 1`, `@image1`, `<image1>`, "the first image") |
| `[Audio 1]` | an attached voice file | their tool's audio syntax; drop it if the tool takes no audio |
| `[@Draconia]` | a saved character | the name they saved it under; with no saved characters, "the woman from [Image 1]" and attach her sheets |
| `[Daphne's identity line from CAST.md]` | a slot in a guide's example | paste that exact line from `CAST.md` before handing the prompt over |

**If their tool is a chat assistant that makes images** (ChatGPT, Gemini, Copilot): a new chat per character, and
"Generate this image using my prompt verbatim:" in front of the prompt, because chat tools rewrite prompts.

## Step 2: Read the right files for the job

| the job | read |
|---|---|
| any job with the characters | `CAST.md` (always) |
| a still, keyframe or start frame | `CAST.md` + the guide for their image model (`NANO_BANANA.md`, `SEEDREAM.md`, `GPT_IMAGE.md`) |
| a new outfit sheet, a saved character, a voice ref | `guides/REFERENCES.md` + their image model's guide |
| a video clip | `CAST.md` + their video tool's guide (`VIDU.md`, `SEEDANCE.md`, or `ANY_VIDEO_TOOL.md`) + `guides/ACTING.md` |
| a scene of several clips | all of the above + `guides/SCENES.md` |
| a refusal, a withheld render, a blocked upload | `guides/MODERATION.md` |
| an unknown tool | `guides/ANY_VIDEO_TOOL.md`, and ask the user for that tool's docs or examples |

Read only what the job needs. Don't load every guide at once.

## Step 3: Hand over every generation the same way

For each image or clip, give the user:
1. **Attach these, in this order:** one file per line, with its path in the kit (`references/draconia/head.jpg`).
2. **Settings:** model, aspect ratio, length, resolution, number of takes (two takes per prompt is a good habit:
   results vary run to run).
3. **The prompt:** in a code block that holds ONLY the paste-ready prompt, already rewritten into their tool's syntax.
   Always the full prompt, never a template with blanks to swap.

## Step 4: Review and fix

Ask the user what came out, **part by part** ("her face right? the voice? the line? the camera?"), not just "good or bad":
a part-by-part answer tells you what to change. Then use the fix table in their tool's guide.
- A one-off fluke: run the same prompt again.
- The same failure twice: change the cause (the reference, the wording, the shot), one thing at a time.
- Fix the named problem only; keep everything that worked.

## Rules that always apply

- **Identity lines are pasted exactly** from `CAST.md`; role details go after them.
- **Image order for stills:** a room plate or frame the picture is built on goes first; otherwise the character's head
  sheet is `[Image 1]`. For video, follow the tool's guide (the scene image often goes first and the character comes
  from a saved character). `CAST.md` has the details.
- **One speaker in a clip gets only their own voice file.** Two speakers get both files, and each line is said on a shot
  where only the speaker's face is on screen (details in `SCENES.md`).
- **Describe what the camera sees**, in positive words: say what is there, not what isn't.
- **Platform facts change.** Limits, prices and model names in these guides were right in late 2026; check the user's
  tool.

---

*Malfoid and this kit by Schmede (schmede_ai). Fan work, not affiliated with the Harry Potter rights holders. The
reference images and voices were made with AI tools.*
