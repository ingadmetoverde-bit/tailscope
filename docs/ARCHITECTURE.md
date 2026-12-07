# Tailscope — Architettura

Termini semplici: "pool" = mercato di un token sul dex; "OHLCV" = storico prezzi/volumi; "holders" = chi possiede il token; "wash flow" = compravendite circolari tra pochi conti.

```
┌─────────────────────────────────────────────────────────┐
│                     SORGENTI DATI                        │
│  CoinGecko Onchain API (Analyst)   +   Solana RPC        │
│  - trending/top pools               - holders on-chain   │
│  - token security & metadata        - supply             │
│  - OHLCV orarie                                          │
│  - recently added / gainers                              │
└──────────────┬───────────────────────────────────────────┘
               ▼
┌─────────────────────────────────────────────────────────┐
│  FILTRO (quantitativo, senza opinione)                   │
│  liquidità ≥ 10k$ · età ≤ 72h · vol/liq ≥ 5              │
│  + WHASH DETECTOR:                                       │
│     - concentrazione compratori/venditori                │
│     - clustering temporale (attività tutta in N minuti)  │
│     - azzeramento-volume post-explosion                  │
└──────────────┬───────────────────────────────────────────┘
               ▼
┌─────────────────────────────────────────────────────────┐
│  SCORE 0-100 (composite)                                 │
│  organic_momentum 45% · holder_health 25% ·              │
│  liquidity_quality 20% · wash_penalty 10%                │
└──────────────┬───────────────────────────────────────────┘
               ▼
┌─────────────────────────────────────────────────────────┐
│  LIVELLO AGENTE (ragionamento LLM, autonomo)             │
│  interpreta i segnali → verdetto testuale per token      │
│  aggiorna watchlist + condizioni d'ingresso scritte      │
│  PRIMA di qualunque esposizione                          │
└──────────────┬───────────────────────────────────────────┘
               ▼
┌─────────────────────────────────────────────────────────┐
│  USCITE                                                  │
│  report giornaliero markdown (reports/YYYY-MM-DD.md)     │
│  post X digest · alert watchlist                         │
│  dashboard HTML statica su tunnel cloudflared            │
└─────────────────────────────────────────────────────────┘
```

## Componenti su disco
- src/cg_longtail_scan.py   — filtraggio + wash detector v1 (ESISTE, collaudato)
- src/score.py              — score composite (da scrivere, 7-9 dic)
- src/agent_cycle.sh        — ciclo autonomo quotidiano (da scrivere, 10-11 dic)
- reports/                  — output storico (audit trail per i giudici)
- ../intel/                 — già contiene le prime scansioni reali

## Resilience (già in uso nel prototipo)
Rate-limit aware (pause adattive, retry) · salvataggio progressivo (mai perdere un giro) · fallback RPC multiplo · chiavi API mai in log/output (lette da file protetto al volo).
