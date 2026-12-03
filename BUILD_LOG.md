# Build log — Wallet Horoscopes for Next Week

## What was built (authored in this session)
- `main.py` — Python 3, standard library only. Writes one fixed wallet horoscope
  for next week to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).
- The horoscope (100 Unicode characters, 20 words, one line):
  "Next week your wallet buys the top at 3am, calls it the dip, then explains
  the dip to your landlord."
  Written for the judge's criteria in order: plainly a horoscope for a crypto
  wallet covering next week; the self-delusion joke (buy the top, call it the
  dip) with the landlord punchline; painfully true degen behaviour (3am chart
  check, rent pain) named without explaining it; every word earning its place;
  fresh phrasing, no stock astrology.
- Revision: first draft ended "and explains it to your landlord" (94 chars,
  19 words); revised after a test run to "then explains the dip to your
  landlord" — the repeated "the dip" ties the joke together and "then" gives
  it a timeline. Re-ran and re-verified after the revision.

## Local tests (2026-12-03)
- `MAKEFUN_OUTPUT_DIR=out python3 main.py` and a second run into out2:
  byte-identical (`diff` clean) — deterministic.
- Gate: 100 characters (1–140), 20 words (at most 20), one line, non-whitespace
  present, UTF-8.
