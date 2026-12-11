"""Sauvage at Home: one DIY recipe.

Writes the recipe to /output/entry.txt (gate: 1-1000 UTF-8 chars).
Run: python3 main.py
"""
import os

RECIPE = (
    "DIY Sauvage-style EDP - 30 ml at 15%. Concentrate (90 drops = 4.5 ml), "
    "mixed in amber glass in this order: ambroxan 10% dilution 20 drops, "
    "vanilla absolute 10% dilution 14, lavender oil 16, Sichuan-pepper "
    "tincture 12, star-anise oil 4, bergamot oil 24. Tincture: crush 1 tsp "
    "Sichuan peppercorns, soak in 15 ml alcohol 7 days, strain. Rest the "
    "concentrate 48 h, add 25.5 ml perfumer's alcohol (95%), shake, then "
    "macerate 2-4 weeks in a cool dark place, shaking daily the first week; "
    "strain if cloudy. Safety: patch-test on the inner forearm, wait 24 h; "
    "alcohol is flammable - no flame or heat while mixing; ventilate; "
    "bergamot is phototoxic, don't apply before sun; store in amber glass, "
    "away from children."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()
