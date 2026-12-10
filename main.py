#!/usr/bin/env python3
"""Donut Duel: Recipes Go Head to Head — entry program.

Writes one recipe to /output/entry.txt: the donut recipe to bet a
reputation on — exact amounts, a step-by-step method with times and
temperatures, and a glaze, written so a beginner can cook from it.

The recipe: classic yeasted ring donuts, fried golden, with a vanilla
bean glaze. Ratios checked for a light, cooked-through crumb.

Deterministic: no input, no network, same bytes on every run.
"""

import os

RECIPE = (
    "Classic Yeasted Ring Donuts with Vanilla Bean Glaze. "
    "Dough: 500g bread flour, 75g sugar, 7g instant yeast, 10g salt, "
    "2 eggs, 240ml warm whole milk (40C), 60g soft butter. "
    "Glaze: 150g powdered sugar, 45ml milk, 1 tsp vanilla extract, pinch of salt. "
    "Mix flour, sugar, yeast and salt; add eggs and milk, knead 8 min, "
    "work in butter, knead 4 min more until smooth. "
    "Rise 60 min until doubled. Roll to 1.5cm, cut 8cm rings, rest 30 min. "
    "Fry at 180C, 60-75 seconds per side, until deep golden. "
    "Drain 2 min, dip warm donuts in glaze, set 10 min. Makes 12."
)

# The sealed scorer accepts 1 to 1000 characters; guard the recipe at runtime.
assert 1 <= len(RECIPE) <= 1000, "entry recipe must be 1-1000 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
