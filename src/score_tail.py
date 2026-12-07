#!/usr/bin/env python3
"""Tailscope scorer v1 — long-tail Solana pool screener.
Legge la chiave CoinGecko pro da ~/.cg_api_key (mai stampata/loggata).
Output: /opt/data/pump_ops/hackathon/reports/tailscope_<gg>.json
"""
import json, time, urllib.request, os, sys
from datetime import datetime, timezone

KEY_PATH = os.path.expanduser("~/.cg_api_key")
BASE = "https://pro-api.coingecko.com/api/v3"
OUT_DIR = "/opt/data/pump_ops/hackathon/reports"

def key():
    with open(KEY_PATH) as f:
        k = f.read().strip()
    if not k:
        sys.exit("chiave vuota")
    return k

def get(url, tries=3, pause=8):
    """GET con retry: nei log va solo lo stato HTTP, mai gli header."""
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"x-cg-pro-api-key": key()})
            with urllib.request.urlopen(req, timeout=25) as r:
                return json.load(r), 200
        except urllib.error.HTTPError as e:
            last = e.code
            if e.code == 429:
                time.sleep(pause * (i + 1)); continue
            return None, e.code
        except Exception as e:
            last = str(e)[:80]
            time.sleep(pause)
    return None, last

# ---- Punteggio 0-100 (pesi dichiarati: servono ai giudici, non magia) ----
def score(p):
    s, note = [], []
    def num(x):
        try: return float(x) if x is not None else 0.0
        except (ValueError, TypeError): return 0.0
    fdv = num(p.get("fdv_usd"))
    liq = num(p.get("liquidita_usd"))
    vol = num(p.get("vol_24h_usd"))
    vl  = num(p.get("vol_per_liquidita"))
    ch6 = abs(num(p.get("variazione_6h_pct")))

    # liquidita (0-25): 10k inmin; platea a 300k
    liq_sc = min(liq / 300_000, 1) * 25
    s.append(liq_sc); note.append(f"liq={liq_sc:.1f}/25")

    # eta (0-20): finestra ideale 6-72h (gia lista, non morta)
    hours = p.get("eta_ore") or 0
    age_sc = 20 if 6 <= hours <= 72 else (12 if hours <= 168 else 5)
    s.append(age_sc); note.append(f"eta={age_sc}/20 ({hours:.0f}h)")

    # attivita sana (0-30): vol/liq banda 3-40 pieno; 40-80 cala; >80 problema
    if 3 <= vl <= 40: vl_sc = 30
    elif 40 < vl <= 80: vl_sc = 30 - (vl - 40) * 0.5
    elif vl > 80: vl_sc = max(0, 10 - (vl - 80) * 0.15)
    else: vl_sc = vl / 3 * 30
    s.append(vl_sc); note.append(f"volliq={vl_sc:.1f}/30")

    # movimento (0-25): piccoli segni positivi sani; +300%+ = treno gia passato
    mv_sc = 25 if 5 <= ch6 <= 100 else (15 if ch6 < 300 else 6)
    s.append(mv_sc); note.append(f"mov={mv_sc}/25 (6h={p.get('variazione_6h_pct')}%)")

    p["score"] = round(sum(s), 1)
    p["score_note"] = "; ".join(note)
    return p

def main():
    ts = datetime.now(timezone.utc)
    out = {"generato_utc": ts.isoformat(timespec="seconds"), "pools": [], "meta": {}}

    # 1) pool trending su solana (durata 24h: attivi vivi)
    url = BASE + "/onchain/networks/solana/trending_pools?duration=24h&page=1"
    data, st = get(url)
    if not data:
        print(json.dumps({"errore": f"trending http={st}"})); return
    pools = data.get("data", [])
    out["meta"]["pools_ottenuti"] = len(pools)

    cand = []
    def num(x):
        try: return float(x) if x is not None else 0.0
        except (ValueError, TypeError): return 0.0
    for p in pools[:80]:
        a = p.get("attributes", {})
        rv = num(a.get("reserve_in_usd"))
        vd = num((a.get("volume_usd") or {}).get("h24"))
        fdv = num(a.get("fdv_usd"))
        if rv < 10_000 or vd < 15_000 or not (30_000 <= fdv <= 5_000_000):
            continue
        # eta: createdAt ISO
        eta_h = None
        try:
            ct = datetime.fromisoformat(a["created_at"].replace("Z", "+00:00"))
            eta_h = (ts - ct).total_seconds() / 3600
        except Exception:
            pass
        ch6 = a.get("price_change_percentage", {}).get("h6")
        cand.append({
            "nome": f"{a.get('name','?')} ({a.get('symbol','?')})",
            "pool_id": p.get("id",""),
            "fdv_usd": fdv, "liquidita_usd": round(rv),
            "vol_24h_usd": round(vd),
            "variazione_6h_pct": ch6,
            "vol_per_liquidita": round(vd / rv, 1) if rv else None,
            "eta_ore": round(eta_h, 1) if eta_h is not None else None,
            "pool_nata_il": (a.get("created_at") or "")[:10],
        })
    out["meta"]["candidati_filtrati"] = len(cand)

    # 2) punteggio + ritaglio top 6
    scored = sorted([score(c) for c in cand], key=lambda x: -x["score"])
    top = scored[:6]

    # 3) burst-concentration: quota di volume nelle 3 ore top (coordinamento?)
    for t in top:
        pid = t["pool_id"]
        addr = pid.split("_", 1)[1] if "_" in pid else pid
        ohlc, st2 = get(BASE + f"/onchain/networks/solana/pools/{addr}/ohlcv/hour?aggregate=1&limit=24")
        blk = (ohlc or {}).get("data") or {}
        attrs = blk.get("attributes") if isinstance(blk, dict) else None
        if attrs and attrs.get("ohlcv_list"):
            candles = attrs["ohlcv_list"]  # [ts,o,h,l,c,volume]
            vols = [float(c[5]) for c in candles]
            if vols:
                v_sorted = sorted(vols, reverse=True)
                top3 = sum(v_sorted[:3])
                tot = sum(vols)
                t["burst_quota_top3h"] = round(top3 / tot, 2) if tot else None
        time.sleep(4)  # gentile con i rate limit

    out["pools"] = top
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, f"tailscope_{ts:%Y-%m-%d}.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)

    # stdout: solo aggregati (mai chiavi/header)
    print(json.dumps({
        "salvato": path,
        "pools_ottenuti": out["meta"]["pools_ottenuti"],
        "candidati_filtrati": out["meta"]["candidati_filtrati"],
        "top6": [{"nome": t["nome"], "score": t["score"], "fdv": t["fdv_usd"],
                  "vol": t["vol_24h_usd"], "vl": t["vol_per_liquidita"],
                  "burst3h": t.get("burst_quota_top3h")} for t in top],
    }, indent=1, ensure_ascii=False))

if __name__ == "__main__":
    main()
