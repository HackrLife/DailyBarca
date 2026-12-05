# Scrape log: Barcelona 4-1 Celta Vigo, event 16462494

## Identity check: PASS

| Check | Value (source) |
|---|---|
| Event ID | 16462494 (meta.json `id`) |
| Date / kick-off | 2026-12-05, startTimestamp 1796500800 = 2026-12-05T20:00:00Z (meta.json; `startTime` 2026-12-05T20:00:00Z in meta-extra.json) |
| Home / away | FC Barcelona (2817) vs Celta Vigo (2821) |
| Competition / season / round | LaLiga, LaLiga 26/27 (seasonId 97268), round 15 (roundName null) |
| Final score | 4-1, statusType finished, statusDescription Ended, winner home |
| Half-time | 1-0 |
| Venue / referee | Spotify Camp Nou, Barcelona / José María Sánchez Martínez (Spain) |
| Team lastMatches | contains id 16462494, FC Barcelona 4-1 Celta Vigo, period1 1-0, period2 3-1, LaLiga 26/27 round 15, startTime 2026-12-05T20:00:00Z, finished: matches |
| Sofascore link | https://www.sofascore.com/football/match/celta-vigo-fc-barcelona/rgbswgb#id:16462494 (item `url`; customId rgbswgb; note Sofascore's slug lists Celta first) |

## Parts saved (raw/, whole tool response per file)

| File | Bytes |
|---|---|
| meta.json | 927 |
| meta-extra.json | 502 |
| statistics.json | 25,596 |
| lineups.json | 80,252 |
| incidents.json | 31,259 |
| shotmap.json | 27,111 |
| momentum.json | 2,598 |
| averagePositions.json | 14,362 |
| bestPlayers.json | 11,600 |
| managers.json | 434 |
| heatmaps.json | 209 (empty item) |
| teamHeatmaps.json | 111,905 (home 910 player points + 73 GK points; away 574 + 70) |
| team-2817-meta+squad.json | 71,255 |
| team-2817-squad.json | 70,839 |
| team-2817-lastMatches+nextMatches+squad.json | 121,987 |
| team-2817-standings+seasonStatistics+squad.json | 91,263 |
| verification/ (4 files) | 111,905 / 138,206 / 109,133 / 105,640 |
| ../data.json | 150,865 |

## Gaps

1. **playerDetails not captured** (per-player heatmaps and action maps). The field alone is over the 262,144-byte page limit in m96txS3b2OTChyAlR, and again in the playerDetails-only re-run (run zheeaL2SZeZci2bzP, dataset zEgbG40oMyJc6wJbG). It is an array, so dot-path sub-reads return `{}`, and limit/offset cannot help with a single item. The shell cannot reach api.apify.com. So there are no per-player heatmap point counts or action types.
2. The `heatmaps` field does not exist in the item (it returned `{}`). The actor stores team heatmaps as `homeTeamHeatmap`/`awayTeamHeatmap`, and these were saved to teamHeatmaps.json.
3. `attendance` is null. `roundName` is null (this is a league round).
4. `omittedSections` is absent from the item, so no sections were reported as cut.

## Match in numbers (all from raw files via data.json)

- **Score:** Barcelona 4-1 Celta (HT 1-0).
- **Goals:**
  - 42' Gavi (no assist; 1-0)
  - 57' Anthony Gordon (assist João Cancelo; 2-0)
  - 68' Raphinha (assist Fermín López; 3-0)
  - 81' Raphinha (assist Karim Adeyemi; 4-0)
  - 89' Williot Swedberg (no assist; 4-1)
- **VAR:** 4', penaltyAwarded for Barcelona (Karim Adeyemi), `confirmed: false`.
- **Cards:** Barcelona 1 yellow (Fermín López 83', Argument). Celta 5 yellows: Marcos Alonso 45+4', Javi Galán 65', Hugo Burcio 67', Javier Rueda 76', Ilaix Moriba 84'.
- **xG:** 3.33 vs 1.03 (1st half 0.96 vs 0.51; 2nd half 2.37 vs 0.52). xGOT 2.74 vs 1.07.
- **Shots:** 21 vs 8. On target 6 vs 5, off target 14 vs 1, blocked 1 vs 2. Inside the box 14 vs 5.
- **Possession:** 64% vs 36% (1st half 69/31, 2nd half 59/41).
- **Big chances:** 5 vs 3 (scored 2 vs 0, missed 3 vs 3).
- **Passes:** 666 (614 accurate) vs 368 (284). Corners 2 vs 3. Fouls 14 vs 14. Saves 4 vs 2. Tackles 10 vs 23. Interceptions 5 vs 6.
- **Top-5 ratings, Barcelona:** Raphinha 8.4 (POTM, 34 min), Gavi 8.0, Anthony Gordon 7.9, Fermín López 7.6, Rodri 7.6.
- **Top-5 ratings, Celta:** Williot Swedberg 7.5, Javier Rueda 7.3, Ilaix Moriba 6.9, Couhaib Driouech 6.9, Hugo Burcio 6.8.
- **Goal build-ups (footballPassingNetworkAction):** YES, for all 5 goals. The number of actions per goal is Gavi 1, Gordon 7, Raphinha (68') 3, Raphinha (81') 7, Swedberg 9.

## Barcelona context (team dataset)

- **Next two matches:**
  - 16938782, FC Barcelona vs Manchester City, UEFA Champions League round 6, 2026-12-08T20:00:00Z
  - 16462535, Málaga CF vs FC Barcelona, LaLiga round 16, 2026-12-12T17:30:00Z
- **LaLiga table** (standings updatedAt 2026-12-05T22:00:32Z, after this match):
  1. FC Barcelona: 16 played, 15 wins, 0 draws, 1 loss, 62-18, 45 pts
  2. Real Madrid: 15 played, 36 pts
  3. Atlético Madrid: 15 played, 34 pts
  4. Real Betis: 14 played, 27 pts
  5. Sevilla: 14 played, 22 pts

  Barcelona are 1st with 45 points.
