# Check A (data), round 4: Rodri vs Marc Bernal

Checker A, 17 Dec. Files checked:

- draft.md, rodri-vs-marc-bernal.md and .html (all 00:09)
- chart-data, all 12 files (12 rewritten 00:09, the rest unchanged since round 3)
- charts/12-year-on-year.png (re-rendered 00:09), read label by label

All figures were re-derived from the raw files. The draft was not edited.

## Method

Same as rounds 1 to 3. My own scripts recompute everything from these raw sources:

- `raw/season-ratings-laliga2627.json`, `season-ratings-laliga2526.json`, `rodri-pl2526-transfers.json`, `ucl2627-season-ratings-lastmatches.json` and `barca-midfield-laliga2627.json`
- the 23 files in `raw/lineups/`
- the heatmap files
- the incident files for Alavés, City and Málaga
- the Barça team list of last matches in the Zaragoza raw folder

This round I also took half-time scores from the files the writer cited:

- Alavés and Málaga: `raw/rodri-lastmatches-heatmap.json` `seasonHeatmap.events[].homeScore/awayScore.period1`
- Aston Villa: `raw/ucl2627-season-ratings-lastmatches.json`
- All three were cross-checked against the team list of last matches.

## Summary

| Block | Items | PASS | FAIL |
|---|---|---|---|
| A. Draft prose, headings, captions, standfirst | 218 | 217 | 1 |
| B. Quotes (7 x 6 checks) | 42 | 42 | 0 |
| C. Export parity (title, standfirst, 71 blocks, 7 links, 12 alt, 12 captions) | 104 | 104 | 0 |
| D. Chart-data (678), chart 12 PNG labels and footnote (45), derived.json tackle splits incl. new won_pct (113) | 836 | 836 | 0 |
| E. Bans, scope, cut-off | 13 | 13 | 0 |
| **Total** | **1213** | **1212** | **1** |

All the items the coordinator flagged pass. One new error was introduced by the rewritten chart-08 introduction (below). Nothing else broke.

## Error (FAIL)

1. **"Rodri is the safest and most prolific passer in the squad" is true only within the six-player set.**
   - Where: draft.md line 92, md line 95, and the paragraph before the chart 08 figure in the HTML.
   - The raw file `barca-midfield-laliga2627.json`, which is the writer's own squad pull, has two players who beat Rodri on these measures. Both are below 450 minutes, so both are outside the set:
     - **Frenkie de Jong** (298 min): 118.09 accurate passes per 90 (Rodri 106.89), 95.83% pass accuracy (Rodri 95.0%), 6.34 possessions lost per 90 (Rodri 7.09), 4.85 per 100 touches (Rodri 5.69).
     - **Brian Fariñas** (145 min): 96.67% accuracy, 4.97 lost per 90.
   - The sentence opens "Against the other regular midfielders", but then widens to "in the squad".
   - Correct: "...Rodri is the safest and most prolific passer among them" or "...in that group". With that wording it is true: first of six on accurate passes, pass accuracy and possession lost.
   - The clause "Bernal the most frequent duel winner" is true even across all 9 players: Bernal 6.95, Gavi 6.17, Olmo 5.41.

## Requested items

| Claim | Location | Raw re-derivation | Result |
|---|---|---|---|
| Outside Elche Bernal won 10 of 13 tackles, 77% (76.9%), "so the gap reverses" against Rodri's 64.3% | line 64 | Per-match `wonTackle` without Elche: Athletic 1, Rayo 2, Alavés 1, Atlético 3, Villarreal 3 = 10. `totalTackle` 13. 10/13 = 76.92%. Rodri: tacklesWon 18 of 28 = 64.29% | PASS. The comparison is Bernal without Elche against Rodri's full season, and the text says so |
| derived.json `without_elche.won_pct` 76.9 | derived.json | 76.92 | PASS |
| Without Elche 2.39, below last season's 2.94 | line 137 | 13 x 90 / 490 = 2.388; LaLiga 25/26 tackles x 90 / 795 = 2.943 | PASS |
| Tackles 2.94 to 3.32 (with Elche) | line 137 | 2.943 to 3.316 | PASS |
| Recoveries 3.28 to 4.89 per 90 | lines 132, 137 | 25/26 3.283; 26/27 31 x 90 / 570 = 4.895 | PASS |
| "it shows mainly in recoveries" | line 132 | Bernal's per-90 rises: recoveries +1.61, tackles +0.37 (but −0.55 without Elche), final third +1.35, accurate passes +1.05. Recoveries is the largest per-90 rise of the nine rows | PASS |
| "He wins the ball back more often" | line 137 | recoveries up 1.61 per 90 | PASS |
| Chart 12 footnote: "Aerials contested: Bernal 31 then 15; Rodri 50 then 14. Bernal's 26/27 tackles without Elche: 2.39 per 90. Rodri's row crosses leagues: context only." | PNG | 31 / 15 / 50 / 14 from aerialDuelsWon + aerialLost; 2.39 recomputed | PASS. Style note: "row" should be "panel" |
| Chart 12 values | PNG and json | All 36 labels; panel keys 795 / 570 / 1,513 / 927; 54 old, new and delta values in the json, all equal to the raw (deltas unrounded) | PASS |
| Half-time Alavés 4-0 | line 145 (traced) | heatmap events 16421091: period1 4-0; team list agrees | PASS |
| Half-time Aston Villa 1-0 | line 145 (traced) | UCL file 16938783: period1 1-0; team list agrees | PASS |
| Half-time Málaga 0-3 | lines 9, 145 | heatmap events 16462535: period1 0-3 | PASS |
| "in our data only for his three half-time entries" | line 145 | Bernal came on at half-time (45 min) at Alavés, Villa and Málaga; his other 8 sub appearances began after half-time | PASS |
| Line 32: "on tackles only because of a single match at Elche; without it he trails Rodri there too" | line 32 | 2.39 v 2.72 | PASS |
| Standfirst: "Bernal wins more duels per 90" | line 3 | 6.95 v 4.95 | PASS |
| Rating components 0.34 / 0.11; −0.03 / −0.34; "the shooting gap is the bigger one" | line 99 | seasonRatingBreakdown; gap 0.31 v 0.23 | PASS |
| Heading "Eight Tackles at Elche" | line 57 | totalTackle 8 | PASS |

## Notes (not FAILs)

- **N1 (grammar, line 59):** "Start at Elche on 23 August, Barça's first league match of the season, Bernal made eight tackles..." is a comma splice. "Start at Elche" is an imperative, then a new clause follows. Suggest "Start at Elche on 23 August, Barça's first league match of the season, where Bernal made...". Not a data error.
- **N2:** Elche was matchday 2, played first by date (matchday 1 v Athletic was on 27 Aug). "First league match" is correct as worded.
- **N3:** The "Data: Sofascore" attribution is still on the chart images (house style in chart-lib). It is not in the text, headings, captions or standfirst. It needs a decision if the ban covers images.
- **N4:** The chart 12 footnote says "Rodri's row crosses leagues". It should say "panel", because it is nine rows.

## Could not be verified (unchanged)

1. The unit of `seasonRatingBreakdown`. The text calls the values "components", which is safe.
2. The pivot roles in the six 4-2-3-1 matches, inferred from lineup order (the text says so).
3. Six quotes (R3, Q3, Q4, Q5, Q8, R6) could be checked only against sweep.md, because their source pages were not saved. B5 was checked against the saved raw page.
4. Whether the midfield pull covers every possible member of the six-player set.
5. What the heatmap points stand for (hedged in the text).

## A. Draft prose (218 items)

**Carried over from round 3: 198 items, all re-checked and all PASS.** They cover:

- Openings, lineups and dates.
- Minutes and appearances.
- Radar 7 of 11.
- Passing and progression: 44.37, 43.19, 78.42, touches, accuracies, long balls 6.99 / 1.26 / 13, opposition half 64.08 / 32.37 / 1.98, final third, key passes 9, dribbles 1.11 / 0.29, xA.
- Defending: 3.32 / 2.72, 2.39, 20 of 21, 1 in 200, interceptions, T+I, recoveries, Pedri 7.83, defensive contributions.
- Duels and aerials.
- Ball security, 1.86.
- Squad set: Bernal first for duels and, thanks to Elche, tackles; second on possession lost; last on final-third passes and long balls; ratings 7.66 / 6.85.
- Heatmap shares and weights.
- Form: 28.1, rating ranges, 7.06 / 6.62, 7.1 / 6.7.
- Shared minutes: 14 / 8 / 3 / 136, Alavés 46', City 70', 4-2-3-1 in 6 of 23, 41.8 / 9.2.
- Year on year (all other rows).
- UCL 338 / 169, 7.08 / 6.52, 94.2 / 93.5.
- Game state: 11 of 17, all 11 won.
- Fermín 13.88, 14 / 15 and 5 / 6, the defeats.
- Verdict: 36 of 44, 8 of 9, 6.61 v 4.95, Málaga 40 / 40 own-half passes, 6.99, age 30, hamstring.

**New or changed this round: 20 items, 19 PASS, 1 FAIL.** The 15 rows of the table above, plus:

- the "three warnings" lead-in (consistent with line 149);
- the opening now ends "Barça won 6-0";
- the European-gap sentence is cut, so nothing is left to check there;
- the chart 08 intro duel-winner clause, PASS;
- the chart 08 intro "safest and most prolific passer in the squad", **FAIL**.

## B. Quotes

The quotes are unchanged since round 3:

- R3, Q3, Q8, Q4 (twice), B5, Q5 and R6.
- All match sweep.md word for word, with the right speaker, outlet, author and date.
- All are FETCHED. No SNIPPET quote is used.
- The only strings not found in sweep.md are our own three translations.

## C. Export parity

- The .md title and subtitle are identical to the draft H1 and standfirst.
- Draft and .md: 71 of 71 blocks identical.
- .md and .html: 71 of 71 identical, including 12 alt texts and 12 figcaptions.
- All 7 links are identical and in the same order.

## D. Chart data and charts

**chart-data values (678), all PASS:**

| File | Values | Note |
|---|---|---|
| 01 | 214 | |
| 02 | 22 | |
| 03 | 14 | |
| 04 | 14 | |
| 05 | 16 | |
| 06 | 14 | |
| 07 | 12 | |
| 08 | 59 | |
| 09 | 18 | |
| 10 | 132 | |
| 11 | 101 | |
| 12 | 62 | 54 values + 4 aerials contested + 4 minutes |

**Other checks:**
- Chart 12 PNG: 36 value labels, 4 minute keys and 5 footnote figures, all PASS.
- derived.json `bernal_tackle_splits_laliga`: 12 per-match rows x 6 fields, 5 groups x 8 fields, plus `won_pct`, all PASS.
- Charts 01, 05 and 11 are unchanged since round 3, where they were checked.

## E. Bans, scope, cut-off (13, all PASS)

1. "Sofascore" does not appear in the visible text of the draft.
2. It does not appear in the .md.
3. It does not appear in the .html.
4. No press figure appears among the 312 numeric tokens.
5. The cut-off is Málaga on 12 Dec.
6. The season totals equal the sum of the lineups (927 / 570).
7. The phase tables are LaLiga 26/27.
8. The heatmaps are LaLiga only.
9. The form chart and match grid are LaLiga + UCL, as labelled.
10. The UCL figures are UCL 26/27.
11. Year on year is labelled LaLiga 25/26 and PL 25/26.
12. The Copa match is excluded from all tables.
13. No left/right lane claims remain. The only matches are "right leg" and "right instinct".
