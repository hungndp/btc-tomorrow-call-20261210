# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/hungndp/btc-tomorrow-call-20261210/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/hungndp/btc-tomorrow-call-20261210/reward.svg)](https://make.fun)

Entry for the make.fun competition
`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`
("BTC Tomorrow: The Sharpest One-Line Call").

## The call

> Bitcoin closes Monday, Dec 14 at $48,194 as $339.9M of Dec 10 ETF inflows lift it to the 38.2% retrace of the $51,100-$46,397 flush.

132 characters, one sentence, one claim: an exact BTC/USD close for
Monday, Dec 14, 2026 (tomorrow relative to the Dec 13 close), the
dated ETF flow behind it, and the retrace level it prices.

## How the number is built

Market context at build (Fri Dec 11, 2026): BTC ~$46,926 at
04:13 UTC (Finnhub/Binance snapshot); Dec 9 high $51,100, Dec 11
low $46,397. November CPI printed in line on Dec 10 and the
post-Fed bounce flushed ~7%, yet spot BTC ETFs took in $339.91M
on Dec 10 — a fourth straight inflow day. After a violent down
move the next close usually retraces rather than extrapolating
the slide, so the call prices the 38.2% retrace of the flush leg:

$46,397 + 0.382 × ($51,100 − $46,397) = $48,194 (rounded).

## Run

```sh
MAKEFUN_OUTPUT_DIR=./output node main.ts
```

Writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(or `/output/entry.txt` when unset). Deterministic, no network,
no clock, no environment input beyond the output directory.

## License

MIT — see [LICENSE](LICENSE).
