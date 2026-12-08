# Check A (self-check, review): Barcelona 2-1 Manchester City, event 16938782

Run by the lead writer as a separate step, not by an independent sub-agent. Sub-agents cannot launch further sub-agents in this session, and the orchestrator will run independent Checkers A and B.

The checking code reads only `raw/*.json`, never data.json:

- `review/checka/draft_check.py` (draft prose)
- `review/checka/charts_check.py` (chart-data JSON)
- `review/checka/thread_check.py` (thread)

## Result: 0 open errors (round 1)

| Item | Checks | Errors |
|---|---|---|
| Draft prose: every number, name, minute, scorer, assist, card, sub and rating, plus derived figures | 103 claims | 0 |
| Chart-data JSON values against raw (charts 02, 04, 07, 09, 10, 11, 12, 13, 14, 15, 17, 18, 19, 20) | 134 values | 0 |
| Thread | 43 | 0 |

### Numbers in the draft and how each was checked

I listed every number token in the visible prose (comments and alt text excluded) and mapped each to a claim in draft_check.py.

Chart titles, subtitles and card texts that carry numbers are covered by the same claims:

- 28 m, 4 min 58 s, about 7 m, about 5 m
- "Eight Barça shots in the first 34 minutes"
- 8 of 10 aerial duels, 44 to 41
- 22.6% and 22.4%
- 0.30 and 0.01
- 0.43 xA and 38%
- 16 to 8, and six each
- the score card stats

### Derived figures, recomputed (formulas)

| Figure | Value | Formula |
|---|---|---|
| Gap between Haaland's and Raphinha's goals | 298 s | shotmap timeSeconds 4651 − 4353 |
| Raphinha's touchline pass to his shot | 27.87 m | hypot((89.3−75.6)×1.05, (40.8−5.7)×0.68) |
| Fermín's shot distance | 7.09 m | hypot((100−94.3)×1.05, (44.4−50)×0.68) |
| Haaland's shot distance | 4.74 m | goal-action coordinates mirrored for the away side |
| City xG from 66' | 0.3933 | sum of shotmap xg for time ≥ 66 |
| Barça xG from 66' | 0.3616 | sum of shotmap xg for time ≥ 66 |
| Olmo's share of team xA | 38.46% | 0.4343 / 1.1294 |
| Bench xG + xA | City 0.3041, Barça 0.0095 | sum of xG + xA of players coming on |
| Heatmap thirds | final third 22.6 / 22.4; own third 34.4 / 29.6 | share of playerPoints with x > 66.7 or x < 33.3 |
| Midfield per 90 | per player | raw × 90 / minutes |
| Pass accuracy | 88.3 / 84.3 | accuratePasses / passes |
| Goals minus xG | +0.66 / +0.18 | goals − xG |
| First-half momentum | 33 of 46 readings Barça's | count of MOM values > 0 |
| 73'-78' momentum | 6 of 6 City | longest second-half run, unique |

## Fixed during the self-check

| Chart or text | Problem | Fix |
|---|---|---|
| Chart 05 subtitle and caption | "inside the six-yard box" was wrong: the shot was 5.99 m from the line | Changed to "just outside" |
| Chart 15 subtitle | Olmo's 0.43 xA is NOT more than Raphinha's 0.31 + Adeyemi's 0.17 | Changed to "38% of Barça's total and the most on the pitch" |
| Chart 08 subtitle | The claim about flanks and middle was not supported | Replaced with the measured final-third shares |
| Chart 19 subtitle | "added legs" was not measurable | Replaced with the xG + xA sums |
| Chart 17 | It used `totalProgression`, which is ambiguous | Switched to totalBallCarriesDistance and totalProgressiveBallCarriesDistance; subtitle scope changed to "any team-mate" |
| Chart 14 | It had a "possession lost" slice coloured as a strength | Replaced with shots on target |
| Draft | Midfield-matrix reading said Olmo had a "single dark cell" (wrong) and "Fermín's column" | Corrected |

## Identity

Event 16938782, 2026-12-08 20:00 UTC, FC Barcelona v Manchester City, UEFA Champions League 26/27 league phase round 6, Spotify Camp Nou, 2-1 (HT 1-0), referee Clement Turpin.

## Not verifiable / not used

- No quotes (press hosts fail DNS). Two attributed paraphrases are marked as unverified in the trace.
- No per-player heatmaps.
- No official player-of-the-match award is claimed.
