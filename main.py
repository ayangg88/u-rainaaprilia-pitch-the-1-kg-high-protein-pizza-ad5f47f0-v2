#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Writes the D9 winning pitch (557 chars) to /output/entry.txt.
Stdlib only. The pitch keeps the concrete per-ingredient protein ledger
(the winning device) but leads with the crust-first hook.
Ledger check: flour 24 + yoghurt 15 + egg whites 7 + chicken 46 +
mozzarella 36 + Parmesan 11 = 139 g, plus ~2 g passata ≈ 141 g total,
so a quarter serving carries 35 g. Every figure in the pitch is the
per-100-g value times the stated weight, rounded to whole grams.
"""

import os

ENTRY = "Eat the crust first — it's the meal. Whisk two egg whites (7 g) and 150 g Greek yoghurt (15 g) into 200 g bread flour (24 g) and the base alone carries 46 g of protein before a topping lands. Garlicky passata, 150 g sliced chicken breast (46 g), 150 g low-fat mozzarella (36 g) and 30 g Parmesan (11 g). Twelve minutes at 240°C: blistered, golden, cheese bubbling, the crust crisp outside and soft inside. One kilo, 141 g of protein, 35 g a quarter, everything shop-bought, dinner in twenty minutes. The part you usually leave on the plate is the best part."

def main():
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside 1-600 gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
