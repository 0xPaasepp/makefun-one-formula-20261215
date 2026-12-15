"""One Formula, Same Face: a reusable AI image recipe.

Writes one formula to /output/entry.txt and prints it. The formula
locks a face (block A) and a style plus light (block B) as text to
paste verbatim into every render, so only the named slots change.
It then proves the lock on one character across three scenes and
ends with a pass/fail checklist for likeness, light and palette.
"""

import os

ENTRY = (
    "ONE FORMULA, SAME FACE: paste A+B verbatim; change only {slots}.\n"
    "A FACE: Mara Vale, 34, oval face, close-set almond hazel eyes, "
    "straight dark brows (left split by 4mm scar), narrow nose, full "
    "lower lip, chin cleft, mole below right mouth, olive skin, pores, "
    "center-part black bob to jaw.\n"
    "B STYLE/LIGHT: matte 35mm photo, teal+amber, fine grain, soft key "
    "camera-left 45°, warm 3200K rim behind-right, no gloss/neon/text.\n"
    "TEMPLATE: [A]+[B]+{scene=rainy cafe}{pose=seated, eyes to lens}"
    "{wardrobe=rust coat}{camera=85mm f/2.8 close-up}; same seed/face-ref. "
    "Negative: aged/different face, new moles, plastic skin, extra fingers.\n"
    "SCENES (A+B fixed): 1 cafe, rust coat; 2 night tram, navy coat, "
    "gripping rail; 3 rooftop, cream sweater, wind lifts bob ends only.\n"
    "CHECK pass=all yes: scar+mole+cleft? close-set hazel eyes? jaw bob, "
    "center-part? key left, warm rim right-back? teal/amber matte grain, "
    "pores? 5 fingers, no text? Any no: reject, fix failed slot only, "
    "never A/B. Replace A = reuse any character."
)

OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1 to 1000 chars, got %d" % len(text))
    for marker in ("A FACE", "B STYLE/LIGHT", "TEMPLATE", "SCENES", "CHECK"):
        if marker not in text:
            raise ValueError("entry is missing section %s" % marker)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        if handle.read() != text:
            raise ValueError("written entry does not match the formula")
    print(text)


if __name__ == "__main__":
    main()
