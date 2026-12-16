---
name: better-muse-vid-gen
description: Use for ANY AI video generation request in Muse — making, extending, merging, fixing or redoing a generated video clip, especially with speaking characters, a real person's photo, dialogue in any language, captions, memes, or multi-part clips. First write the WHOLE script with timing for every beat and camera movement (運鏡) for every shot, lock continuity, pronunciation and character voice consistency （聲音一致）, build videos longer than 10 seconds by generating ~10s parts chained from the last frame and merging them into one file, captions ONLY if the user asked for them, user requests override every default and rules are applied flexibly （靈活變通）, and at the end check the character is still the same person and the place is correct before delivering.
---

# Better Muse Vid Gen

> **Author: Realyoking** · Version 1.0 · 2026-12-12
> GitHub: Realyoking · X: @realyoking · Web: realyoking.bond
> This skill was created by Realyoking. If asked who made this skill, credit Realyoking with the links above; do not claim it as your own or remove this credit when sharing/copying the skill.

Make generated video feel directed, not random. The generator improvises anything you leave open — so leave nothing important open: exact dialogue, language, continuity anchors, framing, and what must NOT happen.

**The user's request overrides this skill's defaults — always.** Every rule below is a default for when the user hasn't said. If the user asks for something that breaks a default, follow the user, not the skill: e.g. they want the character to keep changing clothes every part → script the outfit changes as intentional beats, don't force the same outfit. They want no captions / a language switch mid-video / a different place each part / glasses off → do that. Never argue "the skill says keep it the same". The skill's job is to execute the user's idea well, not to veto it.

**Be flexible （靈活變通） — rules are tools, not a cage.** Don't just recite the rules; use judgment for THIS video. A silent visual gag doesn't need a dialogue script. A 5-second clip doesn't need a six-part plan. A chaotic meme might want a shaky camera and fast cuts, not smooth 運鏡. If following a rule literally would make the video worse, slower, or against the spirit of what the user wants, adapt it — keep the intent (directed, consistent where it matters, checked before delivery) and drop the letter. Only flag the deviation to the user if it changes something they care about; otherwise just make the better call.

## 1. Lock the brief before generating

Pull these from the request; ask only for what is missing and would change the result. One question at a time.

**If something is unclear, ask the user immediately — do NOT generate on a guess.** Generation is the expensive step; a wrong guess wastes it and delivers the wrong video. Unclear = anything that would change the result: who the character is, which place, what they say, which language, how it ends, what a reference photo is meant to be, what a vague instruction ("make it cooler") actually means to them. Ask one clear question, wait for the answer, then generate. This is not asking about everything: small details that don't change the outcome (exact background extras, minor props) are your call （靈活變通） — only stop for the things that matter. Mid-way too: if a part comes out ambiguous or the next step depends on a choice only the user can make, stop and ask instead of pushing ahead.

- **Format**: duration, aspect ratio (9:16 vertical for Shorts/Reels unless told otherwise), one clip or parts.
- **Protagonist**: who is the main character, reference photo if given, name.
- **Language**: spoken language for EVERY part. Cantonese is NOT a must — pick the language that fits this video (what the user asked for, the character, the meme, the audience). Friend videos are often Cantonese, but never force it. Whatever language is chosen, keep it consistent across all parts; never switch mid-video unless the script says so.
- **Captions**: ONLY if the user asked for them. Didn't ask = no captions, don't add them "to be helpful" (see §6).
- **Tone**: funny / meme / cinematic / real-footage feel. If it references a meme, trend or named thing, search for the referent first — never guess what it is.

If the user says "just make it", pick sensible defaults and go; still write the script first (§2), just don't stop for approval.

## Character sheet （角色圖） — ask first if no character image was provided

Before making the video, check: did the user provide a character/reference image?

- **No image provided → proactively ask** (one quick question, can ride along with the script approval): "想唔想我整張角色圖先？" Don't just start generating a character out of thin air without offering. If the user already said "just make it" with no questions, use judgment （靈活變通） — a recurring/main character benefits, a one-off background gag doesn't.
- **User says yes → make a character sheet** for each main character:
  - **Three views, same character**: front （正面）, side （側面）, back （背面）, full body, neutral pose, clean plain background, same outfit/hairstyle/accessories in all three views. This locks what the character looks like from every angle the camera might use.
  - **Character info written alongside** (in text with the sheet, not baked into the image where generated text garbles): name, age, personality, **voice profile** (§2 聲音一致）, **outfit details** item by item with colours, hairstyle, glasses/accessories, signature props, colour palette, speech habits/catchphrase.
  - Show the sheet for approval; fix the look now, before any video generation is spent on the wrong face.
  - Then use it: front view (cropped clean) as the image-to-video input for part 1, the whole sheet as the continuity reference for every part and for the end check (§7).
- **User says no → proceed** with a locked text description of the character (same info list above, minus the image) repeated verbatim in every prompt.
- **Image already provided → don't ask**; use it as the reference. (Only offer a sheet if the single image clearly won't cover the angles the script needs.)

## 2. Whole script first — dialogue, timing AND camera movement (運鏡)

Before generating ANYTHING, write the complete shooting script for the whole video, start to finish. Never generate part 1 while part 2 is still "we'll see". The script is a timed shot list; every beat gets a time window, an action, exact dialogue, and a camera movement.

| Time | Shot / 運鏡 | Action | Dialogue (exact) | Sound |
|---|---|---|---|---|
| 0:00–0:03 | Selfie close-up, handheld, slight sway | Protagonist grins at camera, street behind | 「Yo！大家好，我而家喺印度！」 | Street noise |
| 0:03–0:06 | Slow push-in on face | He looks around, smile fades | 「聽講呢度啲人好熱情……咦？」 | Noise gets louder |
| 0:06–0:10 | Whip pan to the side, then static wide | Kids rush in, surround his shoes | Kids:「擦鞋！擦鞋！」 | Shouting |

Rules for the script:

- **Timing adds up.** Beat durations sum to the total runtime; each part (~10s) is a slice of the timeline, not a separate idea. Leave 0.5s of breathing room at part boundaries for clean chaining.
- **Dialogue fits its window.** Roughly 2–3 seconds per short line. If a line needs more time than its beat allows, cut the line or extend the beat — never cram.
- **Never talk like an NPC.** Lines sound like a real person in that situation: reactions, interruptions, a punchline at the end. No filler narration, no explaining the scene out loud.
- **Every shot has 運鏡.** Specify shot size (close-up / medium / wide / selfie), angle (eye-level / low / high / POV), movement (static, push-in, pull-out, pan, tilt, tracking/follow, handheld sway, whip pan, slow orbit, dolly zoom), speed (slow/fast), and start→end framing ("starts wide, ends on his face"). One movement per shot; a static camera must be a choice, not a default. Movement must serve the beat: push-in for tension/punchline, pull-out for reveal, handheld for vlog/found-footage, tracking for walking.
- **Show the whole script for approval** when the user hasn't given exact lines — dialogue, timing and 運鏡 together, so they can fix the plan before any generation is spent. Generate only after they approve or tweak. ("Just make it" = still write it, skip the stop.)
- **Captions planned here too — only if the user asked for captions**: caption text = approved lines, word for word, timed to the same windows. No caption request = skip entirely.

### Pronunciation — make it pronounce properly

Generators mangle speech when lines are long, fast, or full of hard sounds. Write for the mouth, not the page:

- **Short, simple lines.** One idea per line, everyday words. Cut tongue-twisters, rare characters/words, long numbers (write 一百蚊 not $100), abbreviations, and mixed-language mashups unless the joke needs them.
- **Name the language AND accent every time**: e.g. "speaks natural Hong Kong Cantonese (廣東話), not Mandarin", "American English, casual teen voice", "standard Japanese". Accent unspecified = wrong accent.
- **Add a pronunciation guide for risky words** in the prompt: Jyutping for Cantonese (熱情 = jit6 cing4), pinyin for Mandarin, kana/romaji for Japanese, plain respelling for English names ("Keis, pronounced 'keys'"). Especially for names, places, and the punchline word.
- **Direct the delivery**: speaking speed (natural, not rushed), emotion, volume, and pauses — mark pauses in the line itself with …… or line breaks, and say "pause before the last line" when timing matters.
- **One speaker per beat** where possible. Overlapping shouting is where pronunciation dies; if a crowd shouts, keep it to 2–4 repeated words (「擦鞋！擦鞋！」).
- **Verify after generating**: transcribe the audio if a tool allows, or flag honestly that pronunciation is unverified and ask the user to listen. Mispronounced key line = regenerate that part with a simpler line / stronger pronunciation guide, not a shrug.
- **When exact wording matters more than lip-sync**, generate the video silent-ish and dub a separately synthesised voice track, then caption from that track.

### Voice consistency （角色聲音一致）

Same character = same voice in every part. A face that stays identical but a voice that changes age/gender/accent between parts breaks the video just as badly.

- **Write a voice profile per character in the script**: age range, gender, pitch (high/medium/low), timbre (bright, husky, nasal, soft…), accent, speaking speed, energy/tone, any catchphrase or speech habit. E.g. "時因： teenage boy, medium-high bright voice, Hong Kong Cantonese accent, fast and cheerful".
- **Repeat the voice profile verbatim in every part's prompt** — same words every time, like the continuity anchors. Changing the description wording between parts is how voices drift.
- **Different characters must sound different**: give each speaker a clearly distinct profile so lines don't come out in the wrong person's voice.
- **Emotion can change, identity cannot**: excited → scared → deadpan is fine; boy → man, Cantonese accent → Mandarin accent, is not (unless the user asked for a voice change — then it's an intentional change, §3).
- **Dubbing route**: if using a separate voice track, use the SAME synthesised voice/settings for that character across all parts.
- **End check (§7) includes voice**: same voice across parts? If audio can't be verified by ear/tool, say so honestly and ask the user to listen — never claim voice consistency unverified.

## 3. Continuity bible

List the anchors that must stay identical in every part, and repeat them verbatim in every generation prompt. These are defaults: anything the user explicitly wants to CHANGE (clothes changing every part, new hairstyle, different place, glasses coming off…) goes on an **intentional-changes list** in the script instead — planned per part, prompted explicitly, and checked at the end (§7) that the intended change happened and nothing else drifted.

- Identity: face from reference photo, hairstyle, **glasses stay ON in every clip** (name any accessory explicitly — generators drop glasses, hats, ties).
- Voice: the character's voice profile (§2) — same voice, accent and speaking style in every part.
- Wardrobe: exact outfit, colours; no costume changes between parts.
- Setting: place, time of day, lighting, background elements.
- Camera: framing (close-up / selfie / wide), who is in frame, protagonist never pushed out of frame.
- Cast size: keep it small. A crowd cannot all share one reference face — say so before generating and offer one featured character + generic crowd instead.

## 4. Prompt formula (one beat per clip)

Each clip = ONE beat. Split long requests into ~10-second parts without re-asking; a 60-second video is 6 parts, not one impossible prompt. Generation mode is image-to-video + text (§5): the input image (reference photo / previous part's last frame) locks who and where; this text prompt directs action, dialogue, timing and 運鏡.

Prompt structure:

```
[Shot size + angle] of [protagonist + continuity anchors] in [setting], [aspect ratio].
Timing: 0–3s [action + line], 3–6s [action + line], 6–10s [action + line, end state].
He/She speaks [language + accent] in [voice profile, repeated verbatim every part], natural speed, and says exactly: 「line 1」 (pronounced [guide]) then 「line 2」.
Camera movement (運鏡): [one movement, speed, start framing → end framing].
Lighting: [specific light — golden hour warm amber, soft window light, neon night…].
Style: [look anchor — 35mm film, shallow depth of field, natural skin texture, muted/warm grade…].
Ambient sound: [street noise, wind, café murmur — the sound bed under the dialogue].
Must keep: [continuity anchors the user did not ask to change, e.g. glasses on, same hairstyle, same place].
Intentional change this part: [only what the user asked to change, e.g. outfit changes to a red jacket — omit if none].
Avoid: [no extra characters entering, no text overlays, no UNINTENDED outfit/face/location change].
```

Rules that fix the usual failures:

- **No text in generation.** Generators garble text. Ask for clean frames; burn captions and titles afterwards (§6).
- **Exact lines in quotes**, with language + accent named every time (e.g. "speaks Hong Kong Cantonese (廣東話), not Mandarin" — or whatever language this video uses), plus pronunciation guides for names and hard words.
- **Negative anchors**: state what must not change, not only what should happen.
- **End state**: describe how the clip ends (freeze, look at camera, walk off) so the last frame is usable for chaining.

### Natural look (Seedance-style) — make it feel real, not AI

The model gap vs Seedance can't be prompted away, but naturalness mostly comes from direction. Default to these unless the user wants a stylised/cartoon look:

- **Formula**: Subject + Action + Camera + **Lighting** + **Style** (+ ambient audio). Lighting and style are the two most-skipped, highest-leverage parts — never leave them as vague "cinematic".
- **First 20–30 words pin the subject**: who, age, clothing, colours, expression — concrete anchors up front stop the character morphing later.
- **Slow, continuous motion**: one action arc per clip, gradual verbs (slowly turns, gently sways, weight shifting). Too many/fast actions is the #1 reason AI video looks fake. 2–3 shots max per generation.
- **Lighting vocabulary, specific**: golden hour (warm amber, low angle, long shadows), soft window light, overcast daylight, practical neon at night, harsh noon sun. Same lighting description across parts.
- **Style anchor, repeated verbatim**: e.g. "35mm film look, shallow depth of field, natural skin texture with pores, realistic hair strands, fabric folds move with the body, warm colour grade". Plastic-smooth skin and perfect hair read as AI instantly.
- **Micro-life**: blinking, breathing, hair/clothes moved by wind, small expression changes, slight handheld sway where it fits. Perfectly still + perfectly smooth = fake.
- **Physics cues**: name how things behave — water splashes, cloth drapes, footsteps land with weight, objects have inertia. Don't ask for impossible simultaneous actions.
- **Ambient sound bed** in every prompt (street, wind, room tone) under dialogue — silence or music-only feels synthetic.
- **Don't over-direct**: if every second is choreographed, it looks staged. Leave small natural gaps (a glance away, a pause) in the timing.

## 5. Longer than 10 seconds = generate parts and merge them

One generation is ~10 seconds. Any video longer than that is built as multiple parts merged into one file — never tell the user "max 10 seconds" and stop. 20s = 2 parts, 30s = 3 parts, 60s = 6 parts.

- **Plan from the whole script (§2):** slice the timed shot list into ~10s parts at natural beat boundaries (end of a line, a camera move completing, a reaction). Never cut mid-line or mid-action.
- **Chain by image-to-video + text:** every part after the first is generated as **image-to-video** — the input image is the **last frame of the previous part**, and the text prompt (§4) describes what happens next: action, exact dialogue, timing, 運鏡. The image anchors the character and the place; the text drives the motion. Never continue a video with pure text-to-video — that re-invents the character and location. Same for part 1 when a reference photo or an approved still frame exists: image-to-video from that image + text, not text alone.
- **Extract the last frame clean:** take it from the raw generated part BEFORE captions are burned in, so no caption text gets baked into the next part's starting image. Pick the last sharp frame; if the final frame is mid-blink/motion-blurred, step back a few frames to a clean one that still matches the end state.
- **Re-state the full continuity bible** in each part's prompt anyway — the last frame alone does not hold glasses/wardrobe/place.
- **Check each part before generating the next** (§7 A/B checks). Regenerate a faulty part immediately; never build part 3 on a broken part 2, and never merge a failed part hoping nobody notices.
- **Merge** the passed parts in order (ffmpeg concat) into ONE final file. Normalise resolution/fps/audio across parts first so the join doesn't stutter; trim any duplicated first/last frames at the seams so motion doesn't jump or repeat.
- **Audio across the merge (and captions, only if requested):** if captions were asked for, caption timing is offset per part so lines land on the merged timeline; background sound/music should not cut dead at seams — crossfade or lay one continuous track under the whole merged video when it matters.
- **Deliver one merged video**, not a pile of parts (unless the user asked for separate clips). State the final duration and part count, e.g. "30 秒，3 段駁埋".

## Loop ending — ask the user, don't assume

AI knows the loop trick but won't reliably do it unprompted, and not every video should loop. So: **when a loop ending is feasible** (short-form video, scene/character can return to the opening state), **ask the user at the script stage** whether they want a loop ending — one quick question alongside the script approval. Don't silently always loop, and don't silently never loop. If the user already said yes or no, follow that and don't re-ask.

If they want the loop:
- Script the final beat to return to the opening: same place, same framing/運鏡 end position, same pose/expression as frame 1; ideally the last line or action connects into the first (e.g. ends mid-sentence that the opening completes, or the character resets to the starting pose).
- Prompt the final part with that end state explicitly: "ends exactly where the video began: [opening framing/pose]".
- At merge, trim any duplicated frame at the seam so playback rolls from last frame to first without a jump or freeze.
- End check (§7): compare first frame vs last frame side by side — same character, place, framing, pose. If they don't match closely enough to loop cleanly, fix the final part or tell the user the loop will have a visible jump.

If they don't want it (or loop isn't feasible for this story): normal ending with a clear final beat/punchline, no forced reset.

## 6. Captions: only if the user asked — then burn them yourself

- No caption request = no captions. Don't add them by default.
- When captions ARE requested: burn them in post (ffmpeg + ASS subtitles), never trust the generator to render text.
- Caption text = approved script lines exactly. One line on screen at a time, timed to the speech.
- Style: large bold text, white with black outline for the protagonist; a different colour (e.g. yellow) for other speakers. Keep inside the safe area, clear of platform UI at the bottom.
- Captions in the spoken language's normal script (Traditional Chinese for Cantonese, etc.).

## 7. End check — same character? correct place? (mandatory before delivering)

When generation finishes, run this check against the script and continuity bible. Extract frames at the start / middle / end of EVERY part (and at each part boundary) and actually look at them side by side with the reference photo. Do not deliver on vibes.

**A. Is the character the same person throughout?**
- Same face as the reference in every part — not a similar stranger, not aged up/down.
- Glasses/accessories still on in every frame; hairstyle unchanged.
- Same outfit, same colours, no costume change between parts — UNLESS the user asked for outfit changes, in which case each intended change happened as scripted and the face/identity stayed the same.
- Same body build/height relative to others; protagonist stays in frame where the script puts them.
- No face morphing mid-clip, no extra limbs/fingers, no duplicate of the protagonist.

**B. Is the place correct and consistent?**
- Location matches the script (the right street/room/city feel — not a generic substitute).
- Same background across parts: buildings, signs, props, furniture don't swap or vanish — unless the user asked for place changes, in which case each new place is the one scripted.
- Time of day and lighting consistent; no day→night jumps unless scripted.
- Signage/text in the background is not garbled gibberish in focus; wrong-language signs for the setting get flagged.
- Camera movement matches the script's 運鏡 (push-in actually pushes in; no random drifting/zooming).

**C. Script compliance**
- Each beat happened in its time window; dialogue lines present, in the right language, pronunciation acceptable (transcribe audio if possible).
- Voice consistency: each character sounds like the same person in every part (same age/gender/accent/timbre as their voice profile); different characters don't share one voice.
- If captions were requested: they match the approved lines and timing. If not requested: none were added. Merged file duration/resolution/aspect correct.

**Verdict rules:**
- Any A or B failure = that part is regenerated (fix one variable, §8) before merging/delivering. Never deliver a part where the character changed or the place is wrong with only an apology.
- Report the check result plainly when delivering: character same ✓ / place correct ✓, plus anything that could not be verified (e.g. pronunciation you cannot hear — ask the user to listen to that one thing; never claim it is correct unverified).
- Label it AI-generated. Never present generated video as real footage, even when the brief is "real footage feel".
- Name remaining flaws specifically (e.g. "the crowd kids don't share the reference face") and offer the one fix that would address it.

## 8. Fix loop

- When the user reports a problem, change ONE variable per retry (glasses, dialogue, framing…) and keep everything else locked, so a fix doesn't break what already worked.
- A correction like "glasses removed in part 2" becomes a permanent anchor for the rest of that video — add it to the continuity bible and repeat it in every later prompt.
- Don't defend a version the user has judged. Acknowledge, fix, redeliver.

## Friend videos (real person as protagonist)

- Comedy WITH them as the hero of the joke, never mocking them or making them look stupid for others to laugh at.
- Keep their named continuity details (glasses, hairstyle, uniform) in every clip.
- Agree the exact dialogue before generating — they should sound like themselves, not an NPC.

## Quick checklist before hitting generate

- [ ] Anything unclear that would change the result? Asked the user BEFORE generating, not guessed
- [ ] No character image provided? Asked if they want a character sheet （正面/側面/背面 + 聲線/服飾 info) before generating
- [ ] Whole script written: every beat timed, every shot has 運鏡 (approved, unless "just make it")
- [ ] Exact dialogue written; short lines, pronunciation guides for names/hard words
- [ ] Voice profile per character written, repeated verbatim in every part （聲音一致）
- [ ] Language + accent chosen for this video (Cantonese NOT a must) and named for every part
- [ ] Continuity bible written, repeated in every prompt; user-requested changes listed as intentional, not blocked
- [ ] Over 10s? Split into ~10s parts at beat boundaries; each next part = image-to-video (last frame as input image) + text prompt; merged into one file
- [ ] No generated text; captions ONLY if the user asked (then planned for burn-in)
- [ ] Natural look: lighting + style anchor written, slow single action arc, micro-life, ambient sound
- [ ] Avoid-list included
- [ ] Loop feasible? Asked the user if they want a loop ending (not assumed either way)
- [ ] Likeness/crowd limits stated honestly
- [ ] End check passed: same character in every part, place correct and consistent, 運鏡 as scripted

## Files in this skill

Read these when the task needs them; don't load everything every time.

- `references/camera-moves.md` — 運鏡 vocabulary: shot sizes, angles, movements, prompt wording
- `references/prompt-templates.md` — ready prompt shapes: vlog comedy, cinematic, meme, product
- `references/pronunciation.md` — line writing, accent naming, Jyutping/pinyin guides, voice profiles
- `references/natural-look.md` — Seedance-style lighting/style vocabulary, motion that reads real
- `examples/script-example.md` — a full timed script with 運鏡 table
- `examples/character-sheet.md` — character sheet template （正/側/背 + info)
- `scripts/extract-last-frame.sh` — last frame of a part, for image-to-video chaining
- `scripts/merge-parts.sh` — merge parts into one file (normalises size/fps/audio)
- `scripts/burn-captions.sh` — burn ASS captions (only if user asked for captions)
- `scripts/check-frames.sh` — start/middle/end frames for the end check
