#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single researched call to /output/entry.txt: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close at 00:00 UTC on
7 December 2026, plus one sentence of concrete reasoning.

The call (researched 5 Dec 2026, ~18:45 UTC):
  * BTC had just flushed from ~$47,500 to an intraday low of $40,832 in a
    futures-driven unwind (about $8.3B of net futures selling vs ~$349M of
    spot selling), then steadied in the $42,500-$43,400 band.
  * The Crypto Fear & Greed Index sat at 8 (extreme fear) after a 16%
    one-day drop and a 28% weekly drop.
  * The flush was leverage being closed out, not spot holders capitulating,
    so with forced selling exhausted the close is expected to drift back
    up from the panic low rather than break $40,000 or snap back to $47,500.
"""

import os

# The call: one exact price, one sentence of reasoning.
PRICE_USD = 44100
PANIC_LOW_USD = 40832

ENTRY_TEXT = (
    "Bitcoin will close at $44,100 (Binance BTC/USDT, 00:00 UTC "
    "7 December 2026). After the futures-driven flush to the $40,832 low, "
    "forced selling is exhausted and BTC is stabilizing above that level, "
    "so the close drifts back up from the panic low."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote {len(text)} chars to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
