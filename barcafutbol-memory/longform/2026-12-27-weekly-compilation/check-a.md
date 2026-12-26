# Check A (data), 27 Dec 2026 compilation

Scripts: checks/a/a1.py (matches, table, team stats, dates), a2.py (Rodri), a3.py (season snapshots), a4.py (match-by-match xG against). All read raw files, not datapoints.json or data.json.

**Result: 61 items checked, 56 pass, 5 fail. Failures 1 to 3 share one cause (stale xG). Failures 4 and 5 are wording.**

## Open errors

1. **FAIL. Expected goals against, 1.09 to 0.88** (prose, alt text, chart 1 labels, chart-data, datapoints).
   The season total (18.70) is on revised values. Two of the four match values subtracted from it are match-night values that the provider later revised.

   | Match | Used in draft | Revised (later lineups file, sum of opponents' player xG) |
   |---|---|---|
   | Atlético | 0.57 | 0.5734 |
   | Celta | 1.03 | 1.2728 |
   | Málaga | 1.00 | 1.1063 |
   | Real Sociedad | 0.90 | 0.9031 (match-night file, no later pull) |
   | Sum | 3.50 | 3.8556 |

   Proof: revised player xG over all 18 matches sums to 18.708 against the 18.70 in the table. The first 14 sum directly to 14.852, or 1.061 a match; (18.70 - 3.856) / 14 gives 1.060. The draft's 1.086 has no direct support. Season xGA after Málaga also moved from 17.66 to 17.76 between two pulls.
   Correct: **1.06 to 0.96, down 9%.**
2. **FAIL. "improved, by about a fifth"** and trace "xG -19.4%". xG is down 9.1%, big chances down 20.0%.
3. **FAIL. Chart 1**: labels 1.09, 0.88 and -19%, and the height of the xG bars. Should be 1.06, 0.96, -9%.
4. **FAIL (wording). "best defensive month of the season"**. True only by goals conceded per match (Dec 3 in 6 = 0.50; Aug 2 in 3 = 0.67; Nov 5 in 5 = 1.00; Sep 6 in 5 = 1.20; Oct 10 in 6 = 1.67). August had fewer goals in total and a better clean-sheet rate (2 of 3 against 3 of 6).
5. **FAIL (quote). "Every single battle"** in quotation marks. The saved quote is "every single midfield battle".

## Passed

| Item | Source / recomputed |
|---|---|
| Last match 3-0 Real Sociedad, 19 Dec | 16462559 |
| Next: Espanyol away, 2 Jan | 16462582 |
| 51 points, 18 games | table |
| Lead of eight | 51 - 43, both 18 played |
| 23 wins of 25 | 23 W, 0 D, 2 L |
| Before 2 Dec: 23 conceded in 19 | 23, 19 |
| 1.21 a match | 1.2105 |
| Six since, three conceded | 1,1,1,0,0,0 |
| One goal every two games | 0.50 |
| Clean sheets 3 of 6, 5 of 19 | same |
| One of the six a cup tie at Zaragoza | Copa del Rey, 0-3 |
| League goals conceded 1.14 | 16/14 = 1.143 |
| League goals conceded 0.50 | 2/4 |
| Fall in goals, 56% / "more than half" | -56.25% |
| Headline: goals more than halved, chances not | holds league and all competitions (-58.7%), and on corrected xG |
| Big chances 2.0 | (1+3+3+1)/4, opponents' side each time |
| Big chances 2.5 | (43-8)/14; bigChancesAgainst rose 39 to 42 over Málaga (match value 3), 42 to 43 over Real Sociedad (match value 1) |
| Big chances -20% | -20.0% |
| Shots 9.0 | (10+8+7+11)/4 |
| Shots 7.0 | (134-36)/14 = 98/14; opponents' player shots over the first 14 also sum to 98 |
| Shots +29% | +28.6% |
| Most of Real Sociedad game with ten men | Gerard Martín red, 38' |
| Home/away side | Atlético, Celta, Real Sociedad away; Málaga home. Correct |
| Rodri six matches since 29 Nov | Deportivo, Atlético, Celta, City, Málaga, Real Sociedad; unused at Zaragoza |
| 410 minutes | 33+80+72+90+45+90 |
| 449 of 467 passes | 64+76+63+64+78+104; 64+80+65+69+81+108 |
| 96 per cent | 96.15 |
| 18 of 26 duels | 18 won, 8 lost. Celta 5-2 is the revised figure; home season splits confirm it (32 won, 13 lost) |
| One of four duels v City | 1 won, 3 lost |
| 11 recoveries v City, his most of the six | 3, 5, 7, 11, 6, 4 |
| Raphinha 24 league goals | raw seasonStatistics, 17 apps |
| A third of Barça's goals | 24/71 = 33.8% |
| Ten teams with fewer than 24 | Espanyol 19, Rayo 21, Deportivo 20, Osasuna 17, Valencia 15, Getafe 9, Celta 14, Levante 22, Elche 17, Málaga 15 |
| Espanyol on 19 | table |
| "Next Saturday" | 2 Jan 2027 is a Saturday |
| 71 goals after 18 | table and match sum |
| 51 more goals for 122, 20 games left | 122-71, 38-18 |
| 2.55 a match | 2.55 |
| 3.94 a match | 3.944 |
| Chances worth about 59 | 59.32 |
| 3.30 a match | 3.296 |
| About 137 | 136.9 |
| 150 at the current rate | 149.9 |
| Three or more in 14 of 18 | 14 |
| Chart 2 cumulative line | 5,7,12,17,21,28,31,34,39,40,46,48,51,56,58,62,68,71 |
| Chart 2 labels and alt text | 3.94/150, 3.30/137, 2.55/122 |
| 70, 121 (2011-12), 116 (2016-17) | ART, attributed to López / El Periódico |
| 4-2 in Paris in October | 16938793, 20 Oct |
| Espanyol kick-off 21:00 CET Sat 2 Jan; 7am Sun 3 Jan Sydney | 20:00 UTC converted |
| Sporting Gijón v Barça, round of 16, 21:00 CET Thu 7 Jan | 20:00 UTC converted |
| Balde headline "three days later" | 23 to 26 Dec (date arithmetic only) |
| Segurola: date, "late on Saturday night", quotes, list of coaches | page fetched: published 26 Dec 23:34 CET, both quotes exact |
| Christmas Day piece by Besa | 25 Dec per sweep.md |
| Batlle in last week's column | sweep.md note |
| No em-dashes in draft.md or clean.md | none |
| No provider name or "according to" in article text | none (chart footers carry the house "Data: Sofascore" line) |

## Not verified
- Real Sociedad's xG against has no pull later than match night. The season sum closes to 0.01 with 0.90, so a material revision is unlikely.
- The Atlético match file and the 26 Dec refresh are hand transcriptions. Atlético agrees with the lineups file on xG, shots and big chances; the refresh agrees with the 25 Dec pull.
- The Balde headline: no saved copy.
- Article claims from Besa, Ballús, Batlle and López were compared with sweep.md only, not the live pages. Paraphrases not in sweep.md (Koundé's return and Eric García in Besa; Gordon, Rashford, Lewandowski, Ferran Torres and Martín in Batlle; 116 in López) are for the source checker.
