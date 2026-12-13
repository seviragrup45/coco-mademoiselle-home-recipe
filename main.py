#!/usr/bin/env python3
"""Write a short inspired-by home perfume recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = (
    "Citrus Rose at Home - an original inspired-by blend, not the commercial formula.\n"
    "Makes 10 ml in an afternoon. Need: dark glass spray bottle, droppers, "
    "perfumer's alcohol (or high-proof vodka).\n"
    "Base: 2 drops patchouli, 1 vetiver, 3 vanilla, 4 white musk fragrance oil.\n"
    "Heart: 4 May rose, 3 jasmine, 3 lychee fragrance oil - lychee is the "
    "sparkling bridge carrying bright citrus into soft rose.\n"
    "Top: 5 Sicilian orange, 4 bergamot.\n"
    "1) Add 8 ml alcohol. Add base, then heart, then top, swirling gently "
    "after each layer; top up to 10 ml with alcohol.\n"
    "2) Cap, shake 10 seconds, rest 48 hours cool and dark (up to a week "
    "is rounder; no long maceration needed).\n"
    "3) Patch-test inside elbow, wait a day; if calm, spray wrists and neck. "
    "Never drink; keep from flame, heat, sunlight."
)


def main() -> None:
    if not (1 <= len(RECIPE) <= 800):
        raise ValueError(f"recipe length {len(RECIPE)} outside 1-800")
    if not RECIPE.strip():
        raise ValueError("recipe is only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(RECIPE.encode("utf-8"))


if __name__ == "__main__":
    main()
