# Check A: data (draft.md + charts), 9 Dec 2026

**How this check was run (read first).** The brief asked for two independent checker sub-agents launched with the Agent tool. That tool is not available inside this writer session (no Agent/Task tool is exposed), so Checker A was run as an independent verification script, `checks/checker_a.py`, written separately from the build code: it reads ONLY `raw/*.json` (plus the City `data.json` the piece cites), does not import `chart-lib/build.py` or `derived.json`, recomputes every derived figure itself (per 90 = value / minutes x 90; percentile = (others below + 0.5 x ties) / 8 x 100; shares = sum of heatmap counts in zone / 815), and compares with the prose and every `chart-data/*.json`. It also lists any numeric token in the prose that no check covers. **The orchestrator should still run a true independent Checker A agent before publishing.**

## Scope
- 154 prose claims (every number, name, minute, scorer, assist, rating, date, rank in the stripped prose) + 12 chart-data files = 166 checks in round 1; 157 in round 2 (after additions).
- Coverage test: numeric tokens in prose not mapped to a check = none (only structural tokens allowed: "90" of per 90, "2026", "450" threshold, "No. 10", event ID, "out of 100", dates/minutes already checked).
- Identity: player 1153270 Fermín López, FC Barcelona, LaLiga 26/27 season 97268; best game event 16421091 (2026-10-31, FC Barcelona 6-1 Deportivo Alavés, round 11) confirmed from the incidents file and seasonRatings.

## Round 1 (raw output checks/check-a-round1.txt is the post-fix run; errors found before it)
| # | Item | Draft said | Raw says | Fix |
|---|---|---|---|---|
| 1 | Fermín xG per 90 (Olmo section, Fit section) | 0.45 | 4.6151/934*90 = 0.4447 -> 0.44 | changed to 0.44 (2 places) |
| 2 | Raphinha xG per 90 | 1.25 | 15.4488/1117*90 = 1.2447 -> 1.24 | changed to 1.24 |
| 3 | Trace comment, Celta kick-off | ts 1796587200 | 1796500800 (2026-12-05 20:00 UTC) | trace fixed |
| 4 | City: "Olmo came on" | came on | Olmo starter=true (subbed off 89') | rewritten: both started |

## Round 2
`checks/check-a-round2.txt`: 159 PASS, 0 FAIL (after Checker B wording fixes added two checks: G+A per 90 growth 80%, Pedri and Rodri top-two for recoveries). Chart data 01-12 all PASS (ratings list and mean; heatmap shares, point count 722, weight 815; competition rows; four-season per-90 and actual-minus-expected; pizza per 90, percentiles, ranks and set membership; Fermín v Olmo per 90; Alavés actions and rating; home/away splits; cost chart per 90 + pass %; attributes; xG/xA scatter).

## Not verifiable from raw (kept as attributed paraphrase, no numbers)
Sweep items (all snippet-only, WebFetch blocked for 3cat.cat and es.ara.cat in this session): May foot surgery and missed World Cup; "worst summer of his life" (paraphrased, not quoted); shirt change 16 -> 7; Ara interview remarks (AM best position, open to false nine, wants to win the Champions League); SPORT/Barça Universal false-right-winger report; Olmo/Fermín pecking-order reports; red card from the bench v Villarreal, two-match ban, appeal; Flick's remarks after Villarreal and in Aug 2025. No direct quotation from any of them appears in the piece.

Open errors: **0**.
