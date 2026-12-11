// btc-tomorrow-call v2 — make.fun entry
// One exact BTC/USD close call for tomorrow (Monday, Dec 14, 2026,
// the day after the Dec 13 close) and the flow behind it.
// Run: MAKEFUN_OUTPUT_DIR=./output node main.ts
//
// Market context at build (Fri Dec 11, 2026): BTC ~$46,926 at
// 04:13 UTC (Finnhub/Binance snapshot), Dec 9 high $51,100,
// Dec 11 low $46,397, after Nov CPI printed in line on Dec 10 and
// the bounce flushed ~7%. Spot BTC ETFs still took in $339.91M on
// Dec 10, a fourth straight inflow day. After a violent down move
// the next close usually retraces rather than extrapolating the
// slide, so the call prices the 38.2% retrace of the flush leg:
//   $46,397 + 0.382 * ($51,100 - $46,397) = $48,194 (rounded).

import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const CALL = "Bitcoin closes Monday, Dec 14 at $48,194 ";
const FLOW = "as $339.9M of Dec 10 ETF inflows lift it to ";
const LEVEL = "the 38.2% retrace of the $51,100-$46,397 flush.";

function buildLine(): string {
  return CALL + FLOW + LEVEL;
}

const LINE = buildLine();

// House gate: entry.txt is UTF-8 text of 1 to 160 characters,
// one sentence.
const GATE_CHARS = 160;

function check(line: string): void {
  if (line.length < 1 || line.length > GATE_CHARS) {
    throw new Error(`entry is ${line.length} chars, gate is 1-${GATE_CHARS}`);
  }
  if (!line.endsWith(".")) {
    throw new Error("entry must be a single sentence ending in a period");
  }
  // The dated flow figure is the catalyst anchor; refuse to ship
  // a version of the line that has lost it.
  if (!line.includes("$339.9M") || !line.includes("Dec 14")) {
    throw new Error("entry lost its dated flow anchor or call date");
  }
}

function outDir(): string {
  const dir = (process.env.MAKEFUN_OUTPUT_DIR ?? "").trim();
  return dir.length > 0 ? dir : "/output";
}

check(LINE);
const dir = outDir();
mkdirSync(dir, { recursive: true });
writeFileSync(join(dir, "entry.txt"), LINE + "\n", "utf8");
