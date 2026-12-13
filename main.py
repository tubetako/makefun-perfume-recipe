#!/usr/bin/env python3
"""Perfume Recipe: an inspired-by citrus-floral blend for beginners.

Built only from the fragrance's public notes: bergamot and orange on
top, rose, jasmine and lychee in the heart, patchouli, vetiver,
vanilla and white musk at the base. Amounts are in drops so a home
mixer needs nothing but a glass bottle and patience.
"""

import os
from pathlib import Path

ENTRY = (
    "Sunlit Citrus Veil (inspired-by, not the original formula)\n"
    "For a 30 ml spray: in a clean glass bottle add 24 ml perfumer's "
    "alcohol. Stir in 18 drops bergamot, 12 drops sweet orange, 14 drops "
    "rose, 10 drops jasmine, 4 drops lychee fragrance oil, 8 drops "
    "patchouli, 5 drops vetiver, 6 drops vanilla and 8 drops white musk "
    "fragrance oil. Cap, shake 20 seconds, rest 7 days in a dark "
    "cupboard, shaking daily. Top up with 5 ml distilled water, rest "
    "48 hours, then spray once on a blotter: citrus first, rose-jasmine "
    "heart, soft patchouli-musk drydown. Patch-test skin first; keep "
    "away from flame."
)
MAX_CHARS = 800


def output_dir() -> Path:
    """Pick the grader output folder, falling back to ./output locally."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    for note in ("bergamot", "rose", "jasmine", "patchouli", "musk"):
        assert note in ENTRY, note  # every public note family appears
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
