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
