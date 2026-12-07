# Roadmap — fino alla submission (15 dicembre)

Nota: risultati dell'hackathon il 22 dicembre. Nessuna scadenza reale oggi; la build window chiude il 15.

## FASE 1 — Motore di analisi (7-9 dic)
- [ ] score.py: punteggio composite 0-100
- [ ] wash detector v2 (clustering temporale + conteggio compratori/venditori distinti)
- [ ] integrazione holders on-chain (nodoi pubblici con pause lunghe, cache su disco)
- [ ] retro-test sui 4 candidati di ieri (FIGHT, QRL, PUMP-copia, Dog): lo score concorda col giudizio manuale?

## FASE 2 — Agente autonomo (10-11 dic)
- [ ] agent_cycle.sh: ciclo completo scan→score→verdetto→report senza intervento umano
- [ ] report giornaliero in reports/ (markdown, leggibile dai giudici)
- [ ] watchlist con condizioni d'ingresso scritte PRIMA
- [ ] digest post X automatico

## FASE 3 — Prodotto visibile (12-13 dic)
- [ ] dashboard HTML semplice (lista score, verdetto, grafico 24h per token)
- [ ] repository pulito + README inglese
- [ ] documentazione "how the agent reasons" (evidenza esplicita per la track AI Agents)

## FASE 4 — Submission (14 dic, margine 15)
- [ ] DEMO: registrazione schermo del ciclo live (2-3 min)
- [ ] form di submission su Superteam Earn (link repo + demo + descrizione)
- [ ] verifica che demo, repo e report Raccontino LA STESSA storia

## Dipendenze dal lato utente
- Registro/team su Superteam Earn + conferma form submission (gesto manuale)
- Nessun costo previsto: API Analyst gratuita fino al 31/12, nodi RPC pubblici, VPS esistente
