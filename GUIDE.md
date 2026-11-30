# Do The Do (@dothado) — production guide

Channel: illustrated story videos, "stories that shock you down the spine". Engine: `web/ink.js` (code-drawn, free). Every story is ORIGINAL fiction written by us
(never copy a real Reddit post; inspiration from common situations is fine). Formats: AITA-style verdict stories, revenge/karma, family/inheritance/wedding drama,
workplace, neighbours, secrets, creepy-but-not-gory, unbelievable coincidences. No real tragedies with real victims, no gore, no real named private people.

## Topic variety (owner rule, 2026-11-29)
Topics must be DYNAMIC and cover every part of life — never lean on the same device (no more "phone screen / group chat / text message" stories as the hook or
the payoff; at most 1 in 5 stories may use a phone at all). Before writing, read the last 8 LOG entries and pick a life area NOT used in them. Rotate through:
school & teachers · college & roommates · first jobs & bosses · small business & customers · money, debt & lending · dating & first dates · marriage & in-laws ·
pregnancy & parenting · kids & babysitters · siblings & twins · grandparents & elder care · friendships & betrayal · neighbours & HOAs · landlords & tenants ·
travel, flights & hotels · restaurants & service jobs · weddings & funerals · inheritance & wills · medical & hospitals (no gore) · pets & vets · cars & road
trips · sports & gyms · holidays & seasons · moving house & strangers · small towns & secrets · old letters, lost items & long-hidden truths · strangers' kindness.
Stories should feel almost real: specific, ordinary details (a name, a town-sized place, a price, a time of day), believable people on both sides, one
moment that turns everything. Still always original fiction by us.

## What makes it work (from the reference videos we studied)
- HOOK: no title card. Frame 1 = the inciting moment; first spoken words within 0.3 s. The first line states the shocking premise ("My mom sold my wedding dress… to my sister.").
- CUTS: a new shot for EVERY phrase (every 1.5–2.5 s, ~20–25 shots per 40 s Short). Vary angles constantly:
  wide establishing → medium two-shot → face close-up (reaction) → extreme close-up (eyes) → insert (object: envelope, phone, money, clock, dress) → over-the-shoulder (otsHead prop) → back to faces.
  Every shot slowly pushes in (cam from→to, zoom +6–12%). Shake on shocks.
- DEFAULT LOOK (approved by the owner 2026-11-29): "style": "stick" — clean black ink stick figures with big expressive faces on warm paper with a faint
  grid; backgrounds are washed automatically to pale line art; props stay softly coloured so key objects pop; red is the accent colour. Always set
  "style": "stick" (build.py defaults to it). Expressions carry the emotion — pick a strong expr for every character in every shot (shock, smug, angry,
  sad, cry, happy, scared, disgust). Keep the old full-colour teal/orange look ("style": "color") only if the owner asks for it.
- VOICE: narrator = voice E: {"af_heart": 0.5, "af_nicole": 0.5}, speed 1.24, pitch -0.6. Characters' quoted lines use who "h" ({"af_bella":0.7,"af_sarah":0.3}, speed 1.2, pitch +0.8) or another blend for male characters
  (e.g. {"am_michael":0.6,"am_onyx":0.4}).
- SMOOTH NARRATION (most important audio rule): the build reads every stretch of the same speaker as ONE continuous take ("flow", on by default), so the
  voice keeps its intonation across lines like someone telling the story, not reading a list. Never re-enable per-line or per-word synthesis, stress
  splitting, fake breaths or per-line speed changes — those cause the choppy "being told what to read" sound. To make it flow: write lines as parts of
  natural spoken sentences (a line may end with a comma and continue in the next line); use punctuation, not settings, for rhythm. Long dead air is
  trimmed to ~0.3 s automatically. Only the line mood "reveal" (or "pause": secs) opens a deliberate beat before a big reveal — max 2 per Short.
  "new_take": True on a line starts a fresh take (only for a real scene change). After building, listen-check by numbers: no gap inside a take over 0.6 s.
  Gaps: 0.26 s after sentences, 0.14 s after commas. Short punchy phrases (3–8 words).
- SOUND: music_style "cine" (dark bed + heartbeat), music drops out before every "reveal" line, "hit" sfx on the biggest reveals, ambience + foley are automatic.
- CAPTIONS: 2–3 words, hand-lettered Caveat in dark ink on a paper chip, lower third (automatic; long phrases auto-shrink). Mark key words with "hi" (red text + yellow marker).
- ENDING: a twist / payoff, or the verdict card ("WHO'S WRONG?" + 3 options + "COMMENT YOUR VERDICT 👇") for AITA stories. Alternate the two.

## Shorts (vertical, 35–55 s)
Copy the structure of `stories/dress.py` (first person + verdict) or `stories/the_will.py` (third person + twist). 16–22 lines, each with its own `shot`.
Assets: characters (`CAST` dict: skin, hair short/long/bob/bun/wavy/curly/grey/bald/spiky/ponytail, hairColor, outfit tshirt/hoodie/shirt/suit/blouse/gown/overalls/apron,
outfitColor, glasses, earrings, beard, mustache, age "old", veil, hat cap/cowboy), expressions (neutral happy shock scared angry sad smug cry disgust), poses (down crossed point
phone face shrug fist hips hold wave mouth), backgrounds (living dining bedroom kitchen church street house office lawoffice vault phone plain), props (dress phoneHand money
envelope bill clock otsHead boxes), extras: thread (text messages), flags (🚩 counter), verdict. ADD at least one new prop or background to web/ink.js per video when the story needs it.

## Long-form (landscape: "landscape": True, 6–10 min)
- Sunday "Court Session": 5–6 verdict stories back to back (can be extended versions of the week's Shorts + new ones), each ending with its own verdict, host-style bridges between stories.
- Thursday "The Saga": one long story told fully in chapters (setup, escalation, twist at the middle, payoff, update), 150–250 lines.
- In landscape the visible world is ~1500 wide × 844 tall at zoom 1.0: frame faces with zoom 1.4–2.0, wides at zoom 1.0 centred ~y 1150.

## Always
1. `python stories/<slug>.py` → `python -m sf.render stories/<slug>.json --sheet` → Read the sheet → fix off-frame/hidden/faceless/wrong-emotion shots → repeat.
2. Render, then compress: `ffmpeg -i out/X.mp4 -c:v libx264 -preset veryfast -b:v 6M -maxrate 8M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart out/X_c.mp4`.
3. Look at 6 frames from the final MP4.


## Hashtags (owner rule: ALWAYS relevant hashtags on every post)
- Shorts: 6–7 in the description, last line. Always #storytime #redditstories #shorts, then 3–4 that name THIS story's actual subject
  (e.g. #thanksgiving #grandma #wedding #inheritance #roommate #karma #aita #familydrama). Never generic filler (#viral #fyp #trending).
- Long-form: 5–6, always #storytime #redditstories, then story-specific ones.
- If the story is tied to a season, holiday or current trend, include that tag (e.g. #thanksgiving, #blackfriday, #christmas).
- Tags field: 10–15 specific search phrases matching the story (characters, setting, conflict), plus "stickman story".
