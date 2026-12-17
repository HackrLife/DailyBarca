# Check A (data), round 3: Rodri vs Marc Bernal

**Files checked (17 Dec):**
- draft.md, rodri-vs-marc-bernal.md and .html, all saved at 00:06.
- chart-data: 01, 05, 11 and 12 were rewritten at 00:04-00:05; the rest were unchanged since 23:57.
- Rendered charts 05, 11 and 12 (PNG), opened and read label by label.

I re-derived every number from the raw files, not only the changed ones. The draft was not edited.

## Method

- **Same as rounds 1 and 2:** see check-a.md and check-a-r2.md.
- **New this round:** Bernal's per-match LaLiga splits, re-derived independently from `raw/lineups/*.json`. The fields used are `statistics.minutesPlayed`, `totalTackle`, `wonTackle`, `duelWon`, `duelLost`, `aerialWon` and `aerialLost`, plus each player's `substitute` flag.
  - Groups: all matches, Elche, without Elche, starts, and off the bench.
  - Season totals cross-check: the 12 LaLiga rows sum to the season totals in `season-ratings-laliga2627.json` (21 tackles, 11 won, 44 duels won, 31 duels lost, 9 aerials won, 6 aerials lost, 570 minutes).
- **League order:** checked against the Barça team lastMatches (`matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/team-2817-next-last-standings.json`), including `round` and the half-time scores (`homeScoreDetail` and `awayScoreDetail.period1`).
- **Scripts:** in `/tmp/claude-0/-home-user-DailyBarca/08af4559-f9a5-58b7-be2f-3efa613f0bd4/scratchpad/` (check2.py to check7.py, plus inline runs).

## Summary

| Block | Items | PASS | FAIL |
|---|---|---|---|
| A. Draft prose, headings, captions, standfirst | 215 | 215 | 0 |
| B. Quotes (7 x 6 checks) | 42 | 42 | 0 |
| C. Export parity (title, standfirst, 71 blocks, 7 links, 12 alt, 12 captions) | 104 | 104 | 0 |
| D. Chart-data JSON (678), rendered PNG labels on charts 05/11/12 (110), derived.json tackle splits (112) | 900 | 900 | 0 |
| E. Bans, scope, cut-off | 13 | 13 | 0 |
| **Total** | **1274** | **1274** | **0** |

The round-2 FAIL is fixed: "argued this week" is now "argued on 13 December". No new error was found. The notes and warnings below are not FAILs. Read them before sign-off.

## The items the coordinator asked about

| Claim | Location | Raw re-derivation | Result |
|---|---|---|---|
| Elche: 8 tackles, 1 won, 80 min | draft line 59 | offset09-match-16416311: totalTackle 8, wonTackle 1, minutesPlayed 80, substitute false | PASS |
| Elche on 23 Aug was "Barça's first league match of the season" | line 59 | Elche 2026-08-23 is Barça's earliest LaLiga match. The 17 LaLiga matches to 12 Dec begin with Elche on 23 Aug; everything before it in the team list is a friendly | PASS (note N1) |
| Season tackles 3.32 v 2.72 | line 64 | 21 x 90 / 570 = 3.316; 28 x 90 / 927 = 2.718 | PASS |
| Without Elche: 13 tackles in 490 min = 2.39, "fewer than Rodri" | line 64 | 13 x 90 / 490 = 2.388, below 2.72 | PASS |
| Starts: 20 tackles in 370 min (4.86) | line 64, derived | Elche 8 + Athletic 1 + Rayo 4 + Atlético 4 + Villarreal 3 = 20; minutes 80 + 63 + 64 + 74 + 89 = 370 | PASS |
| Bench: 1 tackle in 200 min (0.45) | line 64 | 7 sub appearances: 28 + 24 + 29 + 10 + 19 + 45 + 45 = 200; one tackle, at Alavés | PASS |
| "Bernal won 10 of his other 13" | line 64 | wonTackle without Elche: 1 + 2 + 1 + 3 + 3 = 10 | PASS |
| "that gap is Elche too" | line 64 | Without Elche Bernal wins 76.9% (10/13), more than Rodri's 64.3% | PASS |
| Chart 05 caption, "eight of his 21 tackles came at Elche" | line 62 | 8/21 | PASS |
| Chart 05 footnote, "tackles 28 v 21, recoveries 67 v 31. 8 of Bernal's 21 tackles came v Elche" | PNG | season totals | PASS |
| Without Elche: duels won 6.61 v Rodri 4.95 | line 155 | (44 - 8) x 90 / 490 = 6.612; 51 x 90 / 927 = 4.951 | PASS |
| 36 of 44 duels won came in starts | line 155 | 8 + 4 + 10 + 9 + 5 = 36 | PASS |
| 8 of 9 aerials won came in starts | line 155 | 0 + 2 + 2 + 2 + 2 = 8; bench 1 (Levante) | PASS |
| Radar: "a lead built mostly in one match" | line 32 | Without Elche, Bernal's tackle rate (2.39) falls below Rodri's | PASS |
| Pizza: "first for duels won and, thanks to Elche, tackles" | line 99 | Set order on tackles: Bernal 3.32, Rodri 2.72, Eric García 2.26. Without Elche, Bernal (2.39) would be 2nd | PASS |
| Rating passing component 0.34 v 0.11; shooting -0.03 v -0.34 | line 99 | `seasonRatingBreakdown.passValue` and `shotValue` | PASS |
| "The shooting gap is the bigger one" | line 99 | shooting gap 0.31, passing gap 0.23 | PASS |
| Standfirst: "Bernal wins more duels and more headers" | line 3 | 6.95 v 4.95; aerials won 1.42 v 1.07 per 90 | PASS |
| "a safe circulator in his own half ... as at Málaga" | line 157 | Málaga lineup: accurateOwnHalfPasses 40 of 40 | PASS |
| "often in a match Barça are winning" | line 112 | Barça led at half-time in 9 of Bernal's 11 sub appearances (level at Sevilla and Galatasaray) and won all 11 | PASS (W1) |
| Chart 11 re-render | PNG | All 14 bars match the lineup minutes, segment by segment:<br>Athletic 63/27, Rayo 64/26, PSG 60/30 (Bernal first)<br>Valencia 62/28, Racing 61/29, Getafe 71/19, Villa 45/45, Málaga 45/45<br>Feyenoord 63/20/7, Levante 66/24, Sevilla 80/10, Galatasaray 73/17, Alavés 45/45, City 70/20<br>Asterisks on Alavés, City and Málaga only, matching the incident files. Axis label and footnote are consistent | PASS |
| Chart 12 re-render | PNG | All 36 value labels match raw at 1-2 dp. Panel keys (795 / 570 / 1,513 / 927 min) and footnote (aerials contested 31 then 15; 50 then 14) are correct | PASS |
| Chart-data 12 deltas | json | all 18 equal the unrounded difference to 2 dp | PASS |

## Notes and warnings (not FAILs)

- **N1, "first league match".** Elche was matchday **2** (`round` 2). Matchday 1, at home to Athletic, was played later, on 27 Aug. "First league match of the season" is right by date. It would be wrong only if someone rewrote it as "matchday 1" or "opening round".
- **W1, line 145.** "The score at the moment he came on is not in our data" is slightly too strong. The half-time score is in the raw. For Bernal's three half-time entries the score when he came on is therefore known: Alavés 4-0, Aston Villa 1-0, Málaga 0-3. For the other eight, only the half-time score is known (Barça level in two, ahead in six). Line 112 ("often in a match Barça are winning") is supported. Suggested: "is in our data only for his three half-time entries".
- **W2, charts.** Every rendered chart carries a small "Data: Sofascore" attribution at the bottom left. This is chart-lib house style (`rb_charts.py`: attribution "Data: Sofascore"). It is not in the article text, headings, captions or standfirst, so it is not a breach of the brief as written. If the ban is meant to cover chart images as well, the attribution needs removing.
- **W3, line 143.** "The first is sample size" now has no lead-in, because "Three warnings before the verdict" was cut. The heading names three themes, and line 149 still says "all three warnings". This is a style issue, not data; it is flagged for the editor.
- **W4, unchanged from round 2.** The double-pivot roles are inferred from lineup order, and the draft now says so ("judging by the lineup order"). It is also unclear whether the rating breakdown values are rating points; the draft no longer calls them that. Both are resolved in the wording.

## Could not be verified

1. The unit of `seasonRatingBreakdown`. The draft now says "component", which is safe.
2. The pivot roles in the six 4-2-3-1 matches. These are inferred from lineup order.
3. Six quotes (R3, Q3, Q4, Q5, Q8, R6) could be checked only against sweep.md. Their source pages were not saved as files. B5 was checked against the saved raw page and matches.
4. Whether the 9-player midfield pull covers every player eligible for the set.
5. What the heatmap points stand for. This is hedged in the text.

## A. Draft prose (215 items, all PASS)

**Carried over from round 2 and recomputed again (all unchanged):**
- **Openings, lineups and dates:**
  - Málaga half-time 0-3, change at 46', final 6-0.
  - Zaragoza: 3 days later, Copa del Rey, 0-3; Bernal played 90; Rodri unused.
  - 23 matches with no shared start; transfer on 18 Aug.
  - Starts 15 and 6, with all six Bernal starts and Rodri's status in each.
  - Aston Villa on 3 Nov, Rodri off at 45'.
  - Absences for both players; Deportivo 29 Nov (33'); City 70' (20').
- **Minutes and appearances:** 927/14/11 and 570/12/5; 61.5%; 47.5 and 66.2.
- **Radar:** Rodri leads on 7 of 11 measures, Bernal on 4.
- **Passing and progression:**
  - Pass gap 44.37; Fermín 43.19; Pedri 78.42.
  - Touches 124.47/83.53; pass accuracy 95.0/90.0; own half 95.9/94.6.
  - Long balls 6.99 at 85.7%, against 1.26 at 61.5% from 13 attempts.
  - Opp-half passes 64.08/32.37 (ratio 1.98); final third 25.34/13.58; opp-half accuracy 94.4/86.1; "one in seven".
  - Key passes 1.42/1.36 (nine key passes); dribbles 1.11/0.29 (7 and 3).
  - xA 0.15/0.07; two assists on 0.44 xA.
- **Defending:** interceptions 1.26/0.79; tackles plus interceptions 4.11/3.98; tackle success 64.3/52.4; recoveries 6.50/4.89 (gap 1.61); Pedri 7.83; defensive contributions 5.83/5.68.
- **Duels and discipline:**
  - Duels won 6.95/4.95; lost 4.89/2.14; success 58.7/69.9.
  - Aerials won 1.42/1.07; success 78.6/60.0; 14 and 15 contested.
  - Dribbled past 1.42/0.49; fouls 2.05/0.87; age 19.
- **Ball security:**
  - Possession lost per touch 1.86x; per 90 7.09/8.84; per 100 touches 5.69/10.59.
  - Dispossessed 0.16/0.19; errors: 2 leading to a shot and 1 to a goal, against none.
- **Squad set:**
  - The 6-player set and 20-point steps; Rodri top on 6 measures, Bernal on 2.
  - Bernal 2nd on possession lost and last on final third and long balls.
  - Ratings 7.66/6.85, first and last.
- **Heatmaps:** central lane 50.4/42.9; thirds 65.3/61.2, 21.2/19.3, 17.7/15.4; weights 1,392 v 1,282 touches.
- **Ratings and form:**
  - 28.1 minutes over 11 sub appearances.
  - Rodri 6.7-9.0, 9 of 14 at 7.5+, Getafe 9.0 on 10 Oct.
  - Bernal 6.5-7.6, one at 7.5+, 7.6 v Rayo.
  - Bernal's averages: 7.06 in starts, 6.62 off the bench; 7.1 at Atlético and 6.7 v Villarreal, both won.
- **Minutes together:**
  - 14 shared matches, 8 where minutes add to 90, Bernal started 3 of them, Málaga 46'.
  - 6 overlaps totalling 136; Alavés 46' for Pedri; City 70' for Gordon; 10-24 minute cameos.
  - 4-2-3-1 in 6 of 23 matches.
  - Bench share 41.8% (309/739) and 9.2% (116/1265).
- **Year on year:**
  - Minutes 795/570 and 1,513.
  - Bernal: recoveries 3.28 to 4.89, aerials 48.4 to 60.0, tackles 2.94 to 3.32, interceptions 1.36 to 0.79, pass accuracy 92.0 to 90.0, accurate passes 61.5 to 62.5.
  - Rodri: accurate passes 86.7 to 106.9, possession lost 12.08 to 7.09, recoveries 6.36 to 6.50.
- **Champions League and results:**
  - UCL 338/169 minutes, ratings 7.08/6.52, accuracy 94.2/93.5.
  - 11 of 17 off the bench, all 11 won.
  - Fermín 13.88; won 14/15 and 5/6; defeats to Real Madrid at home and PSG away.
- **Verdict:** 44 more passes; twice the opp-half passing; half the losses per touch; Rodri intercepts and recovers more and wins more duels; Rodri 30; November hamstring; Alavés 45; 6.99 long balls.

**New this round:** the 23 rows in the table above, plus:
- the Kannan date, 13 Dec;
- "Bernal's duels" in the deep-block sentence;
- the Alavés grammar fix;
- removal of the touches-per-loss sentence (chart 02 still shows 17.56/9.45, which is correct).

## B. Quotes (7)

| Quote | Speaker | Outlet / author | Date | Status |
|---|---|---|---|---|
| R3 | Domènech | El Gol Digital, Guzman | 3 Sep | FETCHED |
| Q3 | Flick | Sports Mole, Beneddra | 5 Sep | FETCHED, "as reported in English" |
| Q8 | FCB medical statement | Barça Universal, Durant | 4 Nov | FETCHED |
| Q4 | Flick (used at lines 26 and 117) | Barça Universal, Durant, citing SPORT | 4 Nov | FETCHED |
| B5 | Mundo Deportivo | Mundo Deportivo | 6 Dec | FETCHED |
| Q5 | Flick | Barca Blaugranes, Clark | 4 Dec | FETCHED |
| R6 | Kannan | Barça Universal | 13 Dec; the text now says "on 13 December" | FETCHED |

- Every quote matches sweep.md word for word, with the right speaker and outlet.
- No SNIPPET quote is used. "Emisoras" and "singled out" are absent.

## C. Export parity

- The .md title and subtitle match the draft H1 and standfirst exactly.
- Comment-stripped draft against the .md: 71 of 71 blocks identical.
- The .md against the .html (tags stripped): 71 of 71 blocks identical, including 12 alt texts and 12 figcaptions.
- All 7 links are identical and in the same order.
- Front-matter date is 2026-12-17, as directed.

## D. Chart data and rendered charts

**chart-data values (678):**
- 01: 214
- 02: 22
- 03: 14
- 04: 14
- 05: 16
- 06: 14
- 07: 12 (Rodri misplaced 3.79)
- 08: 59
- 09: 18
- 10: 132
- 11: 101, including the starter and kind fields
- 12: 62

All PASS.

**Rendered PNG labels (110):**
- 05: 21 (16 bar labels + 5 footnote figures)
- 11: 45 (42 segments + 3 asterisks)
- 12: 44 (36 value labels + 4 minute keys + 4 aerial figures)

All PASS.

**derived.json `bernal_tackle_splits_laliga` (112):**
- 12 per-match rows x 6 fields (status, minutes, totalTackle, wonTackle, duelWon, aerialWon), each against its lineup file.
- 5 groups x 8 fields (matches, minutes, tackles, won, per90, duelsWon, duelsWon_per90, aerialsWon).

All PASS. My recomputation:
- all: 12 matches, 570 min, 21 tackles, 11 won, 3.32 per 90; 44 duels won, 6.95 per 90; 9 aerials won
- Elche: 1 match, 80 min, 8 tackles, 1 won, 9.00 per 90; 8 duels won, 9.00 per 90; 0 aerials
- without Elche: 11 matches, 490 min, 13 tackles, 10 won, 2.39 per 90; 36 duels won, 6.61 per 90; 9 aerials
- starts: 5 matches, 370 min, 20 tackles, 10 won, 4.86 per 90; 36 duels won, 8.76 per 90; 8 aerials
- bench: 7 matches, 200 min, 1 tackle, 1 won, 0.45 per 90; 8 duels won, 3.60 per 90; 1 aerial

## E. Bans, scope, cut-off (13, all PASS)

1. "Sofascore" in the visible text of the draft: 0.
2. In the .md: 0.
3. In the .html: 0. (Chart image attribution: see W2.)
4. Press figures: none among the 309 numeric tokens in the visible text.
5. Cut-off is Málaga, 12 Dec.
6. Season totals equal the lineup sums (927/570).
7. Phase tables are LaLiga 26/27.
8. Heatmaps are LaLiga only.
9. The form chart and grid are LaLiga+UCL, as labelled.
10. UCL figures are UCL 26/27.
11. Year on year is labelled LaLiga 25/26 and PL 25/26.
12. Copa is excluded from every table.
13. No left/right lane claim remains; the only matches are "right leg" and "right instinct".
