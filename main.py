#!/usr/bin/env python3
"""One 30 g inspired-by J'adore kitchen recipe, written deterministically."""

import os
from pathlib import Path

LINES = [
    "Sunlit Bouquet, an original inspired-by J'adore blend (30 g).",
    "Weigh the base first: vanilla 0.55 g, musk 0.65 g, cedar 0.35 g,",
    "blackberry 0.25 g. Heart: jasmine 0.85 g, tuberose 0.55 g, rose",
    "0.45 g, lily-of-the-valley 0.45 g, freesia 0.35 g, orchid 0.25 g,",
    "plum 0.35 g, violet 0.25 g. Top: pear 0.55 g, bergamot 0.45 g,",
    "mandarin 0.45 g, magnolia 0.35 g, peach 0.35 g, melon 0.35 g.",
    "Add perfumer's alcohol 22.20 g. Dissolve base in the alcohol,",
    "swirl in the heart, then the top notes; cap and shake 30 seconds.",
    "Macerate 14 days in a cool dark place, shaking daily, rest 2 days.",
    "Patch-test one drop inside the elbow; wait 24 hours before wearing.",
]


NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
)
GRAMS = (0.55, 0.65, 0.35, 0.25, 0.85, 0.55, 0.45, 0.45, 0.35, 0.25,
         0.35, 0.25, 0.55, 0.45, 0.45, 0.35, 0.35, 0.35, 22.20)

# (note, grams) in the exact order the recipe text must present them:
# base first, then heart, then top. GRAMS above is this sequence plus
# the perfumer's alcohol that follows the top notes.
EXPECTED = (
    # base
    ("vanilla", 0.55), ("musk", 0.65), ("cedar", 0.35),
    ("blackberry", 0.25),
    # heart
    ("jasmine", 0.85), ("tuberose", 0.55), ("rose", 0.45),
    ("lily-of-the-valley", 0.45), ("freesia", 0.35), ("orchid", 0.25),
    ("plum", 0.35), ("violet", 0.25),
    # top
    ("pear", 0.55), ("bergamot", 0.45), ("mandarin", 0.45),
    ("magnolia", 0.35), ("peach", 0.35), ("melon", 0.35),
)


def check(text: str) -> None:
    """Gate self-check: length, every public note, batch adds to 30 g."""
    if not 1 <= len(text) <= 900:
        raise ValueError(f"recipe is {len(text)} characters, gate is 1-900")
    lowered = text.lower()
    missing = [n for n in NOTES if n not in lowered]
    if missing:
        raise ValueError(f"missing public notes: {missing}")
    for word in ("macerate", "patch-test", " g"):
        if word not in lowered:
            raise ValueError(f"missing required element: {word}")
    if abs(sum(GRAMS) - 30.0) > 0.001:
        raise ValueError(f"batch weighs {sum(GRAMS):.2f} g, not 30 g")
    # Tightened: every note must appear with its exact gram amount, in
    # base -> heart -> top order, matching GRAMS (notes then alcohol).
    if tuple(g for _, g in EXPECTED) + (22.20,) != GRAMS:
        raise ValueError("EXPECTED gram sequence does not match GRAMS")
    if sorted(n for n, _ in EXPECTED) != sorted(NOTES):
        raise ValueError("EXPECTED notes do not match the public note set")
    positions = []
    for note, grams in EXPECTED:
        phrase = f"{note} {grams:.2f} g"
        pos = lowered.find(phrase)
        if pos < 0:
            raise ValueError(f"missing exact amount in text: {phrase!r}")
        positions.append(pos)
    if positions != sorted(positions) or len(set(positions)) != len(positions):
        raise ValueError("notes are not in base/heart/top text order")
    sections = [lowered.find(marker) for marker in
                ("base first:", "heart:", "top:", "perfumer's alcohol 22.20 g")]
    if any(pos < 0 for pos in sections) or sections != sorted(sections):
        raise ValueError("base/heart/top/alcohol sections out of order")
    if not (sections[0] < positions[0] < sections[1] < positions[4]
            < sections[2] < positions[12] < sections[3]):
        raise ValueError("a note falls outside its base/heart/top section")


def main() -> None:
    text = " ".join(LINES) + "\n"
    check(text)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    tmp = out / "entry.tmp"
    tmp.write_text(text, encoding="utf-8")
    os.chmod(tmp, 0o644)
    os.replace(tmp, out / "entry.txt")


if __name__ == "__main__":
    main()
