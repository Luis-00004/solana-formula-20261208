#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes a practical AI workflow formula for automating daily Solana
market research and alerting to /output/entry.txt.

Stdlib only. Paths resolve via __file__.
"""

import os

FORMULA = (
    "SOLANA DAILY RESEARCH - 10-CREDIT BUDGET\n"
    "1. 06:00 UTC, in order: Birdeye price+vol (2) -> Helius whales+DEX "
    "(3) -> Solscan pairs (2) -> X/Discord (1) -> GPT-5 (2). Stop at 10.\n"
    "2. Signal counts ONLY if it changes a decision: enter/exit/resize. "
    "Else log+ignore.\n"
    "3. ALERT only on decision change: SOL +/-5%/1h, whale >=$500k, "
    "DEX vol 3x avg. Telegram @sol-alerts. Cooldown 6/12/24h. "
    "Ledger logs it.\n"
    "4. QUIET DAY: nothing crosses -> log NO ACTION+reason.\n"
    "5. FAIL SAFE: rate-limit -> backoff 60s x3, stop; stale >15min -> "
    "flag, never act; missing feed -> skip+log; failure -> loud "
    "PIPELINE DOWN."
)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} out of range 1-600")
    if not text.strip():
        raise SystemExit("entry is blank")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
