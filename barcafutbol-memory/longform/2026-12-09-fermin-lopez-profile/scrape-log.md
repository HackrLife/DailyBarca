# Scrape log: Fermín López profile (Sofascore player 1153270)
Prep run 8 Dec 2026 10:35 Sydney (piece due Wed 9 Dec).

Identity (profile.json): Fermín López, FC Barcelona, shirt 7, AM/MC, born 2003-05-11, right foot, 176 cm, contract to 2031-06-30, market value EUR 113m (Sofascore's estimate). Squad pull shows no injury flag (team-2817-squad.json).

Season 26/27 coverage:
- LaLiga 26/27 (season 97268): full season statistics with home/away splits (season-career-ratings.json → seasonStatistics). 13 apps, 934 min: clears the 450-minute rule.
- UCL 26/27, Nations League 26/27 and all past seasons: careerStatistics (per competition, per season).
- seasonRatings: 13 per-match ratings with event IDs (LaLiga).
- lastMatches: 30 matches with event IDs and URLs (friendlies included; filter by tournament).
- seasonHeatmap: touch points (LaLiga 26/27), for the heatmap chart only; not the touches stat.

Gaps:
- LaLiga 26/27 full player statistics table (tournament 8, playerStatistics; run fQ7paEKUdN9Im8hq8, dataset U33wyc1VZfmNVfbgQ) is a single item over 256 KB and cannot be read with get-dataset-items. Percentile pizza against the LaLiga AM/MC group needs another route (e.g. playerIds pulls for a named comparison set of LaLiga midfielders), or the pizza is swapped for a Barça-squad comparison with the set stated.
- No UCL 26/27 home/away splits (careerStatistics only).
- Barca v Man City (16938782, 8 Dec 20:00 UTC) not yet played: the profile is due before its data exists; if Fermín plays, the writer must note the cut-off date (data to 5 Dec).
