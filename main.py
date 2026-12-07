#!/usr/bin/env python3
"""The Daily Solana Research Formula.

Writes the formula (one plain-text entry) to /output/entry.txt.
Stdlib only -- the grader image is bare Python.
"""

import os

FORMULA = (
    "Daily Solana loop, 07:00 UTC. "
    "1) Pull: CoinGecko + Binance SOL/USDT price/volume, Helius RPC "
    "tx/active wallets, Santiment social volume, Dune DEX volume/TVL. "
    "2) Score: 24h change vs 30d volatility; whale transfers >$1M; "
    "new-wallet growth >5%; funding-rate flip. "
    "3) Act only when 2+ independent signals agree AND the move tops "
    "2 sigma from its 30d mean, else log noise. "
    "4) Alert via Telegram bot, one message per signal, 30-min dedupe "
    "key (signal+direction), quiet 00:00-06:00 UTC except a drop >5%. "
    "5) Sunday: same loop, no trades, review only. "
    "Log runs to CSV; backtest alerts weekly."
)


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} out of range"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
