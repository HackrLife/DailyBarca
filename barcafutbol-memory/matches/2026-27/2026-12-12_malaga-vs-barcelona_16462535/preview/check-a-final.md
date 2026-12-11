# CHECK A, FINAL PASS (data): Málaga CF v FC Barcelona preview, LaLiga 26/27 R16, event 16462535

Scope: the shipping copy `preview/malaga-vs-barcelona-match-preview.html`, built from `final.md` after the Gemini rewrite and reconcile (`reconcile.md`). I re-ran my scripts from raw/, read the four accepted Gemini sentences in full, compared the HTML with the thread, ran the "Sofascore" scan, and compared every figure, alt text and caption with round 2. I did not edit the piece.

Scripts: `preview/checks/checker-a/c01`–`c07` (re-run), plus a new `c08_final.py` (output in `c08-final.out`).

## Results

| # | Check | Method / raw | Result |
|---|---|---|---|
| 1 | Raw recomputation unchanged since round 2: identity, table, form, season stats, goal timing, last three games, box counts, players, per-90s, percentiles, head-to-head, line-ups, absences | c01–c05 and c07 re-run; outputs byte-identical to `c0N-r2.out` | PASS |
| 2 | Every number in the shipping HTML equals the round-2-verified draft, in the same order | c08: 199 number tokens, identical sequence. This covers all 129 items in check-a-r2.md | PASS |
| 3 | final.md body = shipping HTML text = preview .md text | c06 / c08 | PASS |
| 4 | The only text changes from round 2 are the four accepted sentences (A1–A4); nothing else differs | c06 diff of draft against HTML | PASS |
| 5 | A1: "Across the entire evening they mustered just one shot on target and 0.37 expected goals, against Sevilla's 2.35." | 16462511 statistics: shotsOnGoal away 1; expectedGoals 0.37 v 2.35 | PASS. Same facts, no new claim |
| 6 | A2: "Their crisis begins the moment the dribble ends." | context: dribbles ranked 3rd, xG and big chances ranked 19th | PASS. Wording only, no new data claim. NOTE: "crisis" is stronger than "the problem", but the next paragraph supports it |
| 7 | A3: "For all that ball-carrying, Málaga generate a meagre 0.96 xG and 1.60 big chances a game, both 19th in LaLiga." | team-2830: 14.4211/15 = 0.961, rank 19; 24/15 = 1.60, rank 19. "ball-carrying" refers to successfulDribbles rank 3 | PASS |
| 8 | A4: "Put that beside Barça's 3.88 goals and 3.26 xG a game, and the mismatch speaks for itself." | team-2817: 62/16 = 3.875; 52.1277/16 = 3.258 | PASS |
| 9 | Figures: 14 images; every src, alt text and caption identical to the round-2 draft; H2s identical | c08 | PASS |
| 10 | Chart 09 alt text (my round-2 open error 1) | HTML alt now reads "Per-90 matrix for four Málaga attackers pulled for this preview" | PASS (fixed) |
| 11 | PNGs unchanged since round 2, except charts/03-season-profiles.png and chart-data/03 (re-rendered 00:02:36) | file times; chart 03 re-opened | PASS. Only the chart 03 subtitle changed, to "…then create very little". All 18 values and 10 ranks still match raw (3.88/0.87, 3.26/0.96, 20.5/11.1, 5.94/1.60, 12.5/11.0, 68.6/50.0, 1.13/2.27, 7.3/16.0, 2.44/3.33; ranks 1/19, 1/19, 1/17, 1/19, 2/3, 1/10). chart-data/03 matches raw |
| 12 | The other 13 charts/ PNGs, the 4 charts-x/ PNGs and the other chart-data files were not modified after round 2 (all timed 23:59, before my round-2 re-read) | file times | PASS |
| 13 | HTML numbers = thread numbers (thread unchanged at 23:59): 45/16, 8, 5/15, 16 of 34, 2.93/6.99, 6/16, 7/730/4.07/15/28, 4.21/1,025, 41.4/75.6, 21/1,117, 2/6.37/12, 9 wins, 7, 6 of 18, XIs | c06 / manual | PASS |
| 14 | Thread character counts 300/342/300/341/335 | len() | PASS |
| 15 | "Sofascore" in HTML text, attributes or alt text; in thread | c06 / c08 | PASS (0 / 0). The charts still carry a "Data: Sofascore" image credit, as in rounds 1–2 |
| 16 | No quotation marks in the HTML text (ruling 2) | c08 | PASS (0) |
| 17 | None of the rejected Gemini claims reached the HTML (e.g. "one game in hand", "Fermín on the bench", "12.6 metres" in prose, "11-4", "nearly identical 4.21 xG") | text search of HTML | PASS |

## Totals

- 17 checks: 17 PASS, 0 ERROR. This covers all 129 numeric and factual items carried from round 2.
- 1 NOTE (A2 wording is stronger; no fix needed).
- Carried NOTEs from round 2, no fix needed: "second-worst defence" is correct but tied with Real Sociedad; five attributed paraphrases (101TV, Futeros, FútbolFantasy on Olmo and Chupete, beIN, LiveScore on Ochoa) could not be checked on the page because their hosts don't resolve from this session.

## OPEN ERRORS

None.
