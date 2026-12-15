#!/usr/bin/env python3
"""Write the La Vie Est Belle-inspired home recipe to /output/entry.txt.

Original home blend from public notes only; grams, steps, and safety included.
"""
import os
from pathlib import Path

TEXT = """La Vie Est Belle-inspired home blend (original, from public notes only) — 30g, 15% EDP test batch
Concentrate 4.50g + perfumer's alcohol 25.50g.
Top: pear accord 0.45g, blackcurrant bud absolute 10% 0.30g.
Heart: iris butter 10% 0.60g, jasmine absolute 10% 0.45g, orange blossom absolute 10% 0.30g, Hedione 0.45g.
Base: ethyl maltol (praline sweetness) 0.60g, vanilla absolute 10% 0.45g, patchouli oil 0.30g, tonka bean absolute 10% 0.30g, Iso E Super 0.30g. Total concentrate 4.50g.
Steps: 1) Weigh concentrate into a clean glass bottle on a 0.01g scale. 2) Add alcohol, cap, shake 1 minute. 3) Rest in a dark cupboard 14 days, shake daily the first week. 4) If cloudy, chill overnight and filter through a coffee filter. 5) Decant into a spray bottle, label with date and ingredients.
Safety: patch-test on inner elbow for 24 hours before wearing; keep away from eyes, broken skin, flames and children; stop use if irritation occurs."""


def main() -> None:
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
