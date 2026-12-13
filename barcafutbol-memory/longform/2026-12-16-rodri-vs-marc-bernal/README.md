# Rodri vs Marc Bernal: comparison (Wed 16 Dec 2026, Sydney)
- Status (Mon 14 Dec): **prep only** (Scraper + Sweeper). Article not written. Nothing committed or pushed.
- Sofascore: Rodri https://www.sofascore.com/football/player/rodri/827606 · Marc Bernal https://www.sofascore.com/football/player/marc-bernal/1526618
- Data cut-off: Málaga 0-6 Barça (16462535, 12 Dec 2026). Zaragoza v Barça Copa (17625402) is 15 Dec 20:00 UTC, before publication.

## Files
- `raw/` verbatim get-dataset-items responses; every run and dataset ID in `raw/runs.md`. `raw/lineups/` holds one lineup file per Barça LaLiga/UCL match (23). `raw/sweep/` holds the one sweep response that was persisted.
- `data.json` clean numbers: per competition totals, per 90, derived ratios (formulas in `formulas`), home/away splits, match ratings, Bernal career by competition, Rodri transfers, Barça midfield context set, lineup-by-lineup table with start/sub status and overlap estimates, heatmap zone shares.
  - Built by `build/build_rb.py <folder>` then `build/lineups_rb.py <folder>`. Heatmap zones and `notes` were then appended by a one-off Python snippet (shares of seasonHeatmap points by x-third and central y-lane, weighted by count). Re-running build_rb.py overwrites data.json; re-run all three steps together.
- `scrape-log.md` identity, minutes per competition, key comparison facts, lineup findings, gaps.
- `sweep.md` quotes (FETCHED/SNIPPET), Rodri and Bernal context, press analysis, overlap warning with the Olmo draft.

## Headline facts
- Both pass 450 min: Rodri 927 LaLiga (1,265 with UCL); Bernal 570 LaLiga (739 with UCL).
- They have never started together in 23 LaLiga/UCL matches; 8 of the 14 shared matches look like straight swaps by minutes.
- Gaps: no LaLiga percentile table (over 256 KB), Rodri careerStatistics unreadable (season pulls used instead), no incidents for exact substitution times, AS/Relevo/El País/RAC1/The Athletic/Guardian not found, ESPN blocked.
