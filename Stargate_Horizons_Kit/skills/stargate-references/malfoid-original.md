---
name: malfoid-references
description: Read when choosing which reference images to attach, building a saved character (Vidu, OpenArt, Magnific, Kling and similar), making a new head, body or outfit sheet, or cutting a new voice reference.
---

# References: sheets, saved characters and voice refs

## 1. The files in `references/`
One folder per character, `references/<name>/`, all JPEG on black backgrounds.

| File | What it shows | Attach it when |
|---|---|---|
| `head.jpg` | Two heads on black: a three-quarter front view and a straight rear view. Some older ones (Draconia's among them) show a dark top at the neck. | Every gen where the face shows. It is always the identity image. Never use one with a top as the layout for a new sheet (section 3). |
| `head_front.jpg` | The front view alone, cut from `head.jpg` | Tools with one identity slot, or tools that copy the whole picture (two of her, a black background in the scene). |
| `body.jpg` | The "simple headless" sheet in school uniform: the uniform on a headless figure, the full figure from behind with her head, and a head-and-shoulders close-up | Whenever the figure or the uniform shows, together with the head. |
| Outfit sheets (list below) | The same three-panel layout in another outfit | In place of `body.jpg` when the character wears that outfit. |
| `yule_ball_head.jpg` | The head with the ball hairstyle | With `yule_ball.jpg`, in place of `head.jpg`. Characters without one keep their usual hair at the ball: pair `yule_ball.jpg` with `head.jpg`. |
| `crest.jpg` | A close-up of the embroidered crest on Draconia's robe | A third image, only when the crest must read. |
| `anime_head.jpg`, `anime_head_front.jpg`, `anime_body.jpg` | The drawn (anime) versions | Drawn looks, in place of the realistic files. A realistic head in a drawn shot pulls it toward photo. |

**The outfit sheets:**
- `shirt_and_tie.jpg`: a fitted white shirt and tie with the skirt, no robe.
- `no_robe.jpg` (Draconia): the uniform with the robe and shoes off, in black tights.
- `casual.jpg`: off-duty winter clothes (knitwear, jumpers).
- `winter.jpg` (Draconia): her outdoor winter look, an open coat over a grey ribbed turtleneck, one green scarf end
  hanging down the viewer's left side, front and back. `winter_no_coat.jpg`:
  indoors, coat and scarf off (grey ribbed turtleneck, slim black trousers, grey wool socks).
- `quidditch.jpg`: the flying kit. `quidditch_broom_carry.jpg` (Draconia): the same with her broom over her right
  shoulder; the broom renders small, about half her height.
- `yule_ball.jpg`: the ball gown or dress robes. Draconia's `yule_ball_head.jpg` is a bust with bare shoulders, to show
  her serpent necklace.

**Who has what** (every character also has `head.jpg` and `head_front.jpg`):

| Character | Files beyond the head |
|---|---|
| draconia | body, shirt_and_tie, no_robe, winter, winter_no_coat, quidditch, quidditch_broom_carry, yule_ball, yule_ball_head, crest, anime_head, anime_head_front, anime_body |
| daphne | body, casual, shirt_and_tie, yule_ball, yule_ball_head |
| hermione | body, casual, shirt_and_tie, yule_ball, yule_ball_head, anime_head, anime_head_front, anime_body |
| lisa | body, casual, shirt_and_tie, yule_ball |
| harry | body, casual, quidditch, yule_ball, anime_head, anime_head_front, anime_body |
| goyle | body, casual, yule_ball, anime_head, anime_head_front, anime_body |
| crabbe | body, yule_ball, anime_head, anime_head_front, anime_body |
| ron | body, casual, yule_ball |
| pansy | body, yule_ball, yule_ball_head |
| anton | body, yule_ball |
| sally-anne | body, shirt_and_tie |
| myrtle | body, plus `part8_look_head.jpg`, `part8_look_torso.jpg` (waist up, headless) and `part8_look_full.jpg` (full figure, headless): single views cropped from a frame of a finished clip, her ghost look as it rendered there. Use them when a generated ghost ref is withheld (`MODERATION.md`). |
| parvati, padma, cedric, cho, fleur, krum, roger | yule_ball only. They exist only at the ball, so their `head.jpg` already has the ball hair. |

If your copy has only heads and body sheets, the outfit sheets and the ball guests come as a separate outfits pack.

**Attach order depends on the job:**
- **A still or a video shot:** head first, then body or outfit sheet.
- **A saved character:** outfit sheet first (the cover), head second.
- **A new outfit sheet:** body sheet first (for the layout), head second.

A character with no anime sheets still works in a drawn look: her realistic head plus "drawn in that style and still
clearly her" (`SEEDREAM.md`, style frames).

## 2. Saved characters
Some tools save a character once and call it by name: Vidu (saved references or subjects; "elements" in places),
OpenArt and Magnific ("characters"), Kling ("elements"). As of late 2026; menus change, so check the host. Kit prompts
write a saved character as `[@Draconia]`. That is only the kit's placeholder: rewrite it to the NEUTRAL name the user
saved.

Make one per character per outfit:
1. **Images, in order:** the outfit sheet first (`body.jpg` for the uniform, or `yule_ball.jpg` and so on), then the
   head (`head.jpg`, or `yule_ball_head.jpg` with the gown). Add a third detail image only if it must read in shots
   (Draconia's `crest.jpg`). A drawn version is its own saved character (`anime_body.jpg` + `anime_head.jpg`); never
   mix drawn and realistic sheets in one. Upload JPEGs (the kit's are); a large PNG once timed out.
2. **A description in neutral camera words:** only what a camera sees. Build, face, eyes and hair first, then the
   outfit item by item. Keep the face-and-hair words identical across one character's outfits; swap only the outfit.
   - No names and no franchise words (no school or house names). Write a crest as what it shows.
   - No expression or mood: the shot directs the face.
   - Don't spell out a famous symbol (a famous scar's shape); "a faint scar high on his forehead" is enough.
   - No time-of-day or place words. The name and description ride along in every gen that cites them, and a stray
     "morning" once brightened a dark room.
   - Stay under the host's length cap (around 1,000 characters on some, as of late 2026).
3. **A NEUTRAL name,** by look: "Platinum-Haired Woman", "Bushy-Haired Woman", "Green-Eyed Man", "Red-Haired Man",
   "Bob-Haired Woman", "Shaggy-Haired Man". Add the outfit for the others: "Platinum-Haired Woman Yule Ball". Never a
   famous character's name: the saved name is read as prompt text in every gen, and a name that passed at creation was
   still refused at generation. No nationality words, nothing a filter could misread. Lesser-known names have run as
   they were (`MODERATION.md`); neutral is the safe default. No spaces on some hosts: `Platinum-Haired_Woman`.
4. **Style setting:** if the tool asks (realistic or animated), match the sheets.
5. **One test gen** before a batch.

A description that was saved and used this way (Hermione in uniform, from `references/hermione/body.jpg` +
`references/hermione/head.jpg`), ready to paste:

```
A slim, fresh-faced English woman, genuinely pretty in a natural way with little or no makeup: a slim, youthful oval face with fine, delicate features, a neat chin, a small, straight nose with a slight lift at the tip, large, bright, warm brown eyes under natural, softly arched brows, and a big, bushy mass of frizzy, wavy chestnut-brown hair falling past her shoulders. She wears a long black robe with wide sleeves, worn open, its hood lined in scarlet, with an embroidered crest on its left chest; a black V-neck sweater with a scarlet and gold stripe at the V; a white collared shirt with a scarlet tie striped in gold; a grey pleated skirt, black tights and black leather shoes.
```

Refused at creation because of the face? See `MODERATION.md`, which also covers names in prompts (only inside
spoken lines).

## 3. Making new sheets
Make a sheet for a new outfit, a new hairstyle, a new character or a drawn version. Most of the kit's head sheets were
made on GPT Image or Nano Banana, most outfit sheets on Seedream or Nano Banana (`GPT_IMAGE.md`, `NANO_BANANA.md`,
`SEEDREAM.md`). Always 16:9, the highest resolution offered.

### The head-sheet standard
- **Two FLOATING heads on pure black,** side by side at the same scale: LEFT a three-quarter front view, RIGHT a
  straight rear view.
- **The neck fades softly into the black halfway down its length;** below that there is only black.
- **Take only the head from the source image:** "nothing below her neck carries over".
- **Never write "no shirt",** and never list the clothes that shouldn't be there: the model reads the word and draws
  the shirt. Describe what IS there ("below that there is only black").
- **Never use a sheet that shows a top as a layout reference.** Its collar or shirt carries into the new head sheet.
- **The one exception:** a bust with bare shoulders, when a necklace must show.
- **A new hairstyle:** make the new head sheet FIRST, from the original head, then the outfit sheet from that new head.

The template. Attach the source as `[Image 1]` (an existing head sheet, a frame, a photo of a drawing); swap her for
his where needed:

```
[Image 1] is the person to make a head reference of: take only her head, her face, her hair and any glasses or earrings, exactly as [Image 1] shows them; nothing below her neck carries over.

A photoreal head reference plate: one image, a plain pure black background, two panels side by side at the same scale, each a floating head.
LEFT: a three-quarter front view of her head and neck, her face turned three-quarters toward the RIGHT edge of the frame, a calm, neutral expression.
RIGHT: a straight rear view of her head and neck, showing her hair from directly behind.
In both views her neck fades softly into the black background halfway down its length, her hair fades into the black with it, and below that there is only black.

Her face, eye colour, hair and skin exactly as in [Image 1]. A real person photographed in a studio, not a CGI render. Soft studio light with a subtle rim light on her hair; true skin texture.

Exactly two views of one head. No border, no frame, edge to edge. No text, no labels, no watermark.
```

- **A drawn head:** drop "photoreal" from the plate sentence and replace the photo sentence with the style ("drawn
  in the exact style of [Image 1]: ...").
- **A brand-new face:** drop `[Image 1]` and describe build, face shape, nose, mouth, eyes, brows, skin, and the hair
  as "the first thing you notice".

### The "simple headless" body layout
One 16:9 image on pure black, three panels at the same scale:
- **LEFT:** the outfit full length, three-quarter front, on an invisible person: no head and no neck, the collar
  standing around an empty opening, hands empty and relaxed at the sides.
- **MIDDLE:** full length from straight behind, WITH the head and hair.
- **RIGHT:** a head-and-shoulders close-up, cropped at the chest, the face turned three-quarters.
- The two full figures at the same scale, feet level. No text on the sheet.

### Outfit sheets: make them fresh
- **Inputs:** `body.jpg` as `[Image 1]` (layout, poses, figure, light), the head as `[Image 2]`. Itemise the outfit
  "identical in all three panels". The complete prompt is Example 2 in `SEEDREAM.md`.
- **Every new outfit starts from the clean body sheet and head,** never from an edit of an edit. Each edit stacked on
  an edit degrades the picture ("deep-fried": crunchy texture, drifting colour, small errors that add up). One small
  change (a colour, one removed object) as a single edit of a clean sheet is fine.
- **An edit left a flaw?** Regenerate from the clean inputs, or crop the one good panel and use it as an input to a
  fresh gen.
- **A new character with no body sheet:** borrow any sheet as `[Image 1]` "for the layout only; take nothing of that
  person: not the face, the build, the hair or the clothes".

### Drawn (anime) sheets
Restyle the realistic body sheet first, with it as the only image: "Restyle [Image 1] into [the style] while keeping
the exact same layout, views, poses, outfit and person." Then make the anime head sheet from that result, to the same
head standard. Name the style at the start and again at the end of both prompts.

**Check before use:** heads float with no top; the outfit matches in every panel; no writing; the face matches the
head sheet. Save it as `references/<name>/<outfit>.jpg`.

## 4. Voice references
`voices/` holds one ref per speaking character, `<Name>_voice_EN.wav`, most of them 3.1 s (Ron's is 2.4 s).
- `Daphne_voice_EN_tearful.wav`: for her crying lines; her standard ref pulls tearful lines cool.
- `Pansy_voice_EN_solo.wav` (5.75 s): for when she is the only speaker. Beside a partner, use `Pansy_voice_EN.wav`.
- `Draconia_voice_JA.wav` (8.6 s), `Harry_voice_JA.wav` (5 s): Japanese voices for anime dubs.
- `Goyle_voice_EN.wav` holds only about half a second of speech, so it is a weak ref. `Anton_voice_EN.wav` is 5.1 s
  (three short lines).
- `Lisa_voice_EN.wav` says two names (no clean name-free cut existed); watch quiet stretches for a leaked word.

Which tools take audio refs, and how, is in `VIDU.md` and `SEEDANCE.md`; the two-speaker rules are in `SCENES.md`.

### Cutting a new one
For a character with no ref, or a ref that keeps pulling the wrong register.
1. **Pick the take:** a generated clip with a read you liked, where ONLY that character speaks in the stretch you cut.
   No other voice, no partner's "Mm", no laugh. A background crowd nearly as loud as the speech ruins it.
2. **One clean sentence, about 3 s.** A whole sentence, every word complete. About 3 s held best. Much shorter carries
   too little voice and can be rejected (some tools want 2 s or more per file, as of late 2026). Longer refs, or one
   line pasted twice, swamped the other voice in two-speaker scenes: shorter single reads win beside a partner.
3. **No names in the line.** Words in a ref leak: one ref's "Honestly, Potter" and another's "Ooh, what's that?" were
   spoken again in shots meant to be silent. Choose a stretch with no names and no catchphrase.
4. **Room tone either side:** a little quiet (a quarter to a third of a second) before and after the speech, and a
   margin before anyone else's next sound.
5. **Fade the edges:** a very short fade in, a slightly longer fade out (about a tenth of a second), so nothing clicks.
6. **Export WAV** at the clip's own sample rate, named `<Name>_voice_EN.wav` (or `_tearful`, `_angry`...).
7. **Listen back** end to end: only their words, nothing clipped, no other voice.

Any audio editor works. Audacity (free) opens the audio of video files once its free FFmpeg add-on is installed:
select, trim, fade in, fade out, export WAV. A video editor works too: cut the region, export the audio only.

**One register per ref.** A calm read pulls every line calm. If a character must cry or shout convincingly, cut a
second ref from a take where they do.
