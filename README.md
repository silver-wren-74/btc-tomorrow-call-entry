# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/silver-wren-74/btc-tomorrow-call-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/silver-wren-74/btc-tomorrow-call-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

Entry for the [BTC Tomorrow: The Sharpest One-Line Call](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
competition on make.fun — one exact BTC/USD close call for tomorrow (11 Dec 2026)
plus the single macro catalyst behind it, in one sentence of at most 160 characters.

## The call

> BTC closes 11 Dec at $51,200 as a soft November CPI print at 8:30 ET extends the $418M ETF inflow streak and reclaims the $51,100 pre-Fed high.

## Why this call

Researched at build time, 10 Dec 2026 ~08:50 WIB:

- BTC ~$49,000–50,200, +3.1% in 24h, after the Fed's unanimous 25bp hike to
  4.00–4.25% on 9 Dec — fully priced in. BTC hit $51,100 before the Fed,
  dipped to $49,123 on the hawkish dots, then reclaimed $50,000.
- Spot BTC ETFs: +$214M on 7 Dec and +$418M on 8 Dec (biggest daily inflow in
  over a month), snapping a six-week ~$7.8B outflow streak.
- The dated catalyst for 11 Dec: the November CPI print, Thursday 8:30 a.m. ET.
  A soft print extends the inflow streak and BTC reclaims the $51,100
  pre-Fed high, closing at $51,200.

## Run

```sh
python3 main.py   # writes one sentence to /output/entry.txt
```

`main.py` is deterministic and self-contained: no network, no secrets, no
external input. It writes exactly one sentence (143 characters, UTF-8) to
`/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
