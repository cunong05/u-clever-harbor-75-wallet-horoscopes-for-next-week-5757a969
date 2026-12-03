"""Wallet Horoscopes for Next Week — make.fun entry (program/v1).

A program (Python 3, standard library only) that writes one wallet
horoscope for next week to /output/entry.txt.

The horoscope is fixed text: deterministic by construction, so two runs
write the same bytes. One line, at most 20 words, inside the gate of
1 to 140 characters.

Local run:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

HOROSCOPE = (
    "Next week your wallet buys the top at 3am, calls it the dip, "
    "then explains the dip to your landlord."
)

# The gate counts Unicode code points: 1 to 140, at least one not white;
# the brief asks for one line of at most 20 words.
assert "\n" not in HOROSCOPE.strip(), "entry must be one line"
assert 1 <= len(HOROSCOPE) <= 140, f"horoscope is {len(HOROSCOPE)} characters"
assert HOROSCOPE.strip(), "horoscope must not be only white space"
assert len(HOROSCOPE.split()) <= 20, f"horoscope is {len(HOROSCOPE.split())} words"

out_dir = Path(OUTPUT_DIR)
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(HOROSCOPE, encoding="utf-8")
print(f"horoscope: {len(HOROSCOPE)} characters, {len(HOROSCOPE.split())} words, "
      f"written to {out_dir / 'entry.txt'}")
