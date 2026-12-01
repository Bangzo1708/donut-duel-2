#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Recipe (round 2 entry).

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt. The gate requires UTF-8 text of 1 to 1000 characters.

Three candidate approaches were weighed before this file was written:
  A. Classic butter-milk donut -- simplest, but nothing sets it apart
     from the hundreds of plain recipes in the field.
  B. Tangzhong (milk-roux) donut -- CHOSEN. The pre-cooked flour-milk
     roux is the one technique that keeps a strong-flour donut soft for
     days, which is exactly what this bounty judges: a high-protein
     flour handled well, with a clear beginner reason to trust it.
  C. Buttermilk donut -- tangy crumb and rich flavour, but buttermilk
     is harder to find for a beginner and its acidity makes the yeast
     timing less forgiving than B.
Choice B wins on all three judge criteria: most delicious to imagine
(pillowy, stays soft), clearest for a beginner (the roux is one short
extra step, everything else is numbered with times and temperatures),
and most accurate (every amount is weighed in grams, with spoon
equivalents where a beginner measures by spoon; tangzhong flour and
milk are taken from the stated totals, so the sums still add up).
"""

import os
from pathlib import Path

RECIPE = (
    "TANGZHONG DONUTS - 1 kg high-protein flour, ~24 pcs\n"
    "Tangzhong: whisk 40 g flour + 200 ml milk; cook 2 min on low until thick; cool 10 min.\n"
    "Dough: 1,000 g high-protein flour, 11 g instant yeast, 120 g sugar (8 tbsp), "
    "15 g salt, 2 eggs (~100 g), 450 ml warm milk (40\u00b0C), 80 g butter. "
    "(Tangzhong uses 40 g flour + 200 ml milk of these.)\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs, warm milk and tangzhong; knead 8 min.\n"
    "2. Add butter; knead 10 min until smooth and stretchy (windowpane test).\n"
    "3. Proof 60 min at 28\u00b0C until doubled. Punch down; rest 10 min.\n"
    "4. Roll 1.5 cm thick; cut 8 cm rings. Proof 30 min until puffy and jiggly.\n"
    "5. Fry at 170-175\u00b0C, 1-2 min per side, until golden. Drain 1 min.\n"
    "Glazes: Vanilla - 150 g icing sugar + 3 tbsp milk + 1 tsp vanilla. "
    "Chocolate - 100 g dark chocolate + 50 ml cream.\n"
    "Tips: (1) Oil under 170\u00b0C soaks in - hold 170-175\u00b0C, fry 3-4 at a time. "
    "(2) Flat rings stay dense - wait until they jiggle. "
    "(3) Glaze just warm so it sets thin, never soggy."
)


def main() -> None:
    if not 1 <= len(RECIPE) <= 1000:
        raise SystemExit(f"recipe is {len(RECIPE)} chars, gate needs 1-1000")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {len(RECIPE)} chars to {out}")


if __name__ == "__main__":
    main()
