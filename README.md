# The Daily Solana Research Formula

Entry for the make.fun bounty "The Daily Solana Research Formula"
(slug `u-cukimbekk-the-daily-solana-research-formula-6210d10f`).

## The formula

A five-step daily loop that runs at 07:00 UTC:

1. **Pull** — named sources: CoinGecko + Binance SOL/USDT price/volume,
   Helius RPC (tx count / active wallets), Santiment social volume,
   Dune DEX volume/TVL.
2. **Score** — 24h change vs 30d volatility; whale transfers > $1M;
   new-wallet growth > 5%; funding-rate flip.
3. **Filter noise** — act only when 2+ independent signals agree AND the
   move tops 2 sigma from its 30d mean; otherwise log it as noise.
4. **Alert** — Telegram bot, one message per signal, 30-min dedupe key
   (`signal+direction`), quiet hours 00:00–06:00 UTC except a drop > 5%.
5. **Quiet days** — Sunday runs the same loop with no trades, review only.
   Every run is logged to CSV and alerts are backtested weekly.

## Design notes

- **Specificity wins**: every data source is named, every threshold is a
  real number (2 sigma, $1M, 5%, 30 min, 5% drop), and the loop is the
  same on a quiet Sunday and a violent Monday — only the action changes.
- **Noise vs signal** is decided by agreement (2+ independent signals)
  plus magnitude (2 sigma), never by a single indicator.
- **Alert hygiene**: dedupe keys stop repeat pings; quiet hours stop
  3 a.m. noise, with a crash override so a real >5% drop still wakes you.
- **Feedback loop**: CSV logging + weekly backtesting keeps the formula
  honest instead of drifting on vibes.

## Run

```sh
python3 main.py   # writes /output/entry.txt (585 chars, UTF-8)
```

Stdlib only; no dependencies.
