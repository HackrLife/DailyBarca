# Scrape log: Pedri vs Vitinha (comparison, due Wed 30 Dec 2026 Sydney)
Prep run Mon 28 Dec 2026 (Sydney). Actor zen-studio/sofascore-scraper only, every call capped at maxTotalChargeUsd 1.00. Runs, datasets, inputs: raw/runs.md. Numbers and formulas: data.json, built by `python3 build/build_pv.py <folder>`; the tables here are printed from it by `python3 build/tables.py <folder>`; check output in build/checks.txt.

**Why this pair:** the calendar pair was Pedri vs Frenkie de Jong. De Jong has 298 LaLiga + 85 UCL minutes in 26/27 (under the 450-minute rule) and is flagged out with a calf injury, so it was swapped.

**Data cut-off:** Barça to Barça 3-0 Real Sociedad (19 Dec 2026, event 16462559), 18 LaLiga matches. PSG's league to 12 Dec (Paris FC), 14 Ligue 1 matches. Next: Espanyol v Barça 2 Jan, Lens v PSG 3 Jan, so nothing should go stale before publication.

## Identity (Sofascore)
| | Pedri | Vitinha |
|---|---|---|
| ID | 992587 | 902029 |
| Club | FC Barcelona (2817) | Paris Saint-Germain (1644) |
| Positions | MC, DM | MC |
| Shirt | 8 | 17 |
| Born / age | 2002-11-25 / 24 | 2000-02-13 / 26 |
| Height / foot | 174 cm / right | 172 cm / right |
| Contract | 2030-06-30 | 2029-06-30 |
| Market value (Sofascore estimate) | EUR 164m | EUR 130m |
| Strengths listed | Passing, Long balls, Playmaking | Long balls, High pressing, Playmaking |
| Attributes (att/tech/tac/def/cre) | 67/74/61/45/87 | 62/71/71/48/74 |
| Injury flag | none in the squad pull | not pulled |

## Minutes check (450 rule): both pass in the league alone
| Competition 26/27 | Pedri min / apps / starts | Vitinha min / apps / starts |
|---|---|---|
| League (LaLiga 97268 / Ligue 1 96127) | **1,168** / 17 / 13 | **905** / 12 / 10 |
| UCL (96518) | 310 / 5 / 5 | 524 / 6 / 6 |
| League + UCL | **1,478** / 22 / 18 | **1,429** / 18 / 16 |
| All club matches (career table) | 1,478 / 22 / 18 | 1,699 / 21 / 19 (adds Intercontinental Cup, Super Cup, Trophée des Champions, 90 each) |

Checks run in code:
```
OK   Pedri LaLiga 26/27: career row equals season page (blockedShots excluded: known mismatch) | 1168 min; differing fields: []
OK   Pedri UCL 26/27: career row equals season page (blockedShots excluded: known mismatch) | 310 min; differing fields: []
OK   Pedri LaLiga 26/27: number of match ratings equals appearances | 17 ratings, 17 appearances
OK   Pedri UCL 26/27: number of match ratings equals appearances | 5 ratings, 5 appearances
OK   Vitinha Ligue 1 26/27: career row equals season page (blockedShots excluded: known mismatch) | 905 min; differing fields: []
OK   Vitinha UCL 26/27: career row equals season page (blockedShots excluded: known mismatch) | 524 min; differing fields: []
OK   Vitinha Ligue 1 26/27: number of match ratings equals appearances | 12 ratings, 12 appearances
OK   Vitinha UCL 26/27: number of match ratings equals appearances | 6 ratings, 6 appearances
OK   laliga: clubs read match the league team list | 20 clubs, season field in file: None (97268)
OK   laliga: no player has more games or minutes than his club has league matches (league data, not another competition) | []; clubs with an ever-present on exactly 90 x matches: 12
OK   laliga: no player listed twice | []
OK   Pedri: row in the laliga team set equals his season page | 1168 min; differing fields: []
OK   ligue1: clubs read match the league team list | 18 clubs, season field in file: Ligue 1 26/27 (96127)
OK   ligue1: no player has more games or minutes than his club has league matches (league data, not another competition) | []; clubs with an ever-present on exactly 90 x matches: 12
OK   ligue1: no player listed twice | []
OK   Vitinha: row in the ligue1 team set equals his season page | 905 min; differing fields: []
OK   direct match identity | event 16938793
OK   Pedri LaLiga: lineup minutes, apps and starts sum to season page | lineups 1168/17/13, season 1168/17/13
OK   Pedri UEFA Champions League: lineup minutes, apps and starts sum to season page | lineups 310/5/5, season 310/5/5
OK   Vitinha: UCL minutes for this match within season total | no PSG lineups pulled: his minutes are checked against career row and team row only
```

## Key comparison (per 90 = total x 90 / minutes)
The leagues differ in strength and style. **UCL is the only same-competition comparison, and the samples are small (310 and 524 minutes, against mostly different opponents).** "Both" sums league and UCL; ratings are not combined.

| Per 90 unless stated | Pedri LaLiga | Vitinha Ligue 1 | Pedri UCL | Vitinha UCL | Pedri both | Vitinha both |
|---|---|---|---|---|---|---|
| Minutes / apps / starts | 1168 / 17 / 13 | 905 / 12 / 10 | 310 / 5 / 5 | 524 / 6 / 6 | 1478 / 22 / 18 | 1429 / 18 / 16 |
| Sofascore rating | 7.2 | 7.7 | 7.04 | 7.78 | n/a | n/a |
| goals (total) | 1 | 2 | 0 | 2 | 1 | 4 |
| assists (total) | 4 | 1 | 1 | 2 | 5 | 3 |
| keyPasses (total) | 35 | 19 | 10 | 9 | 45 | 28 |
| bigChancesCreated (total) | 2 | 4 | 5 | 2 | 7 | 6 |
| expectedAssists (total) | 3.11 | 2.3 | 1.02 | 0.93 | 4.13 | 3.23 |
| expectedGoals (total) | 0.74 | 1.54 | 0.37 | 0.45 | 1.11 | 1.99 |
| totalShots (total) | 12 | 21 | 4 | 10 | 16 | 31 |
| touches | 102.33 | 129.48 | 90.87 | 103.74 | 99.93 | 120.04 |
| accuratePasses | 80.06 | 111.28 | 70.84 | 82.79 | 78.13 | 100.83 |
| accurateOppositionHalfPasses | 52.24 | 66.23 | 45.87 | 43.28 | 50.91 | 57.82 |
| accurateFinalThirdPasses | 22.73 | 29.24 | 23.52 | 18.03 | 22.9 | 25.13 |
| accurateLongBalls | 2.77 | 9.55 | 4.65 | 7.56 | 3.17 | 8.82 |
| keyPasses | 2.7 | 1.89 | 2.9 | 1.55 | 2.74 | 1.76 |
| expectedAssists | 0.24 | 0.23 | 0.3 | 0.16 | 0.25 | 0.2 |
| totalShots | 0.92 | 2.09 | 1.16 | 1.72 | 0.97 | 1.95 |
| expectedGoals | 0.06 | 0.15 | 0.11 | 0.08 | 0.07 | 0.13 |
| successfulDribbles | 1.0 | 0.5 | 0.29 | 0.69 | 0.85 | 0.57 |
| tackles | 1.85 | 0.9 | 0.58 | 0.86 | 1.58 | 0.88 |
| interceptions | 0.31 | 1.19 | 1.74 | 1.2 | 0.61 | 1.2 |
| ballRecovery | 7.94 | 5.67 | 6.68 | 6.53 | 7.67 | 5.98 |
| defensiveContributions | 2.93 | 3.28 | 3.19 | 3.44 | 2.98 | 3.34 |
| possessionWonAttThird | 0.85 | 0.6 | 0.58 | 0.69 | 0.79 | 0.63 |
| totalDuelsWon | 4.24 | 1.79 | 1.16 | 1.89 | 3.59 | 1.83 |
| wasFouled | 1.31 | 0.3 | 0.29 | 0.17 | 1.1 | 0.25 |
| possessionLost | 11.02 | 10.64 | 10.74 | 12.71 | 10.96 | 11.4 |
| dispossessed | 1.08 | 0.5 | 2.03 | 0.52 | 1.28 | 0.5 |
| dribbledPast | 1.46 | 0.5 | 0.29 | 0.86 | 1.22 | 0.63 |
| fouls | 0.23 | 0.6 | 0.0 | 0.34 | 0.18 | 0.5 |
| kilometersCovered | 11.74 | 11.37 | 12.46 | 12.25 | 11.89 | 11.7 |
| numberOfSprints | 7.78 | 9.55 | 11.9 | 11.85 | 8.65 | 10.39 |
| passAcc_pct_recomputed | 91.5 | 92.9 | 92.1 | 90.1 | 91.6 | 92.1 |
| ownHalfPassAcc_pct | 95.0 | 97.4 | 96.6 | 93.1 | 95.3 | 95.9 |
| oppHalfPassAcc_pct | 89.7 | 90.1 | 89.8 | 87.5 | 89.7 | 89.4 |
| oppHalfShareOfPasses_pct | 66.5 | 61.4 | 66.4 | 53.8 | 66.5 | 59.1 |
| longBallAcc_pct | 67.9 | 76.2 | 88.9 | 74.6 | 73.2 | 75.7 |
| possessionLostPer100Touches | 10.8 | 8.2 | 11.8 | 12.3 | 11.0 | 9.5 |
| aerialDuels_total | 3 | 2 | 0 | 1 | 3 | 3 |
| Duels won % | 55 | 50 | 25 | 47.83 | n/a | n/a |
| Dribble success % | 65 | 71.43 | 20 | 57.14 | n/a | n/a |
| Errors to shot / goal (total) | 2 / 0 | 0 / 0 | 2 / 0 | 1 / 0 | 4 / 0 | 1 / 0 |
| Rating parts pass/def/drib/shot | 0.26/-0.03/0.29/-0.13 | 0.41/0.1/0.3/0.04 | 0.36/0.03/0.13/-0.24 | 0.4/-0.03/0.29/0.1 | n/a | n/a |

Goals note: one of Vitinha's two Ligue 1 goals in 26/27 was a penalty (penaltyGoals 1). Pedri has none.

Usage context: Pedri plays 87.5 passes per 90 against 707 a match for Barça in LaLiga (12.4%); Vitinha 119.7 against 732 for PSG in Ligue 1 (16.4%). Team totals are the sum of current squad rows, so passes by players who have left are missing.

## Percentiles
| Metric (per 90) | Pedri all pct (rank/138) | Vitinha all pct (rank/103) | Pedri central pct (rank/89) | Vitinha central pct (rank/71) |
|---|---|---|---|---|
| goals | 46 (75) | 82 (19) | 52 (43) | 84 (12) |
| assists | 87 (19) | 58 (44) | 90 (10) | 69 (23) |
| expectedGoals | 30 (97) | 69 (33) | 43 (51) | 71 (21) |
| expectedAssists | 91 (14) | 91 (10) | 95 (5) | 94 (5) |
| totalShots | 34 (92) | 90 (11) | 45 (49) | 94 (5) |
| keyPasses | 93 (11) | 78 (23) | 94 (6) | 77 (17) |
| bigChancesCreated | 44 (78) | 82 (19) | 56 (40) | 87 (10) |
| accuratePasses | 99 (2) | 100 (1) | 99 (2) | 100 (1) |
| accurateOppositionHalfPasses | 99 (2) | 100 (1) | 99 (2) | 100 (1) |
| accurateFinalThirdPasses | 97 (5) | 100 (1) | 97 (4) | 100 (1) |
| accurateLongBalls | 77 (32) | 100 (1) | 67 (30) | 100 (1) |
| touches | 99 (2) | 100 (1) | 99 (2) | 100 (1) |
| successfulDribbles | 61 (54) | 32 (70) | 73 (25) | 36 (46) |
| tackles | 61 (54) | 6 (97) | 51 (44) | 4 (68) |
| interceptions | 12 (122) | 61 (41) | 5 (85) | 61 (28) |
| tacklesPlusInterceptions | 35 (90) | 22 (81) | 26 (66) | 17 (59) |
| ballRecovery | 100 (1) | 78 (23) | 100 (1) | 71 (21) |
| defensiveContributions | 29 (98) | 29 (73) | 18 (73) | 24 (54) |
| possessionWonAttThird | 89 (16) | 59 (43) | 94 (6) | 60 (29) |
| groundDuelsWon | 55 (62) | 1 (102) | 62 (34) | 0 (71) |
| totalDuelsWon | 35 (90) | 0 (103) | 38 (56) | 0 (71) |
| wasFouled | 55 (62) | 3 (100) | 61 (35) | 0 (71) |
| possessionLost (lower is better) | 58 (58) | 61 (41) | 39 (55) | 51 (35) |
| dribbledPast (lower is better) | 17 (115) | 81 (20) | 15 (76) | 84 (12) |
| dispossessed (lower is better) | 36 (88) | 78 (23) | 28 (64) | 76 (18) |
| fouls (lower is better) | 100 (1) | 89 (12) | 100 (1) | 91 (7) |
| kilometersCovered | 91 (13) | 60 (42) | 88 (12) | 43 (41) |
| numberOfSprints | 27 (101) | 40 (62) | 41 (53) | 54 (33) |
| rating | 90 (15) | 99 (2) | 89 (11) | 99 (2) |
| accuratePassesPercentage | 91 (13) | 97 (4) | 86 (13) | 97 (3) |
| accurateLongBallsPercentage | 78 (31) | 93 (8) | 75 (23) | 91 (7) |
| totalDuelsWonPercentage | 77 (32) | 50 (51) | 65 (31) | 51 (35) |
| possessionLostPer100Touches (lower is better) | 90 (15) | 99 (2) | 84 (15) | 100 (1) |

**Method.** Every squad player's league season row for all 20 LaLiga and 18 Ligue 1 clubs (509 and 447 players), one club per read. Two sets, both 450+ league minutes:
- *All midfielders*: Sofascore position M. Set sizes **138 (LaLiga)** and **103 (Ligue 1)**. This label includes wide midfielders and many wingers.
- *Central midfielders*: position M and first detailed position MC, DM or AM. **89** and **71**. The fairer set for these two; names are in data.json.

Percentile = 100 x (others with a lower value + half of those level) / (set size - 1), on unrounded per-90 values, then rounded. Set size includes the player himself. Lower-is-better metrics (possession lost, dribbled past, dispossessed, fouls) are inverted, so a high percentile is always good; rank 1 = best. Because of rounding, 100 can appear for rank 1 only. A count field missing from a row counts as 0. Each player is ranked **inside his own league only**: a 100 in Ligue 1 is not the same as a 100 in LaLiga. 450 minutes is a lower share of the season in LaLiga (17-18 matches) than in Ligue 1 (14).

Is it league data? The rows carry no competition label. Evidence that they are 26/27 league rows: both players' own rows equal their LaLiga / Ligue 1 season pages on every compared field, no player has more games or minutes than his club has league matches, and 12 clubs in each league have an ever-present on exactly 90 x matches.

## Heatmap zones (shares of heatmap points, not the touches stat)
| | own / middle / final third % | opposition half % | left / central / right lane % | mean x |
|---|---|---|---|---|
| Pedri LaLiga (17 matches) | 15.0 / 61.4 / 23.6 | 62.8 | 33.7 / 43.8 / 22.5 | 53.3 |
| Vitinha Ligue 1 (12) | 14.9 / 64.9 / 20.2 | 57.6 | 27.6 / 45.8 / 26.6 | 51.7 |
| Vitinha UCL (6) | 25.8 / 59.6 / 14.6 | 46.0 | 24.6 / 43.4 / 32.0 | 47.0 |

x=0 own goal, x=100 opponent goal; low y = right side (checked against Hakimi, Espart and Lucas Hernández in event 16938793).

## Year on year (per 90)
| Player | Season | Min / apps / starts | Rating | G / A | Acc. passes | Pass % | Key passes | Recoveries | Tackles | Interceptions | Dribbles |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pedri | LaLiga 25/26 | 2107 / 29 / 23 | 7.56 | 2 / 9 | 80.39 | 91.6 | 2.73 | 6.96 | 2.14 | 1.03 | 1.62 |
| Pedri | LaLiga 26/27 | 1168 / 17 / 13 | 7.2 | 1 / 4 | 80.06 | 91.5 | 2.7 | 7.94 | 1.85 | 0.31 | 1.0 |
| Pedri | UCL 25/26 | 695 / 9 / 9 | 7.16 | 0 / 2 | 68.37 | 89.5 | 1.55 | 4.01 | 1.81 | 0.91 | 0.91 |
| Pedri | UCL 26/27 | 310 / 5 / 5 | 7.04 | 0 / 1 | 70.84 | 92.1 | 2.9 | 6.68 | 0.58 | 1.74 | 0.29 |
| Vitinha | Ligue 1 25/26 | 2121 / 29 / 24 | 7.58 | 1 / 7 | 109.14 | 93.8 | 1.44 | 5.81 | 1.02 | 1.15 | 0.55 |
| Vitinha | Ligue 1 26/27 | 905 / 12 / 10 | 7.7 | 2 / 1 | 111.28 | 92.9 | 1.89 | 5.67 | 0.9 | 1.19 | 0.5 |
| Vitinha | UCL 25/26 | 1544 / 17 / 17 | 7.58 | 6 / 1 | 92.62 | 93.3 | 1.52 | 5.54 | 1.46 | 0.99 | 0.35 |
| Vitinha | UCL 26/27 | 524 / 6 / 6 | 7.78 | 2 / 2 | 82.79 | 90.1 | 1.55 | 6.53 | 0.86 | 1.2 | 0.69 |

## Direct matches
**PSG 4-2 Barça, 20 Oct 2026**, UCL round 3, Parc des Princes, event 16938793: ID, date, teams, competition and score confirmed. HT 1-0. Goals: Doué 38, Espart 55, Lucas Hernández 72, Lamine Yamal 79, **Vitinha 81 (3-2)**, Fabián Ruiz 86. Pedri went off at 60 with the score 1-1 (Gavi on, no injury flag), so PSG scored three of their four after he left.

**Barça 1-2 PSG, 1 Oct 2025**, UCL 25/26 round 2, Olímpic Lluís Companys, event 14566650. Yes, they met. Goals: Ferran Torres 19, Mayulu 38, Gonçalo Ramos 90. Pedri off at 79.

| Match totals | Pedri Oct 2026 | Vitinha Oct 2026 | Pedri Oct 2025 | Vitinha Oct 2025 |
|---|---|---|---|---|
| Minutes | 60 | 90 | 79 | 90 |
| Rating | 6.3 | 7.9 | 7.2 | 6.5 |
| Touches | 51 | 69 | 60 | 75 |
| Accurate passes | 36 | 56 | 42 | 54 |
| Total passes | 38 | 65 | 44 | 65 |
| Pass accuracy % | 94.7 | 86.2 | 95.5 | 83.1 |
| Accurate opposition-half passes | 19 | 27 | 20 | 32 |
| Accurate long balls | 1 | 4 | 2 | 7 |
| Total long balls | 1 | 9 | 3 | 11 |
| Key passes | 1 | 0 | 2 | 0 |
| Big chances created | 1 | 0 | 0 | 0 |
| xA | 0.23 | 0.27 | 0.03 | 0.03 |
| Shots | 2 | 1 | 0 | 1 |
| xG | 0.19 | 0.03 | 0 | 0.01 |
| Goals | 0 | 1 | 0 | 0 |
| Recoveries | 7 | 4 | 3 | 11 |
| Interceptions | 3 | 0 | 0 | 1 |
| Tackles | 0 | 0 | 3 | 4 |
| Duels won | 0 | 0 | 9 | 4 |
| Duels lost | 2 | 1 | 3 | 2 |
| Possession lost | 4 | 10 | 7 | 14 |
| Errors to shot | 2 | 0 | 0 | 0 |
| Errors to goal | 0 | 0 | 0 | 1 |
| Carries | 18 | 28 | not listed | not listed |
| Km covered | 8.74 | 12.55 | 11.21 | 12.02 |

Average position Oct 2026 (x, y): Pedri 45.7, 60.1; Vitinha 46.2, 42.5. Both sides attack towards x=100 in this data, so the two are not on one shared pitch view. In "Errors to goal", Vitinha's 1 in Oct 2025 is Sofascore's tag; the match file does not say which goal, so do not guess.

## Pedri match by match (26/27)
| Date (UTC) | Match | Comp | Barça shape | Status | Min | Rating | Substitution |
|---|---|---|---|---|---|---|---|
| 2026-08-23 | Elche 0-5 FC Barcelona | LaLiga | 4-2-3-1 | sub on | 46 | 6.7 | 45': Pedri for Gavi |
| 2026-08-27 | FC Barcelona 2-0 Athletic Club | LaLiga | 4-3-3 | started | 85 | 8 | 85': João Cancelo for Pedri |
| 2026-08-31 | FC Barcelona 5-2 Rayo Vallecano | LaLiga | 4-2-3-1 | started | 77 | 6.7 | 77': João Cancelo for Pedri |
| 2026-09-06 | Valencia 0-5 FC Barcelona | LaLiga | 4-3-3 | started | 81 | 8.2 | 81': Gabriel Jesus for Pedri |
| 2026-09-09 | FC Barcelona 5-1 Feyenoord | UCL | 4-3-3 | started | 63 | 7.7 | 63': Marc Bernal for Pedri |
| 2026-09-13 | Levante UD 2-4 FC Barcelona | LaLiga | 4-3-3 | started | 66 | 6.9 | 66': Marc Bernal for Pedri |
| 2026-09-16 | FC Barcelona 7-2 Real Racing Club | LaLiga | 4-3-3 | started | 61 | 7.1 | 61': Gavi for Pedri |
| 2026-09-19 | Sevilla 1-3 FC Barcelona | LaLiga | 4-3-3 | started | 86 | 6.7 | 86': Marc Bernal for Pedri |
| 2026-10-10 | FC Barcelona 3-0 Getafe | LaLiga | 4-3-3 | sub on | 29 | 7.1 |  |
| 2026-10-13 | Galatasaray 1-4 FC Barcelona | UCL | 4-3-3 | started | 73 | 7.2 |  |
| 2026-10-17 | Real Betis 2-5 FC Barcelona | LaLiga | 4-2-3-1 | started | 90 | 7.3 |  |
| 2026-10-20 | Paris Saint-Germain 4-2 FC Barcelona | UCL | 4-2-3-1 | started | 60 | 6.3 | 60': Gavi for Pedri |
| 2026-10-25 | FC Barcelona 1-2 Real Madrid | LaLiga | 4-3-3 | started | 90 | 6.9 |  |
| 2026-10-31 | FC Barcelona 6-1 Deportivo Alavés | LaLiga | 4-3-3 | started | 45 | 7.2 | 46': Marc Bernal for Pedri |
| 2026-11-03 | FC Barcelona 3-0 Aston Villa | UCL | 4-2-3-1 | started | 69 | 6.7 | 69': Frenkie de Jong for Pedri |
| 2026-11-08 | Atlético Madrid 1-2 FC Barcelona | LaLiga | 4-1-4-1 | started | 90 | 7.4 |  |
| 2026-11-22 | FC Barcelona 3-2 Villarreal | LaLiga | 4-3-3 | started | 90 | 7.8 |  |
| 2026-11-25 | Sabah FK 1-4 FC Barcelona | UCL | 4-3-3 | started | 45 | 7.3 | 46': Dani Olmo for Pedri |
| 2026-11-29 | Deportivo de A Coruña 1-5 FC Barcelona | LaLiga | 4-3-3 | started | 90 | 8.1 |  |
| 2026-12-02 | FC Barcelona 2-1 Atlético Madrid | LaLiga | 4-2-3-1 | started | 90 | 6.8 |  |
| 2026-12-05 | FC Barcelona 4-1 Celta Vigo | LaLiga | 4-3-3 | sub on | 34 | 6.5 | 56': Pedri for Gavi |
| 2026-12-08 | FC Barcelona 2-1 Manchester City | UCL | 4-3-3 | out: Muscle Injury | 0 |  |  |
| 2026-12-12 | Málaga CF 0-6 FC Barcelona | LaLiga | 4-3-3 | out: Muscle Injury | 0 |  |  |
| 2026-12-19 | FC Barcelona 3-0 Real Sociedad | LaLiga | 4-3-3 | sub on | 18 | 7 | 72': Pedri for Dani Olmo |

- Started 18, came on 4 times, out injured for 2 LaLiga/UCL matches (City, Málaga; "Muscle Injury"). Also out of the Copa tie at Zaragoza (15 Dec, per that match's scrape log).
- **No injury-flagged substitution of Pedri in the incident data held.** He came on at 56 against Celta (5 Dec) and finished the match; the club then announced a mild right groin injury (press, see the City match sweep). He returned with 18 minutes against Real Sociedad.
- Played 90 in 6 of 18 starts. Taken off at half-time against Alavés and Sabah, no injury flag.
- Role: listed M in every lineup, in the pair of a 4-2-3-1 or the three of a 4-3-3. Sofascore gives no finer role per match.

## Discrepancies
1. **blockedShots**: the career table disagrees with the season pages (Pedri LaLiga 0 v 3, Vitinha Ligue 1 1 v 6). The season page adds up to total shots, so it is used; the field is dropped from the 25/26 blocks. All other compared fields match.
2. **Dataset order is not input order.** In dataset DlDES2ufrce2QH5UY Pedri is offset 0 and De Jong offset 1, the reverse of the first run. Files were matched on player ID.
3. Position M is broad (it includes wingers such as Kadile at Lens), hence the second, central set. The two sets give similar results for these two players.
4. Pedri's LaLiga figures in the Rodri-Bernal piece (1,150 min, 7.83 recoveries, 91.3% passing) were cut at 12 Dec. Current: 1,168, 7.94, 91.5%.
5. Vitinha appears in 12 of PSG's 14 league matches: no rating for Le Havre (30 Oct) or Nice (21 Nov). The reason was not pulled.

## Gaps
1. **No PSG lineups pulled** (18 more reads, over budget). Vitinha's minutes are checked against his career and team rows, not match by match; his per-match minutes, roles and substitutions are unknown apart from the two Barça games.
2. **Player heatmaps for the direct match unread**: `playerDetails` is over the 256 KB limit as one field and `heatmaps` came back empty. Average positions and shots are available.
3. **Pedri's UCL 26/27 heatmap not pulled**, so there is no UCL zone comparison. Pedri's 25/26 heatmap was over the limit when combined and was not re-read.
4. No UCL percentile set.
5. Players who left a club during the season are missing from the team rows, so the sets cover current squads only.
6. Vitinha's 25/26 figures come from the career table (no per-match league ratings for that season).
7. Substitution minutes are missing for Pedri in Getafe (on) and Galatasaray (off): no incident file held.
