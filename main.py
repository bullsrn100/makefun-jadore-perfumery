#!/usr/bin/env python3
"""Write one short kitchen-perfumery recipe inspired by J'adore's public notes.

The recipe is an original inspired-by blend for one 30 g bottle: every
ingredient is weighed in grams, the mixing order runs base to heart to
top, and it closes with a maceration time and a patch-test safety note.
Deterministic, standard library only, no network.
"""

import os
from pathlib import Path

RECIPE = (
    "Golden Hour, inspired by J'adore (original blend, 30 g bottle). "
    "Base: musk 0.60 g, vanilla 0.50 g, cedar 0.40 g, blackberry 0.30 g. "
    "Heart: jasmine 0.80 g, lily-of-the-valley 0.50 g, tuberose 0.60 g, "
    "freesia 0.40 g, rose 0.50 g, orchid 0.30 g, plum 0.40 g, violet 0.30 g. "
    "Top: pear 0.50 g, melon 0.40 g, magnolia 0.40 g, peach 0.40 g, "
    "mandarin 0.50 g, bergamot 0.50 g. Perfumer's alcohol 21.70 g. "
    "Stir the base into the alcohol in a clean glass bottle, then swirl in "
    "the heart oils until clear. Add the top notes last, cap, and shake "
    "gently for 30 seconds. Macerate in a cool dark cupboard 14 days, "
    "shaking daily, then rest 2 days before wearing. Patch-test one drop "
    "inside the elbow and wait 24 hours; skip if it stings or reddens."
)


def output_path() -> Path:
    """Return where the entry text belongs for this run."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
)


def check_recipe(text: str) -> None:
    """Fail loudly if the text would miss the gate or the brief."""
    if not 1 <= len(text) <= 900:
        raise ValueError(f"recipe is {len(text)} characters, gate is 1-900")
    lowered = text.lower()
    for note in NOTES:
        if note not in lowered:
            raise ValueError(f"missing public note: {note}")
    for required in (" g,", "macerate", "patch-test", "base:", "heart:", "top:"):
        if required not in lowered:
            raise ValueError(f"missing required element: {required}")


def main() -> None:
    text = RECIPE + "\n"
    check_recipe(text)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_suffix(".tmp")
    staging.write_text(text, encoding="utf-8")
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    written = target.read_text(encoding="utf-8")
    if written != text:
        raise ValueError("written entry does not match the recipe")


if __name__ == "__main__":
    main()
