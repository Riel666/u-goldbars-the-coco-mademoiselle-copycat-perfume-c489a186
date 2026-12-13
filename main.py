#!/usr/bin/env python3
"""Write one entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest" to /output/entry.txt.

The entry is "Dawn in a Borrowed Dress": plain UTF-8 text under the 800-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "Dawn in a Borrowed Dress — an inspired-by home blend (makes 10 ml)\nYou need: a 10 ml spray bottle, 7 ml perfumer's alcohol (or high-proof vodka), a small glass, droppers.\nAdd to the glass: 18 drops bergamot, 12 drops sweet orange, 14 drops rose, 10 drops jasmine, 6 drops lychee fragrance oil, 8 drops patchouli, 5 drops vetiver, 6 drops vanilla, 8 drops white musk fragrance oil.\nStir, pour in the alcohol, funnel into the bottle. Rest it dark and cool 7 days, shaking once a day; it opens bright citrus, blooms rose-jasmine, then settles warm and musky.\nPatch-test first, keep off broken skin, and stop if it irritates. Original home recipe, not the commercial formula."


def main():
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
