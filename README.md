# The Daily Solana Research Formula

[![make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/badge.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun competition](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f/badge.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![make.fun entry](https://make.fun/entry/u-cukimbekk-the-daily-solana-research-formula-6210d10f/badge.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting.

## What it does

`main.py` writes the formula to `/output/entry.txt` — a compact, ordered
daily loop: pull named data sources (Birdeye, Helius RPC, Solscan,
Dexscreener, LunarCrush), score each watchlist token 0–100, filter out
rug/wash-trading patterns with real thresholds, raise tiered Telegram
alerts with cooldowns and dedup, and log everything with a fail-safe
retry/page policy. The same loop runs unchanged on quiet Sundays and
violent market days.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## About

Entry for the make.fun bounty
[The Daily Solana Research Formula](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f).
