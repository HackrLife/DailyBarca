# Scrape log (post-match review): Barcelona 2-1 Manchester City, event 16938782

The preview's scrape log is scrape-log.md (unchanged). Reads and runs: raw/runs-review.md.

## Identity check: PASS

| Check | Value (source) |
|---|---|
| Event ID | 16938782 (meta.json `id`) |
| Date / kick-off | 2026-12-08, startTimestamp 1796760000 = 2026-12-08T20:00:00Z (meta.json; `startTime` 2026-12-08T20:00:00Z in meta-extra.json) |
| Home / away | FC Barcelona (2817) vs Manchester City (17) |
| Competition / season / round | UEFA Champions League (uniqueTournamentId 7), UEFA Champions League 26/27 (seasonId 96518), round 6 (roundName null) |
| Final score | 2-1, statusType finished, statusDescription Ended, winner home |
| Half-time | 1-0 |
| Venue / referee | Spotify Camp Nou, Barcelona / Clement Turpin (France) |
| Formations / managers | 4-3-3 (Hans-Dieter Flick) vs 4-2-3-1 (Enzo Maresca) |
| Team lastMatches | contains id 16938782, FC Barcelona 2-1 Manchester City, period1 1-0, period2 1-1, UEFA Champions League 26/27 round 6, startTime 2026-12-08T20:00:00Z, finished, winner home: matches |
| Sofascore link | https://www.sofascore.com/football/match/fc-barcelona-manchester-city/rsrgb#id:16938782 (item `url`; customId rsrgb) |

## Parts saved (raw/, whole tool response per file)

| File | Bytes |
|---|---|
| meta.json | 949 |
| meta-extra.json | 514 |
| statistics.json (+lineups) | 102,850 |
| lineups.json | 76,981 |
| incidents.json (+lineups) | 92,533 |
| shotmap.json (+lineups) | 99,309 |
| momentum.json | 2,610 (92 points) |
| averagePositions.json (+lineups) | 89,871 |
| bestPlayers.json (+lineups) | 88,655 |
| managers.json | 423 |
| heatmaps.json | 209 (empty item) |
| teamHeatmaps.json | 107,513 (home 793 player points + 76 GK points; away 638 + 67) |
| playerDetails.json | 594 (error record only, not data) |
| team-2817-postmatch-meta+squad.json | 78,847 |
| team-2817-postmatch-squad.json | 78,431 |
| team-2817-postmatch-lastMatches+nextMatches+squad.json | 128,740 |
| team-2817-postmatch-standings+seasonStatistics+squad.json | 99,842 |
| verification/ (4 files) | 102,850 / 114,861 / 105,209 / 107,513 |
| ../data.json | 137,056 (preview's moved to preview/data-preview.json) |

The preview's meta.json, lineups.json and managers.json were already kept as raw/preview-meta.json, preview-lineups.json, preview-managers.json (orchestrator commit 81d557a) before these reads overwrote the names.

## Gaps

1. **playerDetails not captured** (per-player heatmaps and action maps). The field alone is over the 262,144-byte page limit in Nwk3vvRhQk81RzQJY, and again in the playerDetails-only re-run (run 7g1uoKroMnhHpTdxC, dataset 5u7gvjsaZzOE4hmSk). Two attempts, stopped. The shell cannot reach api.apify.com. No per-player heatmap point counts or action types.
2. The `heatmaps` field does not exist in the item (it returned `{}`). Team heatmaps come from `homeTeamHeatmap`/`awayTeamHeatmap` (teamHeatmaps.json).
3. `attendance` is null. `roundName` is null (league-phase round 6).
4. `omittedSections` is absent from the item, so no sections were reported as cut.
5. The team dataset's standings and seasonStatistics are **LaLiga** 26/27 (updatedAt 2026-12-07T21:54:32Z), not the Champions League league-phase table. No UCL table was pulled in this run.
6. Run finish times for the orchestrator's MATCH and TEAM runs were not looked up (get-actor-run not called).

## Match in numbers (all from raw files via data.json)

- **Score:** Barcelona 2-1 Manchester City (HT 1-0).
- **Goals:**
  - 34' Fermín López (no assist; header, situation regular, xG 0.28, xGOT 0.96; 1-0)
  - 73' Erling Haaland (no assist; header from a set piece, xG 0.25, xGOT 0.86; 1-1)
  - 78' Raphinha (assist Dani Olmo; left foot, xG 0.27, xGOT 0.26; 2-1)
- **VAR:** none recorded.
- **Cards:** Barcelona 0. City 2 yellows: Elliot Anderson 16' (Foul), Enzo Fernández 30' (Foul).
- **Subs:** City: 50' Nico O'Reilly for Elliot Anderson; 66' Antoine Semenyo for Jérémy Doku, Rico Lewis for Matheus Nunes, Rayan Cherki for Enzo Fernández. Barcelona: 70' Marc Bernal for Anthony Gordon; 84' Alejandro Balde for Fermín López, Gabriel Jesus for Karim Adeyemi; 89' Gavi for Dani Olmo. No injury subs. Added time at 90: 3 min.
- **xG:** 1.34 vs 0.82 (1st half 0.79 vs 0.13; 2nd half 0.55 vs 0.69). xGOT 1.77 vs 1.49 (1st 1.21 vs 0.35; 2nd 0.56 vs 1.14).
- **Shots:** 16 vs 8 (1st half 10 vs 2, 2nd 6 vs 6). On target 6 vs 6, off target 6 vs 2, blocked 4 vs 0. Inside the box 13 vs 6. Woodwork 0 vs 2. Shotmap has 24 shots (16 + 8).
- **Possession:** 58% vs 42% (1st half 58/42, 2nd half 57/43).
- **Big chances:** 4 vs 3 (scored 2 vs 1, missed 2 vs 2).
- **Passes:** 556 (491 accurate) vs 402 (339). Corners 5 vs 4. Fouls 14 vs 18. Saves 5 vs 4. Goals prevented 0.49 vs -0.23. Tackles 18 vs 23. Interceptions 7 vs 5. Offsides 2 vs 2. Aerials won 2/10 vs 8/10.
- **Top-5 ratings, Barcelona:** Raphinha 8.0 (POTM, 90 min), Karim Adeyemi 7.5, Joan García 7.4, Fermín López 7.3, Rodri 7.1.
- **Top-5 ratings, City:** Erling Haaland 7.5, Antoine Semenyo 7.3 (24 min), Gianluigi Donnarumma 7.0, Joško Gvardiol 7.0, Ayyoub Bouaddi 7.0.
- **Missing (lineups):** Barcelona: Jordi Pesquer, Frenkie de Jong, Hamza Abdelkarim, Lamine Yamal, Pedri, Roony Bardghji, Xavi Espart (missing), Andreas Christensen (doubtful). City: Mateo Kovačić (doubtful).
- **Goal build-ups (footballPassingNetworkAction):** YES for all 3 goals. Actions per goal: Fermín López 1, Haaland 1, Raphinha 6 (Rodri, Adeyemi, Raphinha, Adeyemi, Olmo passes, Raphinha goal).

## Barcelona context (team dataset)

- **Next three matches:**
  - 16462535, Málaga CF vs FC Barcelona, LaLiga round 16, 2026-12-12T17:30:00Z
  - 17625402, Real Zaragoza vs FC Barcelona, Copa del Rey round 6, 2026-12-15T20:00:00Z
  - 16462559, FC Barcelona vs Real Sociedad, LaLiga round 17, 2026-12-19T20:00:00Z
- **LaLiga table** (updatedAt 2026-12-07T21:54:32Z):
  1. FC Barcelona: 16 played, 15-0-1, 62-18, 45 pts
  2. Real Madrid: 16 played, 37 pts
  3. Atlético Madrid: 16 played, 34 pts
  4. Real Betis: 15 played, 30 pts
  5. Sevilla: 15 played, 25 pts
