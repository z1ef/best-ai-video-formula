#!/usr/bin/env python3
"""Best AI Video Formula for Animation — Lock Character, Sound & Quality.

Writes the formula to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The formula is a complete, rerunnable recipe: prompt template, workflow,
tool chain and exact settings, with three locks — character (sheet + fixed
seed + reference image), sound (one voice per character + sound design +
music plan) and quality (resolution + one style + motion settings) — applied
scene by scene to "Milo the Orange Cat and the Rain Lantern", and a
carryover rule that keeps every scene consistent with the last.

The entry text is at most 1000 characters (the competition gate); it is
written verbatim and deterministically, so two runs produce identical bytes.
"""
import os

ENTRY = """LOCK FORMULA.
TOOLS: Runway Gen-4 + ElevenLabs v3 + CapCut.
CHARACTER (verbatim every scene): "Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar 3D, soft warm light." Seed 424242. Ref: Milo front 3/4, 1024px, first frame every scene, IPAdapter 0.65.
TEMPLATE: [CHARACTER]+[ACTION]+[LIGHT]+[CAMERA]+[STYLE: 9:16, 24fps].
SETTINGS: 768x1344, 5s/scene, motion 4/10, CFG 7.5, 30 steps.
SOUND: Milo=ElevenLabs "Warm Male", pitch -8%, speed 0.95x, same voice ID. Rain -18dB, piano 72BPM C major, meow at 0:02. Mix: voice -6dB, SFX -12dB, music -20dB, master -14 LUFS.
SCENES: 1) Milo walks in rain, lantern unlit, dolly-in. 2) Lantern ignites gold, rain turns to sparkles, static wide. 3) Milo shares light with friends under one umbrella, push-in.
WORKFLOW: 1 sheet+ref 2 generate 3 voice+SFX 4 edit+LUT "Warm Gold" 5 QC, repeat.
CARRYOVER: last frame of N = first frame of N+1; same seed, sheet, voice, LUT. QC eyes, scarf, voice; drift -> regen at motion 3/10.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Why the assert: the competition gate accepts only 1-1000 chars, and
    # the formula text is fixed — if a later edit ever pushes it past the
    # gate the entry would silently score zero, so fail loudly instead.
    assert 1 <= len(ENTRY) <= 1000, f"formula is {len(ENTRY)} chars, gate is 1-1000"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads /output as another user: the file must be readable
    # by everyone (0644), not just its owner.
    os.chmod(out_path, 0o644)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
