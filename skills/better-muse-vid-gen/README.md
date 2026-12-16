# Better Muse Vid Gen

A skill that makes AI video generation in Muse feel directed, not random.

Instead of letting the model improvise, the AI must plan the whole video
first — full script, timing for every beat, and camera movement (運鏡)
for every shot — then generate, chain, merge, and check the result
before delivering.

## What it does

- **Whole script first** — exact dialogue (no NPC talk), timing per beat,
  camera movement per shot, shown for approval before generating
- **Character sheet** — no reference image? The AI asks first, then makes
  front / side / back views plus voice, outfit and character info
- **Pronunciation & voice consistency** — short lines, language + accent
  named, pronunciation guides, same voice for a character in every part
- **Longer than 10 seconds** — builds ~10s parts chained by
  image-to-video (last frame + text prompt) and merges them into one file
- **Continuity** — same character, same place, glasses stay on;
  unless the user wants changes (e.g. changing clothes), then it follows
  the user, not the rules
- **Captions only if asked** — never added by default
- **Loop ending** — asks the user when a loop is feasible, never assumes
- **Seedance-style natural look** — lighting + style anchors, slow
  continuous motion, micro-expressions, ambient sound
- **End check** — verifies the character is the same person and the
  place is correct before delivering; unclear anything = ask, don't guess

## Install

Clone this repo into your Muse custom-skills folder:

```bash
git clone https://github.com/realyoking/Better-Muse-Video-Generate-Skill.git \
  ~/workspace/custom-skills/better-muse-vid-gen
```

Or download the zip, unzip it, and put the `better-muse-vid-gen/`
folder in the same place. No build step — the scripts in `scripts/`
only need `ffmpeg` on your PATH.

## Usage

Just ask Muse to make a video. The skill triggers on any AI video
request and will:

1. Ask about anything unclear instead of guessing
2. Show you the full script — timing + camera movement per shot —
   for approval
3. Generate, chain and merge the parts
4. Check character and place consistency before delivering

## Philosophy

User requests override every default. Rules are tools, not a cage —
apply them flexibly （靈活變通）.

## Structure

- `SKILL.md` — the main workflow the AI follows
- `references/` — camera vocabulary, prompt templates, pronunciation
  and natural-look guides the AI reads when needed
- `examples/` — a full timed script and a character sheet template
- `scripts/` — working ffmpeg helpers: extract last frame, merge parts,
  burn captions, extract check frames

## Author

**Realyoking**
- GitHub: https://github.com/Realyoking
- X: https://x.com/realyoking
- Web: https://realyoking.bond
