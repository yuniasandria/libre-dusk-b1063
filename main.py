import os
from pathlib import Path

TEXT = """Libre, Kitchen-Bottled (30.00 g)
Tare a clean 30 ml spray bottle on a kitchen scale. Add in order, all grams:
Base: musk 0.90, vanilla 0.60, cedar 0.36, ambergris accord 0.24.
Heart: lavender 1.20, orange blossom 0.75, jasmine 0.60.
Top: mandarin 0.60, petitgrain 0.45, blackcurrant 0.30.
Pour in 12.00 g perfumer's alcohol, cap and roll 30 seconds until clear; add 12.00 g more, roll again. Total 30.00 g, a 20% extrait: 6.00 g oils, no drops, no guesswork.
Rest dark and cool 14 days, rolling gently on days 2 and 7; citrus settles into lavender instead of shouting over it.
Scent: tart mandarin-blackcurrant, clean lavender and white flowers, then vanilla-musk over dry cedar, like a pressed white shirt at dusk.
Patch-test one spray inside the elbow and wait 24 hours before wearing."""


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    out = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    path = Path(out) if out and out.endswith(".txt") else (
        Path(out) / "entry.txt" if out else Path("/output/entry.txt"))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
