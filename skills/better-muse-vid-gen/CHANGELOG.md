# Changelog

## 1.0.0 — 2026-12-12

First release by Realyoking.

- Whole script first: dialogue, timing per beat, camera movement （運鏡） per shot
- Character sheet offer when no reference image is provided
  （正面 / 側面 / 背面 + voice, outfit and character info)
- Pronunciation direction and character voice consistency （聲音一致）
- Videos over 10s: ~10s parts chained by image-to-video
  (last frame + text prompt), merged into one file
- Captions only when the user asks; user requests override defaults;
  rules applied flexibly （靈活變通）
- Loop ending: ask the user when feasible, never assume
- Seedance-style natural look: lighting + style anchors, slow motion,
  micro-life, ambient sound
- Mandatory end check: same character, correct place
- Unclear anything: ask the user immediately, do not generate on a guess
- Pro structure: references/, examples/, working ffmpeg scripts/
