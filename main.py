#!/usr/bin/env python3
"""Coco Mademoiselle-inspired DIY perfume recipe.

Writes one short, simple homemade perfume recipe to /output/entry.txt.
Built from the fragrance's public notes: Sicilian orange and bergamot on
top, May rose, jasmine and lychee in the heart, patchouli, vetiver,
vanilla and white musk at the base. The recipe stays under the 800
character gate so a beginner can read it in one glance.
"""

import os

RECIPE = """Sunset in a Bottle -- a Coco Mademoiselle-inspired DIY perfume

You need: a 30 ml amber spray bottle, perfumer's alcohol or plain
vodka, and oils: sweet orange, bergamot, rose, jasmine, patchouli,
vetiver, vanilla and white musk.

1. Pour 20 ml alcohol into the bottle.
2. Top notes: 6 drops sweet orange, 4 drops bergamot -- the bright
Sicilian-citrus sparkle.
3. Heart: 5 drops rose, 4 drops jasmine, 3 drops lychee oil -- the
soft floral middle.
4. Base: 3 drops patchouli, 2 drops vetiver, 3 drops vanilla,
4 drops white musk -- the warm, powdery dry-down.
5. Cap, shake 30 seconds, rest overnight so the notes marry.
6. Spray on pulse points. Lasts 4-6 hours; add 2 drops of orange
if the sparkle fades fast.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 800:
        raise ValueError(f"recipe is {len(text)} chars, must be 1-800")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
