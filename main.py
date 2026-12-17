#!/usr/bin/env python3
"""Write the Kitchen Candle entry text to the output directory.

The competition gate is one UTF-8 text of 1-1000 characters at
/output/entry.txt. This entrypoint writes a fixed, deterministic
recipe (no network, no randomness) and validates its length before
writing, so a bad edit fails loudly instead of at the gate.
"""

import os
import sys
from pathlib import Path

ENTRY = """Kitchen Candle: Mahogany Teakwood, inspired-by — my original blend from public notes only, not the proprietary formula.

One 250 ml jar (75 mm inside): 200 g soy wax; 20 g fragrance oils (10% load) — rich mahogany 8 g (40%), black teakwood 6 g (30%), dark oak 4 g (20%), frosted lavender 2 g (10%); one pre-tabbed ECO-14 cotton wick. Total 220 g fills jar, headspace left. Also scale, thermometer, jug.

1. Stick wick tab to jar centre; hold straight with a clothespin.
2. Melt wax in the jug in simmering water (double boiler, never direct heat) to 75°C.
3. Off heat at 60-65°C, stir in all 20 g fragrance 2 minutes so it binds, not pools; lavender stays a cool top note over the woods.
4. At ~55°C pour slowly down the jar wall, keep wick centred, leave to set undisturbed.
5. Cure lidded 10 days before first burn; soy needs it to bind scent.

Safety: trim wick to 6 mm before each burn, max 4 hours, heatproof surface, never leave lit unattended.
"""


def main() -> int:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 1000:
        print(f"error: entry is {len(text)} characters, gate is 1-1000", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Fall back to a local output folder if /output is not writable.
        output_dir = Path(__file__).resolve().parent / "output"
        output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_text(text + "\n", encoding="utf-8")
    print(f"entry.txt OK: {len(text)} characters -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
