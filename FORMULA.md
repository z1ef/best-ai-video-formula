# Best AI Video Formula for Animation — Lock Character, Sound & Quality

The entry text (`main.py` writes it to `/output/entry.txt`, 976 characters,
inside the competition's 1000-character gate):

```
LOCK FORMULA.
TOOLS: Runway Gen-4 + ElevenLabs v3 + CapCut.
CHARACTER (verbatim every scene): "Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D, soft warm light." Seed 424242. Ref: Milo front 3/4, 1024px, first frame every scene, IPAdapter 0.65.
TEMPLATE: [CHARACTER]+[ACTION]+[LIGHT]+[CAMERA]+[STYLE: 9:16, 24fps].
SETTINGS: 768x1344, 5s/scene, motion 4/10, CFG 7.5, 30 steps.
SOUND: Milo=ElevenLabs "Warm Male", pitch -8%, speed 0.95x, same voice ID. Rain -18dB, piano 72BPM C major, meow at 0:02. Mix: voice -6dB, SFX -12dB, music -20dB, master -14 LUFS.
SCENES: 1) Milo walks in rain, lantern unlit, dolly-in. 2) Lantern ignites gold, rain turns to sparkles, static wide. 3) Milo shares light with friends under one umbrella, push-in.
WORKFLOW: 1 sheet+ref 2 generate 3 voice+SFX 4 edit+LUT "Warm Gold" 5 QC, repeat.
CARRYOVER: last frame of N = first frame of N+1; same seed, sheet, voice, LUT. QC eyes, scarf, voice; drift -> regen at motion 3/10.
```

## How to rerun it tomorrow

1. **Character sheet first.** Write the one-sentence sheet above and the
   reference portrait (Milo front 3/4, 1024px) before generating anything.
   Never reword the sheet between scenes — copy-paste it verbatim.
2. **Fix the seed.** Seed `424242` in every generation call. A changed seed
   is a changed cat.
3. **Generate scene by scene.** Use the template
   `[CHARACTER]+[ACTION]+[LIGHT]+[CAMERA]+[STYLE]` with the settings
   (768×1344, 5 s, motion 4/10, CFG 7.5, 30 steps). Feed the reference
   portrait as the first frame (image-to-video, IPAdapter 0.65).
4. **Chain the scenes.** Export the last frame of scene N and use it as the
   first frame of scene N+1. This is what keeps the rain, the light and
   Milo's position continuous.
5. **Sound in one pass.** Record all of Milo's lines with the same ElevenLabs
   voice ID first, then lay the bed under it: rain loop at −18dB, piano at
   72 BPM in C major, one meow SFX at 0:02 of each scene. Mix to the fixed
   levels and master at −14 LUFS.
6. **One LUT, one edit.** Apply the `Warm Gold` LUT to every scene in CapCut
   before export, so the grade cannot drift scene to scene.
7. **QC the three locks.** After each scene, check eyes, scarf and voice.
   If any one drifts, regenerate that scene at motion 3/10 — same seed,
   same reference, same sheet. Do not "fix it in the edit".

## Why these numbers

- **Motion 4/10:** high enough for walking and rain, low enough that the
  scarf and face do not morph between frames. Drifted scenes drop to 3/10.
- **5 s per scene:** short enough that a single generation holds its
  composition; longer clips drift.
- **CFG 7.5 / 30 steps:** strong enough to obey the character sheet, loose
  enough not to bake in artifacts.
- **IPAdapter 0.65:** the reference steers the face without freezing the
  pose — below 0.5 the cat changes, above 0.8 every scene looks traced.
- **72 BPM C major piano:** slow, warm, and key-stable across scenes, so the
  score never fights the rain bed.
- **−14 LUFS master:** the loudness target for short-form video; dialogue
  stays intelligible over rain and music at the fixed mix levels.
