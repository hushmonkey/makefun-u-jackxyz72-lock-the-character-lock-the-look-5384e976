# SPDX-License-Identifier: MIT
import os
ENTRY = "Reusable lock: CHAR SHEET (front/back/side, 3 faces) -> anchors list (face,hair,outfit,palette,build). PROMPT:`[anchors] [action] [35mm slow orbit] [soft key light] [style: clay-3D] NEG:[identity swap,wardrobe change]`. LOCK seed+ref+LoRA/adapter constant; match wardrobe/props/bg across cuts. VOICE: single profile (pitch, timbre, pace), lines max 7s, lip-sync mouth pass on close-ups, ambience under, music/SFX on cue. QC: 2x upscale, frame interp, artifact/flicker cleanup, 1080p export. TROUBLESHOOT: drift=re-anchor; flicker=temporal; lip-off=split line shorter."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(ENTRY)
