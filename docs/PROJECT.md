# Tailscope
### An autonomous AI agent that finds real activity in the Solana long tail — and tells wash trading apart from real momentum.

---

## The problem
Solana sees tens of millions of tokens. Most live and die outside any mainstream ranking: micro-caps born yesterday, traded in pools nobody tracks. Inside this "long tail":

- Genuine breakout moments happen weekly — but they are nearly impossible to spot manually.
- Fake activity is everywhere: coordinated wallets cycling funds in circles (wash trading) mimic real interest perfectly.

Manual screening doesn't scale. Static dashboards show numbers, not judgment.

## The solution
**Tailscope** is an autonomous agent that runs a continuous daily cycle:

1. SCANS the Solana long tail via the CoinGecko Onchain API (new & trending pools, top movers, token security metadata, OHLCV histories).
2. ANALYZES each candidate with a quantitative score: liquidity depth, volatility/liquidity ratio, buyer concentration, wallet-distribution and time-clustering heuristics that flag circular wash flows.
3. REASONS over the signals with an LLM layer: produces a plain-language verdict per token ("organic breakout / suspected scheme / noise").
4. ACTS autonomously: publishes a daily digest, pushes watchlist alerts, archives every report for auditability.

No human presses "run". The agent decides what to inspect, how deep, and what to conclude — 365 steps a month on its own schedule.

## Why it fits the AI Agents track
- Autonomy: scheduled cron-free loop, self-managed pacing under API rate limits, progressive saving.
- Reasoning: every numeric signal becomes an argued, human-readable conclusion.
- Actionability: the agent maintains its own watchlist with entry conditions written BEFORE touching capital (risk-first design).
- Verified working prototype: live scans already ran on this infrastructure (see reports/).

## What it uses (CoinGecko API breadth)
Trending & top pools · pool metadata & security · token OHLCV (hourly) · recently added tokens · top gainers/losers · (roadmap: token holders, recent trades, trending searches).

## Team
Admeto Verde (@modern-crimson-20 on Superteam Earn) + autonomous agent infrastructure (self-hosted, 24/7).
