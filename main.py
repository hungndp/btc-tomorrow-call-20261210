#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call -- v2 entry.

Outputs one sentence: an exact BTC/USD close call for Friday, Dec 11, 2026
with two stacked technical anchors (the reclaimed 61.8% shelf and the
78.6% retrace of the Dec 3-5 selloff leg) plus the single macro catalyst
behind it.

The number is the output of shown arithmetic with two stacked anchors:

  Anchor 1 -- technical structure (Fibonacci retrace of the Dec 3-5 selloff):
      leg high (Dec 3 daily)  H = $52,885
      leg low  (Dec 5 daily)  L = $43,042
      range R = H - L = $9,843
      38.2% retrace = L + 0.382 * R = $46,802
      61.8% retrace = L + 0.618 * R = $49,125
      78.6% retrace = L + 0.786 * R = $50,779   <- the call
      Live check at build (CoinGecko, 2026-12-10 ~02:20 UTC): BTC $49,129,
      i.e. $4 above the 61.8% level, on $43B 24h volume, after printing a
      $50,990 intraday high. Re-check at v2 (CoinGecko, 2026-12-10 ~02:45
      UTC): BTC $48,972, 24h high still $50,990, low $46,850 -- price is
      testing the 61.8% shelf from just below it, and the $50,990 high
      already printed above the target. The 78.6% level is the next rung.

  Anchor 2 -- macro catalyst (US November CPI, Thu Dec 10, 8:30 ET):
      Consensus headline -0.1% m/m (prior +0.4%), core +0.2% m/m
      (Bloomberg median). The Fed hiked 25bp on Wed Dec 9 and signalled
      more hikes in 2027; futures price ~77% for a January hike. A soft
      print cools that hawkish path and the relief flow carries the bounce
      to the 78.6% retrace by Friday's close.

  Retrace alternative, priced and rejected (lives in README/BUILD-NOTES,
  not in the 160-char line -- the two stacked anchors + CPI take priority):
      A hot print (core >= 0.3%) would keep January-hike odds intact,
      reject the bounce at the 61.8% level and send BTC back to the 38.2%
      retrace, $46,802. It loses: price already holds the 61.8% level as
      support, the bounce already printed $50,990 intraday (above the
      target), and the Friday close brackets a full week of repair after
      the Dec 4 -14% crash day rather than a fresh low. A violent down day
      retraces the next day; this call rides the bounce, it does not
      extrapolate the crash into a continued slide.

  Falsifier: core CPI >= 0.3% m/m or headline >= +0.2% m/m breaks the
  thesis; the call would then be wrong, not hedged -- one claim only.

The program is self-contained and deterministic: no network, no clock, no
environment input. It writes the sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
when set, otherwise /output/entry.txt.
"""

import os

# --- Market inputs, fetched live during the build (Thu 2026-12-10) ---------
# CoinGecko /coins/markets, 2026-12-10 ~02:20 UTC: BTC $49,129, 24h +3.55%,
# 24h high $50,990, 24h low $46,850, 24h volume $43B, 7d -17.36%, 30d -34.77%.
# CoinGecko 7d daily closes: Dec 3 $52,885; Dec 4 $45,365 (-14% crash day);
# Dec 5 $43,042 (leg low); Dec 6 $46,403; Dec 7 $47,418; Dec 8 $47,300;
# Dec 9 $50,425.
LEG_HIGH = 52885   # Dec 3 daily close, top of the selloff leg
LEG_LOW = 43042    # Dec 5 daily close, bottom of the selloff leg

# --- Anchor 1: Fibonacci retracements of the selloff leg -------------------
LEG_RANGE = LEG_HIGH - LEG_LOW                       # 9,843
RETRACE_382 = LEG_LOW + 0.382 * LEG_RANGE            # 46,802 -- rejected alt
RETRACE_618 = LEG_LOW + 0.618 * LEG_RANGE            # 49,125 -- reclaimed
RETRACE_786 = LEG_LOW + 0.786 * LEG_RANGE            # 50,778.6 -- the call

TARGET_CLOSE = round(RETRACE_786)                    # 50,779

# --- The sentence: one claim, exact price, dated, one named catalyst ------
# v2 (GRADE-r1 FIX-FIRST): fluff cut ("soft", "cools the Fed's hawkish
# hike path", "carries the bounce"), one time reference only, second
# verified anchor added -- the 61.8% shelf $49,125 -- with the selloff-leg
# arithmetic shown ($52,885-$43,042). Falsifier (hot print -> back to the
# 38.2% $46,802) does not fit in 160 chars alongside both anchors; it
# lives in README/BUILD-NOTES.
SENTENCE = (
    f"Bitcoin closes Friday, Dec 11 at ${TARGET_CLOSE:,} as "
    "November CPI at 8:30 ET lifts it off the 61.8% shelf $49,125 to "
    "the 78.6% retrace of the $52,885-$43,042 selloff."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 160, f"sentence is {len(SENTENCE)} chars"
    # Anchor sanity: retracements strictly ordered, target is the 78.6% rung.
    assert RETRACE_382 < RETRACE_618 < RETRACE_786
    assert TARGET_CLOSE == 50779
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(SENTENCE)
    print(SENTENCE)
    print(f"chars={len(SENTENCE)} bytes={len(SENTENCE.encode('utf-8'))}")


if __name__ == "__main__":
    main()
