#!/usr/bin/env python3
"""Classic vanilla-glazed ring donuts: writes the recipe to /output/entry.txt."""

import os

RECIPE = """Classic Vanilla-Glazed Ring Donuts (12)

Dough: 500 g bread flour, 60 g caster sugar, 7 g instant yeast, 10 g fine salt, 2 eggs (100 g), 200 ml warm milk (40 C), 60 g softened unsalted butter, 1 tsp vanilla extract, oil for frying.

Mix flour, sugar, yeast and salt. Add eggs, milk and vanilla; knead 8 minutes until smooth. Add butter and knead 5 minutes until elastic and soft. Cover and proof 60-90 minutes in a warm place until doubled in size.

Roll dough 1.5 cm thick. Cut 12 rings with an 8 cm cutter and a 2.5 cm hole. Proof 30 minutes until puffy.

Heat oil to 175-180 C. Fry 2-3 donuts at a time, 60-90 seconds per side, until deep golden. Drain on paper towels and cool 10 minutes.

Glaze: whisk 150 g icing sugar, 3 tbsp milk and 1 tsp vanilla until smooth and pourable. Dip the top of each donut, let set 15 minutes, and serve fresh. Best eaten the same day, while the crumb is still soft."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    chars = len(text)
    if not 1 <= chars <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {chars}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {chars} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
