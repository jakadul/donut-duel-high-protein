#!/usr/bin/env python3
"""Write the Donut Duel recipe entry to the harness output directory.

Gate: /output/entry.txt must be UTF-8 text of 1..1000 characters, not only
whitespace. The full recipe lives in the RECIPE_TEXT constant below and is
written through byte for byte, so the judge reads exactly the recipe that was
selected.
"""
import os
import sys

RECIPE_TEXT = """Water-Roux Milk Donuts - 1 kg high-protein flour

Tangzhong: 60 g flour + 300 g milk, stirred over heat to 65 C, then cooled.
Dough: 940 g high-protein flour, 10 g instant yeast, 60 g sugar, 10 g salt, 4 eggs (200 g), 180 g milk, 60 g butter.

1. Mix the cooled roux with eggs, milk, sugar, yeast and flour; rest 15 min.
2. Knead 10 min, add salt and butter, knead 6 min to a full windowpane.
3. Bulk rise 70 min at 26 C until doubled.
4. Divide 60 g pieces, round, proof 35 min at 28 C.
5. Fry 2 min per side at 165 C; drain on a rack.

Glazes: vanilla milk (150 g icing sugar, 3 tbsp milk) and dark chocolate (100 g chocolate, 2 tbsp cream).

Tips: the cooked roux keeps the crumb soft for days; hold the oil at 165 C so the crust sets before grease gets in; proof to a slow spring-back dent, then stop - over-proofed donuts collapse in the fryer."""
MAX_CHARS = 1000


def write_entry(text: str, out_dir: str) -> str:
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise ValueError(f"entry gate failed: len={len(text)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = write_entry(RECIPE_TEXT, out_dir)
    print(f"wrote {path} ({len(RECIPE_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())