# Check A (data), round 2: Rodri vs Marc Bernal

Checker A, 17 Dec 2026. Files checked: draft.md (timestamp 17 Dec 00:00), rodri-vs-marc-bernal.md and .html (both 00:00), and chart-data/*.json (16 Dec 23:57-23:58). I re-ran every number from the raw files, not only the ones that changed. The draft was not edited.

## Method

- **Method and sources:** the same as round 1 (see check-a.md). I re-ran my own scripts against the raw files only. derived.json and data.json were opened only to find where a figure comes from.
- **Lineups and minutes:** the 23 lineups were rebuilt from `raw/lineups/*.json`. The list was confirmed complete against the Barça team lastMatches in the Zaragoza raw folder.
- **Season figures:** season per-90s come from `raw/season-ratings-laliga2627.json` (total x 90 / minutes, unrounded).
- **Squad set:** taken from `raw/barca-midfield-laliga2627.json`.
- **Year on year:** from `raw/season-ratings-laliga2526.json` and `raw/rodri-pl2526-transfers.json`.
- **Heatmaps:** from `raw/*-lastmatches-heatmap.json`.
- **Substitution times:** from the incident files for Alavés, City, Málaga and Zaragoza.
- **New items checked from the raw files:**
  - `lineups.*.formation`, and the starting players whose position is M, for the 4-2-3-1 pairings.
  - `statistics.totalTackle` in the Elche lineup.
  - `seasonStatistics.seasonRatingBreakdown`.
  - aerialDuelsWon + aerialLost, for duels contested in both seasons.
- **Export parity:** comments were stripped from draft.md and its blocks compared with the .md export; the .md was then rendered to plain text and compared with the .html with tags stripped.
- **Scripts:** `/tmp/claude-0/-home-user-DailyBarca/08af4559-f9a5-58b7-be2f-3efa613f0bd4/scratchpad/check2.py` to `check7.py`, plus inline runs.

## Summary

| Block | Items | PASS | FAIL |
|---|---|---|---|
| A. Draft prose, headings, captions, standfirst | 196 | 195 | 1 |
| B. Quotes (7 quotes x 6 checks) | 42 | 42 | 0 |
| C. Export parity (title, standfirst, 72 blocks, 7 links, 12 alt texts, 12 captions) | 105 | 105 | 0 |
| D. Chart-data JSON values | 678 | 678 | 0 |
| E. Bans, scope, cut-off | 13 | 13 | 0 |
| **Total** | **1034** | **1033** | **1** |

All round-1 errors are fixed: E1-E9 are corrected, E3 and E11 were cut (Q2 removed), and E10 was left as directed. No fix broke another number.

## Error (FAIL)

1. **"this week" for the Kannan piece is a date error.**
   - Where: draft.md line 70, md line 73 ("Pranav Kannan argued this week"), and the matching HTML paragraph.
   - The article is dated **Sunday 13 Dec 2026**. The export is dated Thursday 17 Dec 2026, and the piece was due Wednesday 16 Dec. Counting Monday as the start of the week, 13 Dec is in the previous week.
   - Correct wording: "on Sunday" or "last weekend". "Argued on 13 December" also works.
   - Source: sweep.md R6, 13 Dec 2026; the weekday was computed.

## Warnings (accurate, but worth a look)

- **W1, line 59: "Bernal made eight tackles in 80 minutes" at Elche.** The raw `totalTackle` is 8 and `minutesPlayed` is 80, so the figure is verified. But `wonTackle` is **1**, meaning one of the eight was won. The season "tackles" count uses the same total-tackle definition, so the sentence is consistent. Still, "that appetite" reads as a strong afternoon when only 1 of 8 was won. A careful reader with the match page open may object.
- **W2, line 126: who formed the double pivot.** The 4-2-3-1 count (6 of 23) comes straight from `lineups.formation`, and so does 4-3-3 (16) and 4-1-4-1 (1). The pairs (Elche Bernal+Gavi; Rayo Bernal+Pedri; Betis Rodri+Pedri; PSG Bernal+Pedri; Villa Rodri+Pedri; Atlético (h) Rodri+Pedri) are the first two starting players listed as "M" in each lineup. That fits a holding pair, but the raw data gives no explicit "pivot" role.
- **W3, line 99: "credits Rodri's passing with 0.34 of his score".** The raw `seasonRatingBreakdown.passValue` is 0.34 v 0.11 and `shotValue` is -0.03 v -0.34, so the figures are correct. Whether these are rating points is not documented in the raw. "Of his score" assumes the unit.
- **W4, carried from round 1:** a direct swap is confirmed only at Málaga. The draft now says exactly this (line 121). Resolved.

## Could not be verified

1. The unit of `seasonRatingBreakdown` (see W3).
2. The double-pivot roles in the 4-2-3-1 matches. They are inferred from lineup order (see W2).
3. The seven quotes besides B5 could be checked only against sweep.md, because their source pages were not saved as files. The same holds for R3, Q3, Q4, Q5, Q8 and R6.
4. Whether the 9-player midfield pull covers every possible member of the set (as in round 1).
5. What the heatmap points stand for. The draft now hedges this as "where each man's on-ball actions were recorded", and the weights (1,392 and 623) exceed the touches (1,282 and 529). The left/right orientation problem is gone, because every lane-side claim was removed.

## The new figures the coordinator asked about

| Claim | Location | Raw re-derivation | Result |
|---|---|---|---|
| Rodri leads on 7 of 11 radar measures; Bernal on tackles, duels, aerials, key passes | line 32, caption line 35, line 37 | Rodri leads on 7 of 11: accurate passes, opp-half, final third, long balls, interceptions, recoveries, touches per loss (17.56 v 9.45). Bernal leads on 4: tackles 3.32 v 2.72, duels 6.95 v 4.95, aerials 1.42 v 1.07, key passes 1.42 v 1.36 | PASS |
| "every measure of passing volume ... interceptions and recoveries too" | line 32 | 106.89/64.08/25.34/6.99 v 62.53/32.37/13.58/1.26; 1.26 v 0.79; 6.50 v 4.89 | PASS |
| Bernal 2nd of 6 per 90 on possession lost | line 99 | set order Rodri 7.09, **Bernal 8.84**, Eric 9.21, Pedri 11.03, Olmo 11.71, Fermín 13.88; pct 80 | PASS |
| "less often than four of the other five" | line 151 | same order | PASS |
| 28.1-minute average off the bench, 11 appearances | line 112 | 19+24+28+29+20+17+27+45+10+45+45 = 309; 309/11 = 28.09 | PASS |
| "comes on around the hour" | line 112 | 90 - 28.1, so about the 62nd minute | PASS |
| Barça won all 11 matches Bernal came on in | line 147 | Valencia 0-5, Feyenoord 5-1, Levante 2-4, Racing 7-2, Sevilla 1-3, Getafe 3-0, Galatasaray 1-4, Alavés 6-1, Villa 3-0, City 2-1, Málaga 0-6: 11 W | PASS |
| 4-2-3-1 in 6 of 23 | line 126 | formation field: 4-3-3 16, 4-2-3-1 6, 4-1-4-1 1 | PASS (pairs: W2) |
| Bernal 8 tackles at Elche in 80 min | line 59 | totalTackle 8, minutesPlayed 80 (wonTackle 1) | PASS (W1) |
| Dribbles 1.11 v 0.29; 7 v 3 | line 55, caption line 53 | 7x90/570 = 1.105; 3x90/927 = 0.291 | PASS |
| Caption 4, "leads only on key passes and dribbles" | line 53 | Chart 04: Bernal ahead only on key passes and successful dribbles | PASS |
| Heatmap weights v touches: 1,392 v 1,282 | line 108 | weight = sum of counts = 1392 (1144 points); season touches 1282. Bernal is also higher, 623 v 529 | PASS |
| Own third 21.2 v 19.3; final third 17.7 v 15.4 | line 108, caption line 106 | recomputed | PASS |
| Recomputed deltas, chart 12 | chart-data 12 | all 18 deltas equal the unrounded raw difference rounded to 2 dp: 1.05, -2.03, 1.35, 1.61, 0.37, -0.57, 3.40, 11.61, 0.92; 20.16, 4.88, 5.12, 0.14, 0.28, 0.43, 3.20, 0.57, -4.99 | PASS |
| Aerial duels contested: Bernal 31 then 15; Rodri 50 then 14 | line 137, chart 12 | won+lost: Bernal 25/26 = 31, 26/27 = 9+6 = 15; Rodri PL 25/26 = 50, 26/27 = 11+3 = 14 | PASS |
| Pass gap 44.37 | line 41 | 106.8932 - 62.5263 = 44.3669 | PASS |
| Misplaced opposition-half passes, Rodri 3.79 | chart-data 07 | 39 x 90 / 927 = 3.786 | PASS |
| Ratio per touch 1.86 | standfirst, line 81 | (56/529)/(73/1282) = 1.859 | PASS |
| Dispossessed 0.16 v 0.19 | line 86 | 1x90/570 = 0.158; 2x90/927 = 0.194 | PASS |
| "Three errors in 927 minutes" | line 88 | errorLeadToShot 2 + errorLeadToGoal 1 | PASS |
| Key passes 9 (and 14), tackles 28 and 21 | lines 55, 64, 145 | totals | PASS |
| Rating breakdown: pass 0.34 v 0.11; shot -0.03 v -0.34 | line 99 | seasonRatingBreakdown | PASS (W3) |
| Bernal started 3 of the 8 "minutes add to 90" matches (Athletic, Rayo, PSG) | line 121 | lineups | PASS |
| Chart 11 starter field and kind label | chart-data 11 | 14 x 2 = 28 values | PASS |

## A. Draft prose: full re-check (196 items)

Everything carried over from round 1 was recomputed again; the numbers are unchanged. That is 152 items, all PASS:

- **Opening and Zaragoza:**
  - Málaga half-time 0-3; the 46' change; 6-0.
  - "Several times", supported by eight matches where the minutes add to 90.
  - Zaragoza: 3 days later, 15 Dec, Copa del Rey, 0-3; Bernal 90; Rodri unused.
  - 23 matches with no shared start; Málaga the last LaLiga game.
- **Transfer, starts and injuries:**
  - Transfer from Man City on 18 Aug.
  - Starts 15 and 6; the six Bernal starts and Rodri's status in each.
  - Villa 3 Nov at 45'; statement the next day.
  - Rodri absent v Atlético, Villarreal and Sabah; back as a sub at Deportivo on 29 Nov (33').
  - Bernal absent v Deportivo, Atlético (h) and Celta; City 70', 20 min.
- **Minutes and appearances:** 927/14/11 and 570/12/5; 61.5%; 47.5 and 66.2.
- **Passing:**
  - Fermín 43.19; Pedri 78.42; touches 124.47/83.53.
  - Pass accuracy 95.0/90.0; own half 95.9/94.6.
  - Long balls 6.99 at 85.7% and 1.26 at 61.5%, 13 attempts.
  - Opp-half 64.08/32.37; ratio 1.98; final third 25.34/13.58.
  - Opp-half accuracy 94.4/86.1; "one in seven" (13.9%); key passes 1.42/1.36; xA 0.15/0.07; 2 assists on 0.44 xA.
- **Defending:**
  - Tackles 3.32/2.72; interceptions 1.26/0.79; tackles+interceptions 4.11/3.98; tackle success 64.3/52.4.
  - Recoveries 6.50/4.89, gap 1.61; Pedri 7.83 (top of all 9); defensive contributions 5.83/5.68.
- **Duels:**
  - Duels won 6.95/4.95; lost 4.89/2.14; success 58.7/69.9.
  - Aerials won 1.42/1.07; aerial success 78.6/60.0; 14 and 15 contested.
  - Dribbled past 1.42/0.49; fouls 2.05/0.87; age 19.
- **Ball security:**
  - Possession lost 7.09/8.84; per 100 touches 5.69/10.59; touches per loss 17.6/9.5.
  - Errors 2+1 and 0.
- **Squad set:**
  - The 6-player set at 450+ minutes; 20-point steps.
  - Rodri top on 6 measures, Bernal top on 2; Bernal bottom on final third and long balls.
  - Ratings 7.66/6.85, ranked 1st and 6th.
- **Heatmaps:** central 50.4/42.9; middle third 65.3/61.2.
- **Ratings:**
  - Rodri 6.7-9.0, 9 of 14 at 7.5+, the 9.0 v Getafe on 10 Oct.
  - Bernal 6.5-7.6, one at 7.5+, the 7.6 v Rayo.
  - Bernal 7.06 in 5 starts; 6.62 in 11 sub appearances; 7.1 at Atlético and 6.7 v Villarreal, both won.
- **Shared matches:**
  - 14 shared matches, 8 whose minutes add to 90, 6 overlaps, 136 minutes.
  - Alavés 46' for Pedri; City 70' for Gordon; cameos 10-24 in Sep/Oct.
  - Bench share 41.8% (309/739) and 9.2% (116/1265).
- **Year on year:**
  - Minutes 795/570 and 1,513.
  - Bernal: recoveries 3.28 to 4.89; aerial success 48.4% to 60.0%; tackles 2.94 to 3.32; interceptions 1.36 to 0.79; pass accuracy 92.0% to 90.0%; accurate passes 61.5 to 62.5.
  - Rodri: accurate passes 86.7 to 106.9; possession lost 12.08 to 7.09; recoveries 6.36 to 6.50.
- **Champions League and results:**
  - UCL 338/169 minutes; ratings 7.08/6.52; accuracy 94.2/93.5.
  - Fermín 13.88; starts won 14/15 and 5/6; the two defeats.
- **Verdict:** "44 more", "twice", "roughly half per touch", Rodri age 30, the November hamstring injury, and Alavés 45.

New or changed items: 44, of which 43 PASS and 1 FAIL. They are the 25 rows in the table above, plus:

- Standfirst rewording ("per touch, loses it about half as often").
- Caption 2: seven of eleven.
- Line 37: "four wins are the contact measures plus one creative surprise".
- Caption 5: "Rodri intercepts more".
- Line 70 framing: "They do on success rate, though not on volume" (69.9 v 58.7; 78.6 v 60.0; volume 4.95 v 6.95).
- Caption 7: "Per 90 the gap is modest; per touch it nearly doubles" (1.86).
- Line 92: Rodri 6, Bernal 2.
- Line 103: "wider and more evenly by depth".
- Line 108: central lane defined as the middle third of the width (33.3-66.7).
- Line 117: injury wording.
- Line 121: Villa "fits the same pattern".
- Caption 11: scope and three confirmed substitution times.
- Caption 12: season scope.
- Line 137: 15 aerial duels.
- Line 145: nine key passes.
- Line 155: "intercepts more, recovers more".
- Line 159: the Alavés 45.
- Line 70: "this week". **FAIL**

The total of 196 counts every figure, name and date in visible text once per occurrence. Repeats were checked at each location.

## B. Quotes (7)

| ID | Line | Wording v sweep.md | Speaker / outlet / author / date | Status | Result |
|---|---|---|---|---|---|
| R3 | 17 | exact | Domènech; El Gol Digital, Andres Guzman, 3 Sep | FETCHED | PASS |
| Q3 | 17 | exact | Flick; Sports Mole, Naim Beneddra, 5 Sep; "as reported in English" | FETCHED | PASS |
| Q8 | 24 | exact | FCB medical statement; Barça Universal, Michel Durant, 4 Nov | FETCHED | PASS |
| Q4 | 26, 117 | exact | Flick; Barça Universal, Michel Durant, 4 Nov, citing SPORT; "as reported in English" | FETCHED | PASS |
| B5 | 26 | exact; also in the saved raw/sweep JSON | Mundo Deportivo, 6 Dec | FETCHED | PASS |
| Q5 | 26 | exact | Flick; Barca Blaugranes, Gill Clark, 4 Dec | FETCHED | PASS |
| R6 | 70 | exact | Pranav Kannan; Barça Universal, 13 Dec | FETCHED | PASS (dating wording is the FAIL above) |

- Q2, Emisoras Unidas, has been removed. "singled out" and "Emisoras" no longer appear in the draft, the .md or the .html.
- No SNIPPET-only quote is used.

## C. Export parity

- The .md title and subtitle match the draft H1 and standfirst exactly.
- Draft blocks against .md blocks: 72 of 72 identical.
- .md plain text against the .html: 72 of 72 identical, including 12 images (alt text) and 12 figcaptions.
- All 7 links match in order. There are 7 now because the Emisoras link was removed.

## D. Chart-data JSON (678 values)

| File | Values | Result |
|---|---|---|
| 01-never-together | 207 per-match values + 7 status counts | PASS |
| 02-phase-polars | 22 | PASS |
| 03-build-up | 14 | PASS |
| 04-progression | 14 | PASS |
| 05-defending | 16 | PASS |
| 06-duels | 14 | PASS |
| 07-ball-security | 12 | PASS (Rodri misplaced value now 3.79) |
| 08-squad-pizzas | 28 values + 28 percentiles + set/n/threshold 3 | PASS |
| 09-touch-maps | 2 x 9 (matches, points, weight, 3 thirds, own half, central lane, centre box) | PASS. Lane-side rows dropped, with a note |
| 10-form | 108 per-match values + 24 summary/average fields | PASS |
| 11-swaps-overlaps | 14 x 6 numeric/kind + 14 starter + 3 incident confirmations | PASS |
| 12-year-on-year | 54 old/new/delta + 4 aerial contested + 4 minutes | PASS |

Total: 214 + 22 + 14 + 14 + 16 + 14 + 12 + 59 + 18 + 132 + 101 + 62 = 678. The derived.json keys cited by the new prose (bernal_off_bench, formations, the gap totals and ratios) are checked as prose items in block A, not counted again here.

## E. Bans, scope, cut-off (13)

1. "Sofascore" in the visible text of the draft: 0. PASS
2. In the .md: 0. PASS
3. In the .html: 0. PASS
4. Press figures: none of the "not for use" numbers in sweep.md appear among the visible numbers. PASS
5. Cut-off is Málaga 0-6, 12 Dec 2026. PASS
6. Season totals stop at the cut-off (lineup minutes 927/570 equal the season minutes). PASS
7. Phase tables are all LaLiga 26/27. PASS
8. Heatmaps are LaLiga only (14 and 12 events). PASS
9. Form chart and lineup grid are LaLiga+UCL, as labelled. PASS
10. UCL figures are UCL 26/27. PASS
11. Year on year is labelled LaLiga 25/26 and PL 25/26 (caption 12 now states this). PASS
12. The Copa tie is excluded from every table. PASS
13. No left/right lane claim remains. The only matches for "left"/"right" are "right leg" and "right instinct". PASS
