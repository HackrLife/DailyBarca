# CHECK A (data): Málaga CF v FC Barcelona preview, LaLiga 26/27 R16, event 16462535

Checker A, independent of the writer. Every value below was recomputed from `raw/*.json` with my own scripts in `preview/checks/checker-a/` (c01 to c06, outputs in `c0N.out`). I did not use data.json, chart-data values or the writer's code (chart-data/08 was opened only to read the stated percentile formula, which I then recomputed from raw). All 14 `charts/*.png` and the 4 `charts-x/*.png` were opened and read label by label.

Newest raw used: `raw/refresh-2026-12-11-{details,managers,lineups}.json` (run 5, 9zC965QQyiEWIr5So, 2026-12-10 ~23:37 UTC). Where it supersedes run 1 (lineups, missing players, manager, referee), the piece uses the refresh. Nothing in the piece is stale.

Legend: PASS = matches raw. ERROR = wrong, unsupported or unconfirmed; listed in OPEN ERRORS. NOTE = correct but worth knowing; not an error.

## 1. Event identity (c01)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 1 | Event 16462535, Málaga CF (2830) home v FC Barcelona (2817) | all | meta.json; refresh-2026-12-11-details.json | id 16462535, Málaga CF v FC Barcelona | PASS |
| 2 | LaLiga 26/27, round 16 | chart 14, captions | meta.json `tournament`, `season`, `round` | LaLiga, LaLiga 26/27, 16 | PASS |
| 3 | Saturday 12 Dec 2026, 17:30 UTC, 18:30 in Málaga | HTML p4, thread 5 | refresh startTimestamp 1797096600 | 2026-12-12 17:30 UTC, Saturday; 18:30 CET | PASS |
| 4 | La Rosaleda | HTML, thread 5 | refresh `venue` | La Rosaleda | PASS |
| 5 | Status not started, line-ups not confirmed | HTML, chart 14 | refresh `statusType`; refresh lineups `confirmed` | notstarted; false | PASS |
| 6 | "data we pulled late on Thursday still lists Funes as Málaga's manager" | HTML p3 | refresh-2026-12-11-managers.json homeManager; runs.md run 5 time | Juan Funes; pulled Thu 10 Dec 23:37 UTC | PASS |
| 7 | Flick is Barça manager (implied) | HTML | refresh managers awayManager | Hans-Dieter Flick | PASS |
| 8 | "No referee had been appointed when the data was pulled" | HTML | refresh details `referee` | null | PASS |

## 2. Table (c01, chart 01)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 9 | Barça 45 pts from 16, 15 W, 1 L, 62-18 | HTML, chart 01, thread 1 | teams-standings-lastMatches.json items[*].standings.tables[type=total].rows[team.id=2817] | P16 W15 D0 L1 62-18 Pts45 | PASS |
| 10 | Real Madrid eight behind | HTML, chart 01, thread 1 | rows[position=2] | RM 37, gap 8 | PASS |
| 11 | Málaga 5 pts from 15: 0 W, 5 D, 10 L, 13-34 | HTML, chart 01, thread 1 | rows[team.id=2830] | P15 W0 D5 L10 13-34 Pts5 | PASS |
| 12 | Eight from Getafe in 17th; six from Elche in 19th | HTML | rows[position=17,19] | Getafe 13 (8), Elche 11 (6) | PASS |
| 13 | "eight points from safety" | thread 1, chart 01 subtitle | rows[position=17] | 8 | PASS |
| 14 | Forty points first to last, one game difference | HTML | rows | 45-5 = 40; 16 v 15 | PASS |
| 15 | "Only Racing, with 35, have conceded more than their 34" | HTML | rows[].scoresAgainst | Racing 35; Málaga 34 (Real Sociedad also 34) | PASS |
| 16 | "Against the second-worst defence in the league" | HTML (Adeyemi para) | rows[].scoresAgainst; team-2830 ranks.goalsConceded | 34 GA, joint 2nd-most with Real Sociedad; Sofascore rank 19 | NOTE (joint; "second-worst" defensible) |
| 17 | Chart 01: all 20 rows, Pos/P/W/D/L/GF/GA/GD/xG/xGA/Pts | chart 01 | rows[] incl. expectedGoals, expectedGoalsAgainst | every cell matches (e.g. Barça xG 52.13, xGA 16.66; Málaga 14.42 / 27.84; Getafe 10.56 / 24.90) | PASS |
| 18 | Chart 01 relegation line under 17th | chart 01 | positions 18-20 | correct | PASS |

## 3. Form and streaks (c01, chart 02)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 19 | Barça nine in a row, all comps | HTML, chart 02, thread 4 | teams-standings-lastMatches.json items[id=2817].lastMatches; pregameForm-managers-teamStreaks.json teamStreaks.general[Wins] | 9 trailing wins; streak value 9 | PASS |
| 20 | Barça 32-11 across last ten (W9 D0 L1) | HTML, chart 02 | lastMatches (last 10 finished) | 32-11, 9-0-1 | PASS |
| 21 | Málaga won twice in last ten, both Copa (Sporting de Alcázar, CD Coria) | HTML, chart 02 | lastMatches items[id=2830] | 27 Oct 3-0 at Sporting de Alcázar; 3 Dec 2-0 at CD Coria | PASS |
| 22 | Málaga last ten 2-2-6, goals 15-22 | chart 02 | lastMatches | W2 D2 L6, 15-22 | PASS |
| 23 | Málaga last five league games five defeats | HTML | pregameForm.homeTeam.form; lastMatches LaLiga 26/27 | L L L L L | PASS |
| 24 | Barça no clean sheet in seven (all comps) | HTML, thread 4 | teamStreaks.general[Without clean sheet]; lastMatches | 7 (last clean sheet 3-0 Aston Villa, 3 Nov) | PASS |
| 25 | Chart 02: all 20 cards (dates, scores, opponents, venue, competition, W/D/L) | chart 02 | lastMatches | all match | PASS |
| 26 | City win "on Tuesday", 2-1; Málaga "four days after City" | HTML, standfirst | lastMatches id 16938782 startTime 2026-12-08 | Tue 8 Dec, 2-1; 4 days to 12 Dec | PASS |
| 27 | Sevilla game "Monday night"; "Two days later" (9 Dec) headline | HTML p1, p3 | malaga-match-16462511 startTime 2026-12-07T20:00Z | Monday 7 Dec; 9 Dec = two days later | PASS |

## 4. Season profiles (c02, chart 03)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 28 | Málaga 50% possession, 10th | HTML, chart 03 | team-2830-seasonStatistics-squad.json statistics.averageBallPossession, ranks | 50, rank 10 | PASS |
| 29 | Only two teams complete more dribbles (3rd) | HTML, chart 03 | ranks.successfulDribbles | rank 3; 165/15 = 11.0 | PASS |
| 30 | Málaga 0.96 xG a game, 19th | HTML, chart 03 | expectedGoals 14.4211/15; rank | 0.961, 19 | PASS |
| 31 | Málaga 1.60 big chances a game, 19th | HTML, chart 03 | bigChances 24/15; rank | 1.600, 19 | PASS |
| 32 | Málaga face 16.0 shots and 3.33 big chances a game | HTML, chart 03 | shotsAgainst 240, bigChancesAgainst 50 | 16.00, 3.33 | PASS |
| 33 | Goals prevented minus 3.73 | HTML | statistics.goalsPrevented | -3.7326 | PASS |
| 34 | Barça 3.88 goals, 3.26 xG a game | HTML, chart 03 | team-2817 goalsScored 62/16, expectedGoals 52.1277/16 | 3.875, 3.258 | PASS |
| 35 | Chart 03 other cells: Málaga 0.87 goals (19th), 11.1 shots (17th), 2.27 conceded; Barça 20.5 shots (1st), 5.94 big chances (1st), 12.5 dribbles (2nd), 68.6 poss (1st), 1.13 conceded, 7.3 shots faced, 2.44 big chances faced; ranks 1st for goals/xG | chart 03 | both team files | 0.867/19, 11.13/17, 2.267; 20.50/1, 5.94/1, 12.50/2, 68.625/1, 1.125, 7.25, 2.4375 | PASS |
| 36 | Alt 03: Málaga face "more than twice as many shots" | HTML alt | shotsAgainst per game | 16.0 v 7.25 | PASS |

## 5. Goal timing (c02, chart 04, x-04)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 37 | Málaga 16 of 34 conceded between 16 and 45, eight in each block | HTML, chart 04, x-04, thread 1, standfirst ("almost half") | team-2830 goalDistributions[type=overall] | 16-30: 8, 31-45: 8; total 34 (47%) | PASS |
| 38 | Barça scored 19 of 62 in that window | HTML | team-2817 goalDistributions overall | 10 + 9 = 19 of 62 | PASS |
| 39 | Barça six of 18 conceded after 75th minute | HTML x2, thread 4, alt 04 | same | 76-90: 6 of 18 | PASS |
| 40 | Chart 04 / x-04 all 24 bar labels (Barça 8,10,9,9,13,13 / 5,3,1,2,1,6; Málaga 2,1,3,2,2,3 / 3,8,8,4,4,7) | charts | same | all match | PASS |
| 41 | Alt 04 "Barça score in every block" | HTML alt | same | yes | PASS |

## 6. Málaga's last three (c03, charts 05, 06, 07, x-05)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 42 | Identity: R13 Osasuna 1-0 (22 Nov), R14 Málaga 3-4 Athletic (28 Nov), R15 Sevilla 6-1 (7 Dec) | HTML, chart 05/06/07, thread 2 | malaga-match-{16421117,16421128,16462511}-details… | as stated | PASS |
| 43 | Formations 4-4-2, 4-2-3-1, back three (3-5-2) | HTML, charts 05/06, thread 2 | homeFormation/awayFormation; lineups formation | 4-4-2, 4-2-3-1, 3-5-2 | PASS |
| 44 | xG 0.64 v 1.23, 1.92 v 3.41, 0.37 v 2.35 | HTML, chart 05, x-05, alt | statistics[ALL] expectedGoals | as stated | PASS |
| 45 | Totals xG 2.93 for, 6.99 against | HTML, chart 05, thread 2 | sum | 2.93, 6.99 | PASS |
| 46 | Big chances 6 made, 16 conceded (2v2, 4v8, 0v6) | HTML, chart 05, thread 2 | statistics bigChanceCreated | 6, 16 | PASS |
| 47 | "Eleven goals conceded" (header) | HTML h2 | scores | 1+4+6 = 11 | PASS |
| 48 | Sevilla: one Málaga shot on target | HTML p2 | statistics shotsOnGoal | 1 | PASS |
| 49 | Sevilla: level after 13 min via Sevilla own goal; Isaac Romero 85' for 6-1 | HTML p1, p2, ending | incidents | Kike Salas OG 13' (Sevilla player); Romero 85' | PASS |
| 50 | Sevilla scored 8th and 30th min before half-time | HTML | incidents | 8', 30' | PASS |
| 51 | Athletic: 4-1 at half-time; goals 27, 34, 38, 44; second half 2-0 (Niño 49, 82) | HTML, thread 2 ("1-4 at half-time") | incidents, homeScoreHalftime | HT 1-4; 27/34/38/44; Niño 49, 82 | PASS |
| 52 | Six of the 11 conceded in last three fell 16-45 | HTML | incidents | 20; 27,34,38,44; 30 = 6 | PASS |
| 53 | Half of Málaga's 32 shots outside the box (16 inside) | HTML, chart 07 subtitle | shotmap playerCoordinates; box = x ≤ 15.71, 20.35 ≤ y ≤ 79.65 (16.5 m / 40.3 m on 105x68) | 32 shots with xG (stats total also 32); 16 inside | PASS (NOTE: one shot at x=16.0 sits 0.3 m outside; a looser box gives 17) |
| 54 | Opponents took 35 of 43 from inside | HTML, chart 07 | shotmap | 35 of 43 | PASS |
| 55 | Conceded shot-xG sum 7.27 v official 6.99; Athletic 3.58 v 3.41 | HTML | shotmap xg sum | 7.2688; 3.576 | PASS |
| 56 | Chart 07 "32 shots · 3 goals" / "43 shots · 11 goals"; Salas OG not shown | chart 07 | shotmap | 32 with xG, 3 goals with xG (+1 OG without xG); 43, 11 | PASS |
| 57 | Alt 07: conceded goals "with most of the goals from inside the six-yard area and penalty spot" | HTML alt | shotmap goal coordinates | only 2 of 11 inside six-yard box; 8 of 11 from central positions within ~12.6 m | ERROR (open error 4) |
| 58 | Chart 06 starters, shirt numbers, labels, "Málaga 0-1 / 3-4 / 1-6", dates | chart 06 | lineups-averagePositions files | all 33 starters and numbers match | PASS |
| 59 | Alt 06 "a back three with Puga high on the right at Sevilla" | HTML alt | averagePositions | Puga y 19.8 (wide right), x 38.2 (highest of the back line) | PASS |
| 60 | Predicted Málaga shape "a back three again, this time a 3-4-2-1" | HTML | refresh lineups home.formation | 3-4-2-1 (run-1 prediction was 3-5-2; refresh supersedes) | PASS |

## 7. Players (c04, charts 08, 09, 10, 12, 13, x-12)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 61 | Niño 7 goals, 730 min, 4.07 xG, 15 of 28 shots on target | HTML, chart 08, thread 3 | players-profile…offset9-8.json items[id=1402927].seasonStatistics.statistics | 7, 730, 4.0721, 15/28 | PASS |
| 62 | Niño is 22 | HTML, thread 3 | `age`, dateOfBirth 2004-06-19 | 22 | PASS |
| 63 | Pizza set: nine attackers with 300+ min, 4 Málaga + 5 Barça | HTML caption, chart 08 | minutes | Niño 730, Chupete 1025, Larrubia 1211, P. Martínez 698, Raphinha 1117, Fermín 934, Gordon 947, Adeyemi 630, Jesus 308 | PASS |
| 64 | Pizza values: Goals 0.86, xG 0.50, Shots 3.45, SoT 1.85, Box 5.30, Aerials 1.48, KP 0.74, Dribbles 0.86, G-xG +0.36 | chart 08 | per 90 = total/min*90 | 0.863, 0.502, 3.452, 1.849, 5.301, 1.479, 0.740, 0.863, +0.361 | PASS |
| 65 | Pizza percentile bands (formula (below + 0.5 equal)/8) | chart 08 colours | recomputed within set | Goals 75 (70+), xG 62.5 (50-69), Shots 75, SoT 87.5, Box 50 (50-69), Aerials 87.5, KP 12.5 (<50), Dribbles 25 (<50), G-xG 87.5 | PASS (all colours right) |
| 66 | Alt 08 "high for goals, shots on target, aerials won and goals minus xG; low for key passes and dribbles" | HTML alt | same | yes | PASS |
| 67 | Only Raphinha more SoT per 90 than Niño | HTML | per 90 | Raphinha 2.18 > Niño 1.85 > Gordon 1.71 | PASS |
| 68 | Niño 1.48 aerials won per 90, beaten only by Chupete | HTML | per 90 | Chupete 1.67 > Niño 1.48 | PASS |
| 69 | Niño 0.74 key passes per 90 | HTML | keyPasses 6 | 0.740 | PASS |
| 70 | Chupete 4.21 xG, one goal | HTML, thread 3 | items[id=1913386] | 4.2126, 1 | PASS |
| 71 | Larrubia 36 dribbles, 46 tackles, 1,211 min, no goals | HTML x2 | items[id=1002405] | 36, 46, 1211, 0 | PASS |
| 72 | Pablo Martínez 2.97 key passes per 90, most of the nine | HTML x2, chart 13 | items[id=927066] keyPasses 23 / 698 | 2.966; next Adeyemi 2.57 | PASS |
| 73 | Chart 09 all 36 cells and minutes; Cajuste 170 min | chart 09 | per 90 | all match (e.g. Larrubia Tkl 3.42, Drb 2.68; Chupete Aer 1.67) | PASS |
| 74 | Alt 09 leaders (Niño goals/xG/SoT/box; Larrubia dribbles/tackles; P. Martínez KP/xA) | HTML alt | per 90 | correct | PASS |
| 75 | Chart 09 caption "Málaga's four most-used attackers" | HTML caption | only 5 Málaga players were pulled (runs.md run 4); no squad minutes in raw | unsupported: Joaquín Muñoz (started all three of the last three games) was not pulled, so "most-used" cannot be shown | ERROR (open error 5) |
| 76 | Raphinha 21 goals, 1,117 min, 15.45 xG | HTML, thread 4 | items[id=831005] | 21, 1117, 15.4488 | PASS |
| 77 | Raphinha in the predicted XI | HTML | refresh lineups away players | starter (run 1 had him out; refresh supersedes; scrape-log line is stale but not in the piece) | PASS |
| 78 | Fermín 8 goals, 6 assists, 934 min | HTML | items[id=1153270] | 8, 6, 934 | PASS |
| 79 | Adeyemi 2 goals from 6.37 xG, 12 big chances missed, 630 min | HTML, thread 4 | items[id=940054] | 2, 6.3739, 12, 630 | PASS |
| 80 | Adeyemi ten box touches per 90, most in group | HTML | touchesInOppBox 70/630 | 10.00; next Gordon 8.08 | PASS |
| 81 | Gabriel Jesus 308 min | HTML caption, chart 10 | items[id=794839] | 308 | PASS |
| 82 | Chart 10 all 40 cells and minutes | chart 10 | per 90 | all match | PASS |
| 83 | Alt 10 "Raphinha leads goals, xG and shots on target; Fermín leads key passes alongside Adeyemi; Adeyemi leads box touches, dribbles and big chances missed" | HTML alt | per 90 | Adeyemi leads key passes (2.57 v Fermín 2.51) and xA (0.27 v 0.25); Fermín leads nothing | ERROR (open error 6) |
| 84 | Niño aerials 12 of 29, 41.4% | HTML x2, chart 12, x-12, thread 3 | aerialDuelsWon 12, aerialLost 17 | 41.38% | PASS |
| 85 | Cubarsí aerials 31 of 41, 75.6%; 1,052 min | HTML x2, chart 12, x-12, thread 3 | items[id=1402913] | 31/41 = 75.61%; 1052 | PASS |
| 86 | Chart 12 / x-12 other bars (Niño 0.86/1.85/5.30/0.50/1.48; Cubarsí Int 1.45, Tkl 1.20, Clr 4.02, Rec 3.08, Aer 2.65) | charts | per 90 | all match | PASS |
| 87 | Rodri 882 min, P. Martínez 698 min | HTML, chart 13 | minutesPlayed | 882, 698 | PASS |
| 88 | Rodri 1.33 KP; 104.4 passes completed at 94.9%; 6.22 recoveries; loses ball 6.9 v 14.2 | HTML, chart 13 | items[id=827606], [id=927066] | 1.327; 104.39; 94.90%; 6.224; 6.939 v 14.183 | PASS |
| 89 | Chart 13 other bars (xA 0.14/0.17, final third 24.7/9.3, passes 34.2, rec 3.87, tackles 2.65/1.16, int 1.33/0.64) | chart 13 | per 90 | 0.142/0.170, 24.69/9.28, 34.17, 3.868, 2.653/1.160, 1.327/0.645 | PASS |
| 90 | Alt 13 "loses the ball half as often" | HTML alt | possessionLost | 6.9 v 14.2 | PASS |

## 8. Head-to-head (c05, chart 11)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 91 | Last ten: Barça 6, Málaga 2, draws 2 | HTML, chart 11 | headToHead-matches-matchContext.json headToHead.teamDuel; headToHeadMatches (finished, last 10) | awayWins 6, homeWins 2, draws 2; same from match list | PASS |
| 92 | Goals 11-4; 15 in ten games | HTML, chart 11 | headToHeadMatches | Barça 11, Málaga 4 | PASS |
| 93 | Every finished meeting since Aug 2013, all LaLiga | chart 11, caption | headToHeadMatches | 10 finished since 25 Aug 2013, all LaLiga | PASS |
| 94 | Last meeting 2-0 Barça at La Rosaleda, 10 Mar 2018 | HTML | id 7490787 | Málaga 0-2 Barça, 2018-03-10 | PASS |
| 95 | Málaga's last win 2-0 at home, April 2017, eleven months earlier | HTML, alt 11 | id 7127734 | 2017-04-08 Málaga 2-0 | PASS |
| 96 | Not met in more than eight years | HTML | dates | 10 Mar 2018 to 12 Dec 2026 = 8 y 9 m | PASS |
| 97 | Chart 11: ten cards, dates, scores, home/away | chart 11 | headToHeadMatches | all match | PASS |

## 9. Availability and predicted line-ups (c05, chart 14, x-14)

| # | Claim | Where | Raw path | Recomputed | Result |
|---|---|---|---|---|---|
| 98 | Barça out: Lamine Yamal (muscle), Pedri (muscle), De Jong (calf), Bardghji (cruciate ligament), Espart (ankle), Abdelkarim (thigh) | HTML, thread 4 | refresh-2026-12-11-lineups.json away.missingPlayers | exactly these, type missing | PASS |
| 99 | Pesquer away with national team; Christensen doubtful, physical discomfort | HTML, thread 4 (Christensen) | same | national_team; doubtful, Physical Discomfort | PASS |
| 100 | Málaga out: Dotor, Lobete, Rafa Garrido | HTML | refresh home.missingPlayers | exactly these three | PASS |
| 101 | Aznou and Pastor listed doubtful on Wednesday, no longer listed | HTML | lineups-headToHeadMatches.json (run 1, Wed 9 Dec 23:36 UTC) v refresh | doubtful in run 1; absent in refresh | PASS |
| 102 | Barça predicted 4-3-3: Joan García; Eric García, Cubarsí, Gerard Martín, Cancelo; Rodri, Olmo, Bernal; Adeyemi, Raphinha, Gordon | HTML, chart 14, x-14, thread 5, alt | refresh away | identical names and order | PASS |
| 103 | Málaga predicted 3-4-2-1: Herrero; Puga, Recio, Murillo; Joaquín Muñoz, Merino, Cajuste, Salinas; Larrubia, Pablo Martínez; Niño | HTML, chart 14, x-14, thread 5, alt | refresh home | identical names and order | PASS |
| 104 | Chupete on the bench (not in XI); Fermín not in Barça XI | HTML, h2 | refresh | neither starts | PASS |
| 105 | h2 "Olmo, Bernal And Cancelo In" | HTML | refresh v run-1 XI | all three new to the predicted XI | PASS |
| 106 | Chart 14 flank order ("right to left") | chart 14 | refresh order | Barça back line Eric García at the right side of the team, Cancelo left; Málaga Puga right; consistent with stated rule | PASS |

## 10. Consistency, house rules (c06)

| # | Check | Result |
|---|---|---|
| 107 | HTML body text = draft.md body text (comments/markdown stripped) | PASS (only difference is my tag-stripping space before "." after beIN link; HTML source is `beIN Sports</a>.`) |
| 108 | Every number in HTML = every number in draft.md, same order | PASS |
| 109 | preview .md title/standfirst = draft title/standfirst | PASS |
| 110 | Thread numbers = HTML numbers (45/16, 8, 5/15, 16 of 34, 2.93/6.99, 6/16, 7/730/4.07/15/28, 4.21, 41.4/75.6, 21/1,117, 2/6.37/12, 9 wins, 7, 6 of 18, XIs) | PASS |
| 111 | Thread character counts (claimed 300/342/283/337/335) | PASS (len() identical) |
| 112 | "Sofascore" in HTML text, alt text or attributes | PASS (0) |
| 113 | "Sofascore" in thread text | PASS (0) |
| 114 | charts-x PNGs (x-04, x-05, x-12, x-14) = their charts/ versions | PASS. NOTE: every PNG carries a small "Data: Sofascore" footer credit (image, not text) |
| 115 | Stale data | PASS: manager, referee, XIs and absences all from the 10 Dec refresh |

## 11. Quotes and attributed reporting (checked against sweep.md; WebFetch tried once per link)

WebFetch result for every host: `getaddrinfo ENOTFOUND` (www.barcablaugranes.com, www.andaluciainformacion.es, www.futbolfantasy.com, www.101tv.es, futeros.com, www.canalsur.es). None could be confirmed on the page. These hosts need to be allowed in the session's network settings to verify.

| # | Item | Where | sweep.md | Page check | Result |
|---|---|---|---|---|---|
| 116 | Flick: "There is a long way to go, but we made a big step forwards." (Barça Blaugranes) | HTML | #21, identical wording, link identical, SNIPPET | blocked | ERROR (open error 1) |
| 117 | Andalucía Información headline «El Málaga CF y Funes separan sus caminos... y Bravo asume el cargo de forma interina» | HTML | #25, identical wording and link, SNIPPET | blocked | ERROR (open error 2) |
| 118 | FútbolFantasy «Marc Bernal y João Cancelo ya están disponibles tras regresar a la convocatoria frente al City» | HTML | #5, identical wording and link, SNIPPET | blocked | ERROR (open error 3) |
| 119 | "Funes apologised to the fans afterwards, by Canal Sur's account, with the home crowd chanting about relegation" | HTML | #29: "Funes pidió disculpas a la afición" is a snippet paraphrase not tied to one outlet; the Canal Sur item in the sweep is only the headline "El Sevilla sentencia a Funes…"; an Andalucía Información crónica is listed alongside | blocked; attribution to Canal Sur specifically not supported by sweep | ERROR (open error 7) |
| 120 | 101TV: Bravo will sit on the bench v Barça (paraphrase, no quote marks) | HTML | #26 headline, matches | blocked | NOTE: unverified attributed reporting, acceptable as worded |
| 121 | Futeros: exit not official, termination still being negotiated (paraphrase) | HTML | #25, matches | blocked | NOTE: as above |
| 122 | Thread 2: "Spanish outlets report Funes is on his way out, with reserve-team coach Francis Bravo expected on the bench." | thread | #25/#26 | n/a | PASS (attributed, no quote marks) |
| 123 | FútbolFantasy raised possible rest for Olmo; flagged Chupete bench risk | HTML | #13, #39 | blocked | NOTE: unverified paraphrase |
| 124 | beIN: Zaragoza in the Copa next Tuesday (15 Dec) | HTML | #11 | not fetched (hosts blocked) | NOTE: unverified paraphrase |
| 125 | LiveScore lists Aarón Ochoa out | HTML | #36 | not fetched | NOTE: unverified paraphrase; Ochoa is NOT in the raw missingPlayers list (old or refresh), so the "also" attribution to LiveScore is the right framing |
| 126 | Translations of the two Spanish quotes | HTML | sweep translations | match sweep wording | PASS |

## Totals

- Items checked: 126
- PASS: 113
- NOTE (correct or acceptable as worded, no fix required): 6 (#16, 120, 121, 123, 124, 125)
- ERROR: 7 (all open; 0 numeric errors in prose, thread or chart labels)

## OPEN ERRORS

1. **Flick quote unconfirmed on the page** (HTML, Rotation paragraph). Old: `After City, Flick told reporters, in <a href="https://www.barcablaugranes.com/...">Barça Blaugranes'</a> English version: "There is a long way to go, but we made a big step forwards."` → New: `After City, Flick said his side had taken a big step forward but still had a long way to go, according to <a href="https://www.barcablaugranes.com/...">Barça Blaugranes</a>.` (or cut the sentence). Same change in draft.md.

2. **Andalucía Información headline quoted but unconfirmed** (HTML p3). Old: `ran the headline «El Málaga CF y Funes separan sus caminos... y Bravo asume el cargo de forma interina» ("Málaga CF and Funes part ways… and Bravo takes over on an interim basis").` → New: `reported that Málaga and Funes had parted ways and that Francis Bravo would take charge on an interim basis.` Same in draft.md.

3. **FútbolFantasy line quoted but unconfirmed** (HTML, Barça absentees section). Old: `The good news is in FútbolFantasy's report: «Marc Bernal y João Cancelo ya están disponibles tras regresar a la convocatoria frente al City» ("Marc Bernal and João Cancelo are now available after returning to the squad against City").` → New: `The good news is in FútbolFantasy's report, which said Marc Bernal and João Cancelo are available again after returning to the squad against City.` Same in draft.md. (Both are also in the refresh predicted XI, so the substance stands.)

4. **Alt text, chart 07 shot map, wrong description** (HTML img alt). Raw shotmap: only 2 of the 11 goals Málaga conceded came from inside the six-yard box; 8 of 11 came from central positions within about 12.6 m. Old: `with most of the goals from inside the six-yard area and penalty spot` → New: `with eight of the 11 goals scored from close range, between the six-yard box and the penalty spot` . Same in draft.md alt.

5. **Chart 09 caption claim unsupported** (HTML figcaption and draft.md). Only five Málaga players were pulled; Joaquín Muñoz (starter in all three recent games) was not, so "most-used" cannot be shown from raw. Old: `Málaga's four most-used attackers, LaLiga 26/27, per 90. Minutes in brackets.` → New: `Four Málaga attackers pulled for this preview, LaLiga 26/27, per 90. Minutes in brackets.`

6. **Alt text, chart 10 Barça matrix, wrong leader** (HTML img alt). Raw per 90: key passes Adeyemi 2.57 > Fermín 2.51; xA Adeyemi 0.27 > Fermín 0.25. Old: `Raphinha leads goals, xG and shots on target; Fermín leads key passes alongside Adeyemi; Adeyemi leads box touches, dribbles and big chances missed` → New: `Raphinha leads goals, xG and shots on target; Adeyemi leads key passes, xA, box touches, dribbles and big chances missed, with Fermín close behind on key passes and xA` . Same in draft.md alt.

7. **Canal Sur attribution not supported by sweep and unconfirmed on the page** (HTML p2). sweep #29 records "Funes pidió disculpas a la afición" as an unattributed snippet paraphrase; the Canal Sur entry is only a headline that says nothing about an apology or chants. Old: `Funes apologised to the fans afterwards, by <a href="https://www.canalsur.es/...">Canal Sur's</a> account, with the home crowd chanting about relegation.` → New: cut the sentence, or, if kept: `Spanish match reports said Funes apologised to the fans afterwards, with the home crowd chanting about relegation.` (no single-outlet attribution until a page is read). Same in draft.md.

## Scripts

`preview/checks/checker-a/c01_identity_table_form.py`, `c02_season.py`, `c03_last3.py`, `c04_players.py`, `c05_h2h_lineups.py`, `c06_consistency.py`; outputs `c01.out` … `c06.out`. Run from any directory with `python3 <script>`; they read only `raw/` (c06 reads the piece files).
