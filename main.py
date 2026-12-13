"""Write one short DIY perfume recipe to /output/entry.txt.

Design notes (five angles considered, rubric in DESIGN.md):
the lychee-bridge spray won on clear drops, true top/heart/base
notes, ordinary craft oils, a two-hour rest, and a held-back
orange adjustment that gives a beginner one safe tuning step.
"""

import os

RECIPE = """Lychee-Bridge Mademoiselle — sparkling 30ml spray, wear today
Need: 30ml spray bottle, funnel, 27ml perfumer's alcohol, oils below.
Top: Sicilian/sweet orange 12 drops, bergamot FCF 8. Heart: May rose 8, jasmine 6, lychee 8. Base: patchouli 4, vetiver 2, vanilla 6, white musk 6. (60 drops = ~10% oils; rose/jasmine/lychee/musk: fragrance oils.)
1. Add base oils first and swirl. Add heart; lychee bridges rose to vanilla-musk. Add top last, holding back 4 orange drops.
2. Pour in alcohol, cap, shake 30 seconds, warm in your palms.
3. Rest 2 hours in a dark cupboard. Shake, test on paper: too earthy, add held-back orange; too sharp, leave it out.
Patch-test; keep from flame/eyes, stop if irritated. FCF bergamot avoids sun sensitivity. Lovely tonight, rounder tomorrow.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 800, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
