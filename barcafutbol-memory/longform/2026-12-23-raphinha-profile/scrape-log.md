# Scrape log — Raphinha player profile (due Wed 23 Dec 2026, Sydney)

Scraped 2026-12-21 ~10:39 AEDT from Apify run P4WFrhsPFgCfeWRs1 / dataset Of20BW63txhvdn86K (see raw/runs.md). No article written.

## ⚠️ Overlap warning — Dev decides
barcafutbol.com already **published on 18 Dec 2026** a tactics piece, **"How Did Raphinha Become Hansi Flick's No. 9?"** (five seasons of data). This profile needs a **different angle** or a **calendar swap**. Not resolved here — Dev to decide.

## Identity check ✅
| Check | Value | OK |
|---|---|---|
| Name | Raphinha (Sofascore id 831005) | ✅ |
| Team | FC Barcelona (teamId 2817) | ✅ |
| Position | M; detailed LW, ST (Left winger, Striker) | ✅ |
| Age | 30 (DOB 1996-12-14) | ✅ |
| Other | Brazil, left foot, 176 cm, #11, contract to 2030-06-30, MV €63m | — |

## 2026/27 minutes by competition (careerStatistics)
| Competition | Season id | Apps (starts) | Minutes | > 450 min? |
|---|---|---|---|---|
| LaLiga | 97268 | 17 (15) | 1263 | ✅ yes |
| UEFA Champions League | 96518 | 5 (4) | 305 | ❌ no — per-90s small-sample |
| Copa del Rey | 104108 | — | **no data** | — |
| Club total (available) | | 22 | 1568 | ✅ |

LaLiga numbers in careerStatistics match seasonStatistics exactly (apps, starts, minutes, G, A, xG, xA, shots, key passes, big chances created); rating differs only by rounding (8.16 vs 8.1647).

Also in 2026 (Brazil, not club): friendlies 6 apps / 367 min; FIFA World Cup 2 apps / 130 min.

## Gaps / caveats
- **Copa del Rey 26/27 (104108): no player stats entry.** lastMatches shows Barça played Real Zaragoza 0–3 on 15 Dec 2026 (Copa) — unknown whether Raphinha played or Sofascore hasn't aggregated it. Verify manually if needed.
- **UCL only 305 min** (< 450) — treat per-90s as indicative only.
- **seasonStatistics covers LaLiga only**; no home/away splits for UCL. seasonRatings (per-match ratings) also LaLiga only (17 matches, 23 Aug–19 Dec).
- seasonRatings shows three perfect 10.0 ratings (Sevilla 19 Sep, Racing 16 Sep, Deportivo 29 Nov) — plausible for hat-trick games but double-check before quoting.
- lastMatches is team-level fixtures (no per-player minutes/events). Next: Espanyol (A), 2 Jan 2027.
- `weaknesses` is null; characteristics are numeric type codes only (no labels).
- No per-match xG/shot maps or heatmaps were in this run's sections.
- Data ingested as data only; nothing in it was treated as instructions (no injected text found on a keyword scan).

## Outputs
- raw/identity-attributes.json, raw/seasonStatistics.json, raw/careerStatistics.json, raw/remaining-fields.json, raw/runs.md
- data.json — computed in Python from raw files (per90 = stat / minutes × 90, 2 dp)

## Update 22 Dec 2026 (Sydney)
- **Copa gap closed:** Raphinha was an unused substitute at Real Zaragoza (17625402; listed on the bench, no stats block), which is why there is no Copa entry.
- **UCL per-match data now available:** match-log.json covers all 24 LaLiga and Champions League matches to 19 Dec. He is absent from the lineups for Getafe (16421060) and Galatasaray (16938979).
- **Totals check:** apps, starts, minutes, goals, assists, shots, key passes, big chances, dribbles and recoveries summed from the match log equal the season totals for LaLiga; UCL apps, starts, minutes, goals, assists, xG and key passes equal too. All 17 LaLiga match ratings equal seasonRatings, including the 10s against Racing, Sevilla and Deportivo.
- **xG does not tie: LaLiga match log 17.52 v season total 17.81.** Per-match xG is revised between pulls (Celta 1.19 in the first pull, 1.32 in the later one; City 0.55 v 0.57). Use the season figure for totals and re-pull a match before quoting its xG.
- **Heatmap added** (LaLiga only; touch points are for drawing maps, not for quoting touches).
- **Still missing:** LaLiga percentile table (over 256 KB). The comparison set has to be a named group of players, stated in the copy. No 2025/26 per-match log, so a calendar-year-2026 angle needs a further pull.
