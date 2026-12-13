# Scrape log: Rodri vs Marc Bernal (comparison, due Wed 16 Dec 2026 Sydney)
Prep run Mon 14 Dec 2026 (Sydney). Actor zen-studio/sofascore-scraper only, every call capped at maxTotalChargeUsd 1.00. Run and dataset IDs: raw/runs.md. Clean numbers and formulas: data.json (built by build/build_rb.py, then build/lineups_rb.py; heatmap zones and notes appended by a one-off snippet recorded in README.md).

**Data cut-off: Málaga 0-6 Barça, 12 Dec 2026 (event 16462535).** Zaragoza v Barça (Copa R32, 17625402) is 15 Dec 20:00 UTC, before publication. Copa minutes are not in these tables.

## Identity (Sofascore; team-2817-squad.json, profile-season-laliga2627.json)

| | Rodri | Marc Bernal |
|---|---|---|
| Sofascore ID | 827606 | 1526618 |
| Club | FC Barcelona (2817) | FC Barcelona (2817) |
| Positions | DM, MC | MC, DM |
| Shirt | 16 | 22 |
| Born / age | 1996-06-22 / 30 | 2007-05-26 / 19 |
| Height / foot | 191 cm / right | 193 cm / left |
| Contract | to 2030-06-30 | to 2029-06-30 |
| Market value (Sofascore estimate) | EUR 54m | EUR 39m |
| Squad injury flag (13 Dec pull) | none | none |
| Sofascore strengths | Long balls, Aerial duels, Playmaking | none listed |
| Attribute overview (current) | att 57, tech 69, tac 71, def 65, cre 70 | att 51, tech 58, tac 49, def 55, cre 47 |

Calendar confirmed: both are Barcelona central midfielders, both listed DM-capable.

Rodri transfer (rodri-pl2526-transfers.json): Manchester City to FC Barcelona, 2026-08-18, Sofascore fee "60M €". Earlier: Atlético to City 2019-07-04 (70M €), Villarreal to Atlético 2018-07-01 (20M €). Press reports of the fee differ (see sweep.md); use Sofascore's figure or say "a reported".

## Minutes (the 450-minute rule): both pass

| Competition 26/27 | Rodri min / apps / starts | Bernal min / apps / starts |
|---|---|---|
| LaLiga (season 97268) | **927** / 14 / 11 | **570** / 12 / 5 |
| UCL (season 96518) | 338 / 5 / 4 | 169 / 5 / 1 |
| LaLiga + UCL | **1,265** / 19 / 15 | **739** / 17 / 6 |

Bernal clears 450 in LaLiga alone (570), so **no calendar issue**. The lineup files reconcile exactly with these totals (lineup minutes LaLiga 927 / 570, UCL 338 / 169). His sample is 61% of Rodri's in LaLiga and he has only five league starts: flag the sample size in the piece.

Previous seasons pulled:
- Rodri, Premier League 25/26 (Man City): 1,513 min, 21 apps, 17 starts, rating 7.43. UCL 25/26 (City): 347 min, 5 apps.
- Bernal, LaLiga 25/26: 795 min, 22 apps, 9 starts, rating 6.89; plus UCL 25/26 241 min, Copa 25/26 259 min, Supercopa 26 min; LaLiga 24/25: 243 min (3 apps, before the ACL injury). Spain senior friendly 2026: 1 app, 59 min. Spain U21 qualifiers 25/26: 176 min.

## Key comparison facts (LaLiga 26/27, per 90 = total x 90 / minutes; data.json)

| Per 90 unless stated | Rodri | Bernal |
|---|---|---|
| Sofascore average rating | 7.66 | 6.85 |
| Accurate passes | 106.89 | 62.53 |
| Pass accuracy (Sofascore %) | 95.0 | 90.0 |
| Own-half / opposition-half pass accuracy % (derived) | 95.9 / 94.4 | 94.6 / 86.1 |
| Accurate opposition-half passes | 64.08 | 32.37 |
| Accurate final-third passes | 25.34 | 13.58 |
| Accurate long balls (accuracy %) | 6.99 (85.7%) | 1.26 (61.5%) |
| Key passes | 1.36 | 1.42 |
| xA | 0.15 | 0.07 |
| Touches | 124.47 | 83.53 |
| Tackles | 2.72 | 3.32 |
| Interceptions | 1.26 | 0.79 |
| Tackles + interceptions | 3.98 | 4.11 |
| Ball recoveries | 6.50 | 4.89 |
| Defensive contributions (Sofascore) | 5.83 | 5.68 |
| Duels won (total %) | 4.95 (69.9%) | 6.95 (58.7%) |
| Aerial duels won % (duels contested, season) | 78.6% (14) | 60.0% (15) |
| Dribbled past | 0.49 | 1.42 |
| Possession lost | 7.09 | 8.84 |
| Fouls committed | 0.87 | 2.05 |
| Errors leading to a goal / shot (season totals) | 1 / 2 | 0 / 0 |
| Goals / assists (season totals) | 1 / 1 | 0 / 2 |
| Season rating breakdown (pass / def / dribble / shot) | 0.34 / 0.13 / 0.26 / -0.03 | 0.11 / 0.01 / 0.13 / -0.34 |
| Match ratings range (LaLiga) | 6.7 to 9.0 (14) | 6.5 to 7.6 (12) |
| Heatmap: central lane share / own-mid-final third | 50.4% / 19-65-15 | 42.9% / 21-61-18 |

UCL 26/27 (small samples: 338 and 169 min): Rodri 94.2% passing, 86.8 accurate passes and 7.46 recoveries per 90, rating 7.08; Bernal 93.5%, 61.8 accurate passes, 5.33 recoveries, rating 6.52.

Year-on-year (same formula): Bernal's LaLiga recoveries went from 3.28 to 4.89 per 90 and accurate passes from 61.5 to 62.5; tackles 2.94 to 3.32. Rodri's last City league season (PL 25/26): 86.7 accurate passes, 6.36 recoveries, 2.44 tackles, 0.83 interceptions per 90, 90.1% passing; at Barça all of those are higher except duels won.

Barça midfield context (barca_midfield_context_laliga_2627 in data.json; ranks among the six with 450+ LaLiga min: Pedri, Rodri, Olmo, Eric García, Bernal, Fermín): Rodri ranks 1st for accurate passes per 90 and pass accuracy and rating, 2nd for recoveries behind Pedri (7.83). Bernal ranks 3rd of 6 for recoveries and defensive contributions. This is a squad set, not a league percentile set.

## The pivot question in the lineups (23 Barça LaLiga + UCL matches; raw/lineups/)

- **They have never started together.** Rodri started 15, came on 4 times; Bernal started 6, came on 11 times, was an unused sub 3 times.
- Both played in 14 matches. In 8, their minutes add up to 90 or 91 (consistent with a straight swap: Athletic, Rayo, Valencia, Racing, Getafe, PSG, Aston Villa, Málaga). In 6 they overlapped by an estimated 10 to 45 minutes (Feyenoord, Levante, Sevilla, Galatasaray, Alavés 45 min, Man City). Overlap is estimated from minutes only (sum minus 90, ignores stoppage time); confirm with match incidents before printing exact minutes.
- Bernal's six starts: Elche (Rodri not yet registered/in squad), Athletic and Rayo (Rodri off the bench), PSG away (Rodri off the bench), Atlético away 8 Nov and Villarreal 22 Nov (Rodri injured).
- Rodri not in the squad: Elche (23 Aug), Atlético (8 Nov), Villarreal (22 Nov), Sabah (25 Nov). The club reported a right biceps femoris injury after he went off at half-time v Aston Villa (3 Nov); see sweep.md. He returned as a sub at Deportivo (29 Nov, 33 min).
- Bernal not in the squad: Deportivo (29 Nov), Atlético (2 Dec), Celta (5 Dec); unused sub v Betis, Real Madrid and Sabah. Press: hip-area muscle overload (sweep.md). Back as a sub v City (20 min) and at Málaga (45 min, replacing Rodri at half-time per minutes).
- Formations (Sofascore lineup field): Barça 4-3-3 in 16 of the 23, 4-2-3-1 in 6, 4-1-4-1 once (Atlético away, Bernal start).
- Discrepancy: MD (6 Dec) says Bernal "se perdió" Sabah; the Sabah lineup lists him as an unused substitute. Go with the lineup (on the bench, did not play).

## Gaps

1. **LaLiga 26/27 percentiles: unreadable.** tournament 8 playerStatistics (run vXzlVzFSIFH1x6w4g) and topPlayers (71siJtqqyV2fj3L5u) are each a single item over 256 KB; fields/offset paging cannot split an array inside one item. Same gap as the Fermín profile. Options: a squad-by-squad pull of LaLiga DMs by playerIds (team list run 0binzIEbMFtRvC6df is ready), or keep the Barça-midfield comparison set and say so.
2. **Rodri careerStatistics unreadable** (one item over 256 KB). Covered by season pulls: LaLiga 26/27, UCL 26/27, PL 25/26, UCL 25/26. Not pulled: his 23/24 Ballon d'Or season or 24/25 (ACL) numbers, Nations League / World Cup 2026 minutes. Pull by season ID if the writer needs them.
3. No match incidents pulled, so substitution times and the exact overlap minutes are estimates.
4. Copa del Rey 26/27 (Zaragoza, 16 Dec Sydney) will not be in the data.
5. Per-90 distance and sprints: Sofascore also publishes its own kilometersCoveredPer90 (Bernal LaLiga 10.81) which differs from minutes-based 11.07; it likely uses tracked minutes. Use one method and say which.
6. lastMatches lists include matches where the player was an unused sub (e.g. Bernal v Betis, Real Madrid); use the lineup files, not lastMatches, for appearances.
