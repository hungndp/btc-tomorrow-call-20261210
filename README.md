# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/hungndp/btc-tomorrow-call-20261210/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/hungndp/btc-tomorrow-call-20261210/reward.svg)](https://make.fun)

Entry for the make.fun competition
`u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76`
("BTC Tomorrow: The Sharpest One-Line Call").

## The call

> Bitcoin closes Friday, Dec 11 at $50,779 as November CPI at 8:30 ET lifts it off the 61.8% shelf $49,125 to the 78.6% retrace of the $52,885-$43,042 selloff.

157 characters, one sentence, one claim: an exact BTC/USD close for
Friday, Dec 11, 2026, two stacked technical anchors, and the single macro
catalyst behind it.

## How the number is built

The price is the output of shown arithmetic with two stacked anchors —
never a single named level.

**Anchor 1 — technical structure.** Fibonacci retracement of the
Dec 3–5 selloff leg (daily closes, CoinGecko):

| Level | Calculation | Price |
|---|---|---|
| Leg high (Dec 3) | H | $52,885 |
| Leg low (Dec 5) | L | $43,042 |
| Range | H − L | $9,843 |
| 38.2% retrace | L + 0.382 × R | $46,802 |
| 61.8% retrace | L + 0.618 × R | $49,125 |
| **78.6% retrace** | **L + 0.786 × R** | **$50,779** |

Live check at build (CoinGecko, Thu 2026-12-10 ~02:20 UTC): BTC $49,129 —
$4 above the 61.8% level — on $43B 24h volume, after printing a $50,990
intraday high. The bounce has already reclaimed the 61.8% level; the 78.6%
level is the next rung, just under today's high. Re-check at v2 (CoinGecko,
Thu 2026-12-10 ~02:45 UTC): BTC $48,972, 24h high still $50,990 — price
testing the 61.8% shelf from just below it.

**Anchor 2 — macro catalyst.** US November CPI prints Thu Dec 10, 8:30 ET.
Consensus: headline −0.1% m/m (prior +0.4%), core +0.2% m/m (Bloomberg
median). The Fed hiked 25bp on Wed Dec 9 and signalled more hikes in 2027;
futures price ~77% for a January hike. A soft print cools that hawkish path
and the relief flow carries the bounce to the 78.6% retrace by Friday's close.

**Retrace alternative, priced and rejected.** A hot print (core ≥ 0.3%)
would keep January-hike odds intact, reject the bounce at the 61.8% level
and send BTC back to the 38.2% retrace, $46,802. It loses: price already
holds the 61.8% level as support, the bounce already printed $50,990
intraday (above the target), and the Friday close brackets a full week of
repair after the Dec 4 −14% crash day rather than a fresh low. A violent
down day retraces the next day — this call rides the bounce, it does not
extrapolate the crash into a continued slide.

**Falsifier:** core CPI ≥ 0.3% m/m or headline ≥ +0.2% m/m breaks the
thesis; the call would then be wrong, not hedged.

## Run

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set). Deterministic, no network,
no clock, no environment input.

## License

MIT — see [LICENSE](LICENSE).
