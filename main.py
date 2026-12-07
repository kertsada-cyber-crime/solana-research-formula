"""The Daily Solana Research Formula.

A practical AI workflow formula for automating daily Solana market
research and alerting. Writes the formula to /output/entry.txt.
"""

import os

FORMULA = (
    "SOLANA DAILY RESEARCH FORMULA \u2014 06:00 UTC, recheck 14:00/22:00. "
    "1 PULL: Birdeye price/vol, Helius RPC txns, Solscan holders, "
    "Dexscreener pairs, LunarCrush sentiment. "
    "2 SCORE 0-100: trend 30, on-chain flow 30, holder health 20, "
    "sentiment 20. "
    "3 FILTER: skip top-10 holders >35%, LP not burned/locked, "
    "mint/freeze live, vol >10x liquidity <$200k. "
    "4 ALERT: score >=75 + vol >=3x 24h avg -> Telegram #urgent; "
    "60-74 -> #watch; cooldown 4h/token, dedupe (token,signal,day). "
    "5 LOG to Postgres, weekly backtest; missing data retry 3x then "
    "page on-call, never trade blind. Same loop quiet or violent days."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-600 characters.
    assert 1 <= len(FORMULA) <= 600, f"formula is {len(FORMULA)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
