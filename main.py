"""Write the Same Face image-formula entry to /output/entry.txt.

Deterministic, stdlib only. One reusable formula under the 1000-char
gate: verbatim face/style/light locks, named slots with defaults,
the same character in three scenes, and a pass/fail checklist.
"""

import os

ENTRY = """SAME FACE — paste A+B verbatim, vary {slots} only.
A FACE Mara Venn, 34: long oval face, high cheekbones, wide-set almond amber eyes, straight thick brows, small nose-bridge bump, full lower lip, nose freckles, mole left jaw, chin-length copper bob, centre part behind ears.
B STYLE+LIGHT matte gouache, dry-brush grain, ochre/teal/cream only; soft 3200K key camera-left at 45°, teal rim right, low contrast, teal-brown shadows, never black.
TEMPLATE A+B+{scene}+{pose=3/4, chin level, eyes to camera}+{wardrobe=cream coat, teal scarf}+{camera=eye-level close-up, 85mm}; negative: new face/age/hair/palette/light, photorealism.
SCENES (A+B fixed): 1) rainy tram stop, wet ticket. 2) dawn bakery, flour sleeve, warm loaf. 3) dusk rooftop, watering tomatoes.
REUSE rewrite A once per character; freeze B/defaults for the set.
CHECK reject any fail: mole/amber eyes/part/bob exact? key left, rim right? palette+grain held, no black creep? likeness matches scene 1, hands natural?"""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
