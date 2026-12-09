#!/usr/bin/env python3
"""Write one DIY Madam Moiselle perfume recipe to /output/entry.txt.

Stdlib only. The entry is a single line (<=279 characters plus newline):
an original 'inspired by' recreation from the public scent notes, with
ingredients, proportions, maceration steps and a safety note.
"""

# Single-line entry by design: one recipe, one line, nothing else written.

import os

ENTRY = (
    "Madam Moiselle at home: 30ml alcohol. "
    "Top 12/8/6/5 orange/mandarin/bergamot/orange blossom; "
    "heart 6/5/4/3 Turkish rose/jasmine/ylang-ylang/mimosa; "
    "base 5/4/3/2/2/2 patchouli/white musk/vanilla/vetiver/tonka/opoponax. "
    "Macerate 4 wks, shake daily, filter, patch-test first."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
