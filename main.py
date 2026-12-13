#!/usr/bin/env python3
"""Write the entry line to entry.txt for the make.fun grader."""

import os
from pathlib import Path

ENTRY = "Sunlit Citrus Veil (inspired-by, not the original formula)\nFor a 30 ml spray: in a clean glass bottle add 24 ml perfumer's alcohol. Stir in 18 drops bergamot, 12 drops sweet orange, 14 drops rose, 10 drops jasmine, 4 drops lychee fragrance oil, 8 drops patchouli, 5 drops vetiver, 6 drops vanilla and 8 drops white musk fragrance oil. Cap, shake 20 seconds, rest 7 days in a dark cupboard, shaking daily. Top up with 5 ml distilled water, rest 48 hours, then spray once on a blotter: citrus first, rose-jasmine heart, soft patchouli-musk drydown. Patch-test skin first; keep away from flame."
MAX_CHARS = 800


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(out) if out else (Path("/output") if Path("/output").is_dir() and os.access("/output", os.W_OK) else Path("./output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
