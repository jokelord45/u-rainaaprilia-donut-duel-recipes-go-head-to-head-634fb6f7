#!/usr/bin/env python3
"""Donut Duel: a beginner-proof glazed donut recipe under 1000 chars."""
import os

ENTRY = """Brown-Butter Vanilla Glazed Donuts (12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g fine salt, 1/2 tsp nutmeg, 240ml warm milk (40C/105F), 100g beaten egg (2), 60g soft butter, 1 tsp vanilla.
Glaze: 200g icing sugar, 45ml milk, 30g browned butter, 1g salt, 1 tsp vanilla.
1) Whisk flour, sugar, yeast, salt, nutmeg. Add milk, egg, vanilla; knead 5 min. Knead in butter 5 min until smooth, elastic, barely sticky.
2) Cover, rise 60-75 min until doubled. Roll 1.5cm thick, cut 8cm rings with 3cm holes; reroll scraps once. Rest on floured parchment 30 min, puffy but not fragile.
3) Heat 1L neutral oil to 175C/350F. Fry 3 at a time, 60-75 sec per side, deep golden; let oil return to 175C between batches. Drain on rack 2 min.
4) Whisk glaze glossy like honey; if thick, add milk 5ml at a time. Dip warm donuts once, drip 5 sec, set 10 min. Pillowy, crisp-edged, best within 4 hours."""


def main() -> None:
    assert len(ENTRY) <= 1000, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
