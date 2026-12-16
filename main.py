#!/usr/bin/env python3
"""Write an original Mahogany Teakwood-inspired candle recipe.

The blend is built only from the public notes (rich mahogany, black
teakwood, dark oak, frosted lavender). Amounts are weighable and add up:
180.0g soy wax + 16.2g fragrance oils (9% load on wax weight) = 196.2g,
with the four note oils summing to 6.5 + 5.7 + 2.4 + 1.6 = 16.2g.
"""

import os

ENTRY = """Mahogany Teakwood-inspired candle (original blend, public notes only)
Makes one 196.2g candle in a 250ml, 7cm-wide heatproof jar.
Weigh 180.0g soy container wax. Fragrance oils: rich mahogany 6.5g, black teakwood 5.7g, dark oak 2.4g, frosted lavender 1.6g = 16.2g, a 9% load on wax weight. Wick: one 2g pre-tabbed CD-12 cotton wick.
1. Stick wick dead-center in a clean, dry, warmed jar; hold straight with a clothespin across the rim.
2. Melt wax in a jug in a water bath to 75°C/167°F, stirring; never boil.
3. Off heat at 65°C/149°F, add all fragrance oils; stir slowly 2 minutes, scraping sides. Mahogany/teakwood lead, oak deepens the base, lavender stays a cool accent.
4. At 57°C/135°F, pour slowly down the wall, re-center wick, tap to release bubbles.
5. Cool undisturbed 24h, lid, cure 7 days minimum (14 for full throw); trim wick to 6mm.
Burn safety: on a heatproof surface, away from drafts, children and pets; never unattended, max 4 hours at a time, stop with 1cm wax left."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
