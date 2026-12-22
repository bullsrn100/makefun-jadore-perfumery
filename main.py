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
