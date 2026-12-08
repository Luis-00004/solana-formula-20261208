# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Luis-00004/solana-formula-20261208/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/Luis-00004/solana-formula-20261208/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small stdlib-only Python program that writes a practical AI workflow
formula for automating daily Solana market research and alerting.

## Run

```sh
python3 main.py
```

Writes the formula (590 characters of plain text) to `/output/entry.txt`.

## The angle

**Attention budget + decision-first.** The workflow runs on a fixed daily
budget of 10 credits: each source is ranked by information-per-credit and
checked in that order, stopping when the budget is spent. A signal only
matters if it would change a decision (enter / exit / resize a position);
everything else is logged and ignored. Alerts fire only on a decision
change, with named thresholds and an escalating-cooldown alert ledger.
A quiet-day protocol logs `NO ACTION` with a one-line reason when nothing
crosses a threshold, and fail-safe rules cover rate limits, stale data,
missing feeds, and loud failure.

Named sources: Birdeye (price + volume), Helius (on-chain whales + DEX
volume), Solscan (new pairs), X/Discord (sentiment), GPT-5 (summary).
Alert route: Telegram. Run time: 06:00 UTC daily.
