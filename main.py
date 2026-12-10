#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (1-160 chars) to /output/entry.txt: an exact BTC/USD
close call for tomorrow (11 Dec 2026) plus the single macro catalyst behind it.

Research at build time (10 Dec 2026 ~08:50 WIB): BTC ~$49,000-50,200, +3.1%
24h, after the Fed's unanimous 25bp hike to 4.00-4.25% on 9 Dec (fully priced
in; BTC hit $51,100 pre-Fed, dipped to $49,123, reclaimed $50,000). Spot BTC
ETFs: +$214M on 7 Dec and +$418M on 8 Dec (biggest in a month), snapping a
six-week ~$7.8B outflow streak. The dated catalyst for 11 Dec: the November
CPI print, Thursday 8:30 a.m. ET. Call: a soft print extends the inflow streak
and BTC reclaims the $51,100 pre-Fed high, closing at $51,200.
"""

import os

ENTRY = (
    "BTC closes 11 Dec at $51,200 as a soft November CPI print at 8:30 ET "
    "extends the $418M ETF inflow streak and reclaims the $51,100 pre-Fed high."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
