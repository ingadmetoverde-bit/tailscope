# Tailscope 🛰️

**An autonomous agent that separates real Solana token launches from coordinated fakes.**

Built for the *Long Tail* hackathon (Coingecko API x Superteam) — AI Agents track.

## What it does

Every day, Tailscope sweeps thousands of freshly minted Solana tokens and produces a
human-readable verdict for each candidate:

1. **Discovery** — new-token feeds (GMGN via Apify, CoinGecko onchain pools)
2. **Quant filters** — liquidity, age, volume/liquidity ratio, holder distribution
3. **Wash-flow detection** — circular transfer patterns, burst concentration (share of 24h volume squeezed into a 3h window)
4. **KOL signal** — cross-checks known Key-Opinion-Leader wallets entering the token, weighted by tier
5. **Agent verdict** — a written, plain-language assessment with a transparent 0–100 score

Example verdict output lives in [`reports/`](reports/).

## Live demo

Mission-control dashboard with the two real verdicts below (animated, static-data build):

`https://plays-folders-mrna-personals.trycloudflare.com/tailscope/index.html`

## Judge quickstart

Requirements: Python 3.10+. No API key needed to reproduce the offline parts —
sample data ships in the repo.

```bash
git clone https://github.com/ingadmetoverde-bit/tailscope.git
cd tailscope
python3 src/score_tail.py --offline-sample        # scores the shipped sample sweep
python3 src/score_tail.py --help                  # see live flags (requires your own CoinGecko key)
cat reports/verdetto_001_SATINU.md                # full natural-language verdict example
cat reports/verdetto_002_GTA7VII.md               # the wash-flow catch: $30M volume, zero KOLs
```

Expected: a scored table for the sample sweep plus JSON verdict files under `reports/`.

## Why an agent, not a dashboard

The scoring is deterministic, but the agent decides *what deserves investigation*,
weights qualitative signals (narrative strength of name/description — the
**Pre-KOL Alert**), and explains its conclusions in language humans can audit.
It builds its own KOL whitelist from free public feeds instead of buying one —
deriving the signal, not renting it.

## Security

How this agent handles secrets and defends against prompt injection is documented
in [`SECURITY.md`](SECURITY.md) — worth reading before auditing the code: external
text is treated as data, never as instructions; keys live only in permission-locked
server files; nothing moves on-chain without a human signature.

## Disclaimer

Analysis only, not financial advice. No signals are guarantees — the agent tells
you what the data looks like, not what to buy.

## Status

- v0.1 — first verdict produced 2026-12-07 ([SATINU](reports/verdetto_001_SATINU.md))
- Roadmap in [`docs/ROADMAP.md`](docs/ROADMAP.md)

## How Coingecko API is used

CoinGecko Onchain API is the data engine of Tailscope:
- `/onchain/networks/solana/trending_pools` and `/onchain/pools/{network}` — live pool discovery for scoring
- `/onchain/search` — token identity resolution (caught QRL as a real 2018 project, not a fake launch)
- OHLCV pool history — burst-concentration analysis (share of 24h volume compressed into 3h windows)
- `/onchain/wallets/{address}/balances|trades|pnl` — what big money actually did; e.g. the SATINU top trader: 1 buy at $0.0000066, 141 scaled sells at ~$0.00028, $223,882 realized
- Every number in every verdict is traceable to an API response stored in `data/` and `reports/`.

## How Solana is used

- All scored pools are Solana DEX pools (Pump.fun, Raydium) on Solana mainnet
- Token mint addresses verified on-chain; holder distribution via RPC
- KOL participation cross-checked against Solana wallet flows (CabalSpy / MadeOnSol feeds)
- The operating agent wallet (3D8D…YmZ) ran a real lifecycle on Solana: launched Saint Nick (NICK) via pump.fun bonding curve, enforced an automated kill rule on volume, sold the position on-chain and recovered ~90% of capital — the agent has skin in the game, not a simulation.

## Built from 1 December 2026

Tailscope was designed and built entirely during the hackathon window: first scanner sweep 6 Dec, scorer v1 7 Dec, KOL weighting chain 9 Dec, wallet-PnL forensics 10 Dec, dashboard + offline judge replay 14-15 Dec. Commit history reflects this.

## Screenshots & demo

- Live animated dashboard: see "Live demo" link above
- Storyboard walkthrough (scroll = 3-minute story): https://plays-folders-mrna-personals.trycloudflare.com/tailscope/storyboard.html
- Video: `docs/demo` + `demo.mp4` in this repo

## Attribution

Market and onchain data by [CoinGecko](https://www.coingecko.com) — powered by the CoinGecko Onchain API. Token data displayed in verdicts and dashboards is credited to CoinGecko per the attribution guide. KOL wallet labels via CabalSpy / MadeOnSol public feeds.
