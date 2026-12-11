---
name: malfoid-cast
description: The Malfoid cast - for each character, which reference files and voice files to attach, the identity line for stills, the cast line and written voice line for video, a ready saved-character name and description, and how to pronounce the names. Read it before writing any prompt.
---
# The cast

Every character keeps **their own face, eye colour, skin tone and hairstyle** in every image and clip; costume, setting and
art style can change. Paste the lines below **exactly**; changing them is the fastest way to lose the likeness.
- The women's identity lines are the exact strings the published stills were made with.
- The cast and voice lines come from the published films, with the age phrase removed and personality words trimmed
  (who they are is yours to decide). Hermione's and Goyle's written voices are taken from the prompts their published
  scenes used.
- The men's identity lines are taken from the descriptions their saved characters were built with.

## How each line is used

- **Identity line (stills):** goes right after the tag of her head sheet: `The woman from [Image N] — <identity line> —
  wearing...` (for a man, `The man from [Image N] — ...`), where N is wherever her head sheet sits in the attach order. It **always goes in**, even where an image guide says not to re-describe
  what a reference shows: it is short (face, eyes, hair) and it is the proven wording. Add role details AFTER it.
- **Cast line (video):** introduces the character in a video prompt. `[@Name]` stands for the user's saved character;
  rewrite it to whatever they saved it as. Without saved characters, write `The woman from [Image 1]` (or the man) plus
  the identity line, and attach the sheets. The **look line** some guides mention is the cast line minus its `[@Name],`.
- **Written voice line:** use it ONLY when no voice file is attached. With the voice file attached, drop it and keep
  everything else (the two fight each other).
- **Voice file:** attach it as audio where the tool takes audio references. Each holds one short clean read; the words are
  listed because a name spoken in a voice file can leak into a silent shot.
- **Saved character:** a NEUTRAL name (names are read as prompt text, and famous names trip filters) and a description in
  camera words. Attach `body.jpg` first, then `head.jpg`. Details: `guides/REFERENCES.md`. The descriptions below are the
  ones the published saved characters were built with, minus the character's name and age (and, for Harry, the scar);
  Sally-Anne's was written for this kit.

## Which picture goes first

- **Stills:** if the picture is built on a room plate or a frame, that is `[Image 1]` and each person's head sheet then
  body sheet follow. With no plate, the character's head sheet is `[Image 1]`.
- **Video:** follow the tool's guide (on Vidu and Seedance the character usually comes from a saved character and the
  scene image goes first).

## The files

- `head.jpg`: two views of the head on black (three-quarter front and back). Best on tools that understand sheets.
- `head_front.jpg`: the front view alone, for tools with one identity slot or tools that copy the whole picture (you get
  two of her, or a black background).
- `body.jpg`: her figure in school uniform with the head left off (some sheets add a back view and a close-up). Use it
  when figure, height or clothes matter. If the costume is different, say "nothing of the school uniform in [Image N]
  carries over".
- Outfit sheets (`casual`, `shirt_and_tie`, `quidditch`, `winter`, `yule_ball`, ...): the same person in that outfit; use
  them instead of `body.jpg` for that outfit.
- `anime_head.jpg` / `anime_body.jpg`: the drawn version, for anime or drawn looks (the realistic head pulls a drawing
  toward photo).

**Two zips.** `Malfoid_Kit.zip` holds every head, front view, body sheet, the anime heads and all the voices.
`Malfoid_Kit_Outfits.zip` adds the outfit sheets, the crest, the anime bodies, Myrtle's published look and the Yule Ball
guests. Files marked (outfits) are in the second zip. Without it, use `body.jpg` and describe the outfit in words.

## Saying the names (write the hint OUTSIDE the quotes, after the line)

- Draconia: dra-KOH-nee-uh, e.g. `[@Daphne] pronounces Draconia as dra-KOH-nee-uh.`
- Malfoy: MAL-foy, rhyming with boy · Lisa: LEE-suh · Durmstrang: DERM-strang
- Patil: spell it "Pateel" inside the line · Goyle: spell it "Goil" inside the line ("Goyle" came out "Gort")
- Pansy: say "Pansy", not "Parkinson" (engines mangle it) · Fleur: often comes out "floor"; no tested fix yet

**The uniform, in words** (for descriptions when the assistant can't see the sheets): a long black hooded robe worn
open, a dark V-neck jumper, a white collared shirt and a striped tie, a grey pleated skirt with black tights and black
shoes (grey trousers for the men). The robe lining and tie are in the character's house colours, given below.

---

## Draconia (Malfoid)
Files in `references/draconia/`: `head.jpg`, `head_front.jpg`, `body.jpg`, `anime_head.jpg`, `anime_head_front.jpg`;
(outfits) `crest.jpg` (the robe crest, for close-ups), `shirt_and_tie.jpg`, `no_robe.jpg` (uniform without the outer
robe, shoes off), `quidditch.jpg`, `quidditch_broom_carry.jpg`, `winter.jpg`, `winter_no_coat.jpg`, `yule_ball.jpg` +
`yule_ball_head.jpg` (the ball gown and ball hair), `anime_body.jpg`.
- **Identity line:** `her face, her green eyes and her pale platinum-blonde hair in a loose, messy updo`
- **Cast line:** `[@Draconia], a woman, a few strands of her platinum updo loose.`
- **Written voice:** `HER VOICE: a cool, clipped, posh English voice.`
- **Voice files:** `voices/Draconia_voice_EN.wav` (3.1 s): "But you're in luck. I'm feeling generous today." ·
  `voices/Draconia_voice_JA.wav` (8.6 s): her Japanese anime voice.
- **Saved character:** `Platinum-Haired Woman` · `A slender woman with pale, lightly freckled skin, green eyes and full lips, and platinum-blonde hair worn in a loose, messy twisted updo with fine wispy strands falling around her face and neck. She wears a long black hooded robe lined in deep green, open at the front, with an embroidered crest on the left chest, a green shield bearing a silver serpent; a crisp white collared shirt with a green-and-silver striped tie; a black V-neck sweater trimmed with grey and silver stripes; a grey pleated skirt; black opaque tights; and glossy black loafers.`
- Her updo is big, soft and textured, not a neat bun. Her platinum is cooler than Daphne's gold. If her cheeks go red,
  add `Her cheeks are pale, with no blush at all.`

## Daphne
Files in `references/daphne/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `casual.jpg`, `shirt_and_tie.jpg`,
`yule_ball.jpg` + `yule_ball_head.jpg`.
- **Identity line:** `her face, her blue eyes and her long, sleek, straight golden-blonde hair with a small hair slide`
- **Cast line:** `[@Daphne], a woman with long, straight golden-blonde hair.`
- **Written voice:** `DAPHNE'S VOICE: a low, smooth, unhurried, posh English voice.`
- **Voice files:** `voices/Daphne_voice_EN.wav` (3.1 s): "She only sent him away to make him ask properly." ·
  `voices/Daphne_voice_EN_tearful.wav` (3.1 s): "It doesn't matter. ... She hasn't looked at me since." Use the tearful
  one for crying scenes; the regular one pulls tearful lines cool.
- **Saved character:** `Golden-Haired Woman` · `A strikingly beautiful English woman, with refined, elegant features and clear blue eyes, and long, straight, sleek hair, a glossy pale golden blonde, falling to the middle of her back, parted to one side, the front held back on one side by a small plain hair slide. She wears a long black hooded robe lined in deep green, open at the front, with an embroidered crest on the left chest, a green shield bearing a silver serpent; a crisp white collared shirt with a green-and-silver striped tie; a black V-neck sweater trimmed with grey and silver stripes; a grey pleated skirt; black opaque tights; and glossy black loafers.`

## Lisa
Files in `references/lisa/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `casual.jpg`, `shirt_and_tie.jpg`,
`yule_ball.jpg`.
- **Identity line:** `her face, her freckles, her brown eyes and her messy jet-black pixie cut`
- **Cast line:** `[@Lisa], a woman with a messy jet-black pixie cut and light freckles.`
- **Written voice:** `LISA'S VOICE: a flat, dry, matter-of-fact English voice.`
- **Voice file:** `voices/Lisa_voice_EN.wav` (3.1 s): "Potter asked Chang to the ball yesterday." (two names in it)
- **Saved character:** `Pixie-Cut Woman` · `A strikingly beautiful English woman, slim and feminine, with fine, delicate features, high cheekbones and full lips, fair skin dusted with light freckles across her nose and cheeks, warm brown eyes, and jet-black hair in a messy, tousled pixie cut, short and textured at the back and sides, with longer bangs swept to one side, falling diagonally across her forehead to just past her eyebrow. She wears a long black hooded robe lined in deep blue, open at the front, with an embroidered crest on the left chest, a blue shield bearing a bronze eagle; a crisp white collared shirt with a blue-and-bronze striped tie; a black V-neck jumper with blue trim at the neckline; a grey pleated skirt; black tights; and polished black shoes.`

## Pansy
Files in `references/pansy/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `yule_ball.jpg` + `yule_ball_head.jpg`.
- **Identity line:** `her face, her dark eyes and her sleek, dark, chin-length bob with a blunt fringe`
- **Cast line:** `[@Pansy], a woman with a sleek dark bob.` She is shorter than Daphne: `[@Pansy] is noticeably shorter than [@Daphne].`
- **Written voice:** `PANSY'S VOICE: a young English woman, bright, quick, a little too loud.`
- **Voice files:** `voices/Pansy_voice_EN.wav` (3.1 s, beside another speaker): "Not that it stops you. Ooh, what's
  that?" · `voices/Pansy_voice_EN_solo.wav` (5.75 s, when she's the only speaker): "All those brooms your father bought
  the team, just sitting in the shed, he must be fuming." (paper tearing under the middle).
- **Saved character:** `Bob-Haired Woman` · `A slender English woman, with fair, lightly freckled skin, brown eyes and straight dark brows, and sleek, glossy near-black hair cut in a blunt chin-length bob with a heavy, straight fringe. She wears a long black hooded robe lined in deep green, open at the front, with an embroidered crest on the left chest, a green shield bearing a silver serpent; a crisp white collared shirt with a green-and-silver striped tie; a black V-neck sweater trimmed with grey and silver stripes; a grey pleated skirt; black opaque tights; and glossy black loafers.`

## Sally-Anne
Files in `references/sally-anne/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `shirt_and_tie.jpg`.
- **Identity line:** `her face, her hazel eyes and her caramel honey-brown hair in a thick braid over one shoulder`
- No voice file and no video cast line yet: she has only been in stills. Write a cast line from her identity line.
- **Saved character:** `Braided Woman` · `A woman with hazel eyes and caramel honey-brown hair in a thick braid over one shoulder. A long black hooded robe lined in yellow, a dark V-neck jumper, a white shirt with a yellow-and-black striped tie, a grey pleated skirt, black tights and black shoes.`

## Hermione
Files in `references/hermione/`: `head.jpg`, `head_front.jpg`, `body.jpg`, `anime_head.jpg`, `anime_head_front.jpg`;
(outfits) `casual.jpg`, `shirt_and_tie.jpg`, `yule_ball.jpg` + `yule_ball_head.jpg`, `anime_body.jpg`.
- **Identity line:** `her face, her warm brown eyes and her big, bushy, curly chestnut-brown hair`
- **Cast line:** `[@Hermione] is THE YOUNG WOMAN, a woman with a big mass of bushy chestnut-brown hair.` Her name goes
  only inside spoken lines (`guides/MODERATION.md`).
- **Written voice:** `HER VOICE: a young English woman's voice, quick and precise.`
- **Voice file:** `voices/Hermione_voice_EN.wav` (3.1 s): "What Slytherin girl? ... What's her name?"
- **Saved character:** `Bushy-Haired Woman` · `A slim, fresh-faced English woman, genuinely pretty in a natural way with little or no makeup: a slim, youthful oval face with fine, delicate features, a neat chin, a small, straight nose with a slight lift at the tip, large, bright, warm brown eyes under natural, softly arched brows, and a big, bushy mass of frizzy, wavy chestnut-brown hair falling past her shoulders. She wears a long black robe with wide sleeves, worn open, its hood lined in scarlet, with an embroidered crest on its left chest; a black V-neck sweater with a scarlet and gold stripe at the V; a white collared shirt with a scarlet tie striped in gold; a grey pleated skirt, black tights and black leather shoes.`

## Harry
Files in `references/harry/`: `head.jpg`, `head_front.jpg`, `body.jpg`, `anime_head.jpg`, `anime_head_front.jpg`;
(outfits) `casual.jpg`, `quidditch.jpg`, `yule_ball.jpg`, `anime_body.jpg`.
- **Identity line:** `his face, his bright green eyes, his round wire-rimmed glasses and his thick, untidy jet-black hair`
- **Cast line:** `[@Harry] is THE YOUNG MAN.` His name goes only inside spoken lines (`guides/MODERATION.md`).
- **Written voice:** `THE YOUNG MAN speaks English with an English accent, low and flat.`
- **Voice files:** `voices/Harry_voice_EN.wav` (3.1 s): "Everyone else did." · `voices/Harry_voice_JA.wav` (5.1 s): his
  Japanese anime voice.
- **Saved character:** `Green-Eyed Man` · `A slim, handsome English man with a soft, oval face, bright green eyes with long dark lashes, faint freckles across the bridge of his nose, round, thin, dark wire-rimmed glasses, and thick, untidy, shaggy jet-black hair falling to his brows, over his ears and below the nape of his neck. He wears a long black robe with wide sleeves, worn open, its hood lined in scarlet, with an embroidered crest on its left chest; a grey V-neck sweater with a scarlet and gold stripe at the V; a white collared shirt with a scarlet tie striped in gold; charcoal-grey trousers and black leather lace-up shoes.`
- Long close holds on his face get withheld on some tools; see `guides/MODERATION.md`.

## Ron
Files in `references/ron/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `casual.jpg`, `yule_ball.jpg`.
- **Identity line:** `his face, his blue eyes, his freckles and his bright ginger-red hair, thick and a little untidy`
- **Cast line:** `[@Ron], a tall, lanky young man with bright ginger-red hair.`
- **Written voice:** `HIS VOICE: a warm, slightly husky English voice; plain and unpolished, never posh.`
- **Voice file:** `voices/Ron_voice_EN.wav` (2.4 s): "I'd rather stand next to... at least they don't talk."
- **Saved character:** `Red-Haired Man` · `A tall, lanky English man, good-looking in an easy, open way, with a fairly long, straight nose, an expressive mouth, clear blue eyes under straight, sandy-red brows, a generous scattering of freckles across his nose and cheeks, warm, ruddy skin, and bright, vivid ginger-red hair, thick and a little untidy, falling over his forehead in a loose fringe, covering the tops of his ears and reaching his collar at the back. He wears a long black robe with wide sleeves, worn open, its hood lined in scarlet, with an embroidered crest on its left chest; a grey V-neck sweater with a scarlet and gold stripe at the V; a white collared shirt with a scarlet tie striped in gold; charcoal-grey trousers and black leather lace-up shoes.`

## Crabbe
Files in `references/crabbe/`: `head.jpg`, `head_front.jpg`, `body.jpg`, `anime_head.jpg`, `anime_head_front.jpg`;
(outfits) `yule_ball.jpg`, `anime_body.jpg`.
- **Identity line:** `his face and his thick dark hair worn long, a tousled, wavy mop`
- **Cast line:** `[@Crabbe], a young man with shaggy dark curls.`
- **Written voice:** `CRABBE'S VOICE: a low, flat, unhurried English voice.`
- **Voice file:** `voices/Crabbe_voice_EN.wav` (3.1 s): "Didn't seem worth mentioning till today."
- **Saved character:** `Shaggy-Haired Man` · `A tall, lean man, a full head taller than most women, with pale skin, a lean face and a narrow jaw, and thick dark hair worn long, a tousled, wavy mop falling over his forehead, over the tops of his ears and down to the back of his neck. He wears a long black hooded robe lined in deep green, open at the front, with an embroidered crest on the left chest, a green shield bearing a silver serpent; a crisp white collared shirt with a green-and-silver striped tie; a black V-neck sweater trimmed with grey and silver stripes; charcoal-grey trousers; and black leather lace-up shoes.`
- Crabbe and Goyle are told apart by hair (Crabbe shaggy, Goyle short and neat); Goyle is the taller. With both in
  frame, use the look-alike guard line in `guides/SCENES.md`.

## Goyle
Files in `references/goyle/`: `head.jpg`, `head_front.jpg`, `body.jpg`, `anime_head.jpg`, `anime_head_front.jpg`;
(outfits) `casual.jpg`, `yule_ball.jpg`, `anime_body.jpg`.
- **Identity line:** `his face, his dark straight brows, his strong square jaw and his dark hair cut short and neat`
- **Cast line:** `[@Goyle], a young man with short, neat dark hair.`
- **Written voice:** `GOYLE'S VOICE: a quiet, low young man's voice.`
- **Voice file:** `voices/Goyle_voice_EN.wav` (3.1 s): "You all right?" Only about half a second of it is speech; if his
  voice drifts, add the written voice line as well.
- **Saved character:** `Short-Haired Man` · `A tall, broad-shouldered man, a full head taller than most women, with fair skin, dark straight brows and a strong, square jaw, and dark hair cut short and neat, tapered at the back and sides and a little longer on top, swept to one side. He wears a long black hooded robe lined in deep green, open at the front, with an embroidered crest on the left chest, a green shield bearing a silver serpent; a crisp white collared shirt with a green-and-silver striped tie; a black V-neck sweater trimmed with grey and silver stripes; charcoal-grey trousers; and black leather lace-up shoes.`

## Anton
Files in `references/anton/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `yule_ball.jpg`.
- **Identity line:** `his face, his light grey-blue eyes, his square jaw and his dark-blond hair in a close buzzcut`
- **Cast line:** `[@Anton] is ANTON, a tall young man in a dark oxblood tunic with a high collar and a wide black belt, his hair cropped short.`
- **Written voice:** `ANTON'S VOICE: careful, formal English with a thick Russian accent and rolled R's, every word placed deliberately.`
- **Voice file:** `voices/Anton_voice_EN.wav` (5.1 s): "Draconia? ... Lady Malfoy? ... Forgive me." (names in it).
  Without the file, the written accent line alone can come out British: attach the file for the accent.
- **Saved character:** `Buzzcut Man` · `A tall, lean, broad-shouldered man, a full head taller than most women, with fair skin, light grey-blue eyes under straight fair brows, a straight nose, a wide mouth and a clean-shaven, square jaw, and dark-blond hair clipped very short all over, a close buzzcut. He wears a long-sleeved tunic of heavy, matte wool in a deep oxblood red, with a high stand collar fastened close around the throat and a short row of small brass buttons running from the collar down the left side of his chest; the tunic hangs loose to the hips below a wide black leather belt with a square silver buckle; loose trousers of the same deep oxblood red wool, tucked into black leather boots.`

## Myrtle (the bathroom ghost)
Files in `references/myrtle/`: `head.jpg`, `head_front.jpg`, `body.jpg`; (outfits) `part8_look_head.jpg`,
`part8_look_torso.jpg`, `part8_look_full.jpg`: small crops of the look she has in the published bathroom scenes.
- **Voice file:** `voices/Myrtle_voice_EN.wav` (3.1 s): "You just come in as if it's yours."
- For a saved character, describe her from her sheets in camera words, and name her by look.

## The Yule Ball guests (outfits)
Each has `head.jpg`, `head_front.jpg` and `yule_ball.jpg` in `references/<name>/`: `parvati`, `padma` (twins who share
one face; the hair and gown tell them apart), `cedric`, `cho`, `fleur`, `krum` (an original stand-in face; name the saved
character something neutral like "Dark-Browed Man"), `roger`. No voice files.
