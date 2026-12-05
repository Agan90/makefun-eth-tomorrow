#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for the next day to /output/entry.txt:
a price call, the thesis behind it, and a precise invalidation level.

Grounded in live market data fetched 2026-12-05 ~17:30 UTC (CoinGecko):
ETH $1,352.73, -12.81% in 24h, flushed from ~$1,540 to a $1,280.6 low
and already reclaimed $1,353. Standard library only.
"""

import os

ENTRY = (
    "ETH trades $1,420-$1,480 tomorrow. It flushed 17% from $1,540 to $1,281 "
    "in 24 hours, a liquidation cascade that has already reclaimed $1,353: "
    "the forced selling is spent, and the bounce off $1,281 is already "
    "+5.6%, so dip buyers are stepping in while shorts opened into the "
    "flush must buy back to exit; Sunday's thin book lets that covering "
    "lift price fast. "
    "Wrong if ETH closes below $1,280, the flush low - new lows mean "
    "sellers still own the tape."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
