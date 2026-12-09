# Fixes from the independent checks (check-a-independent.md, check-b-independent.md)

Applied to draft.md (and carried into final.md). The orchestrator's reconciliation was followed where the two checkers overlapped.

## Checker A: open errors

| # | Fix |
|---|---|
| A1 | Headline: "…at the end of City's best spell" became "…at the end of City's longest spell of the second half". It now uses "Barça" (B E7). |
| A2 | Standfirst: "six-action move" became "five-pass move". The trace notes 5 passes, plus the goal, for 6 actions. |
| A3 | Olmo's position: "on the edge of the area" became "about seven metres outside the area", in both places. Trace: (84.3 − 77.7) × 1.05 = 6.9 m. This was preferred over B's "23 metres out", per the orchestrator. |
| A4 | Chart 07: body changed to "the deepest of the starting midfielders"; alt text to "Rodri the deepest of Barcelona's starting midfielders"; chart subtitle to "Rodri the deepest starting midfielder…" (re-rendered). |

## Checker A: advisories taken

- "Four minutes earlier" became "Nearly five minutes earlier" (298 s).
- Alt text for chart 12 became "Barcelona's 16 shots, 13 of them inside City's box".

## Checker B: open errors

| # | Fix |
|---|---|
| E1 | Covered by A1, using the orchestrator's wording. |
| E2 | Close: "second best after Maresca's changes" became "a game that was level at best after Maresca's changes". |
| E3 | "Barça survived it rather than managed it" became "Barça were matched in those minutes, not in control of them". |
| E4 | "good enough to be 2-0" became "much the better of the first half, 0.79 xG to 0.13, and it ended only 1-0". |
| E5 | Covered by A3. |
| E6 | The Maresca paraphrase is now attributed: "Maresca told the Spanish agency EFE…". |
| E7 | Headline uses "Barça". |
| E8 | Every chart walk-through listed (about 25) was replaced with the exact wording given. On line 38, Olmo's position uses A3's wording. |
| E9 | "in the minutes between 66' and 78'" became "with a set piece at 73'". |

Two extra walk-through phrases were also removed:

- "Mostly, into a long flat line" became "Mostly, into a long stalemate on the scoreboard".
- "The row worth pausing on" became "The number worth pausing on".

## Checker B: advisories taken

| # | Fix |
|---|---|
| A1 | Chart 07: the Ndiaye and Nunes labels now sit to the right of their own markers, so they cannot be confused (label positions set in build_charts.py; city_charts.py supports per-player label offsets). |
| A2 | Chart 20: the title, score and half-time now use a hyphen throughout ("2-1", "1-0"), matching the subtitle. |
| A3 | "is going to concede from a dead ball sooner or later" became "is always at risk from a dead ball". |

Note: re-rendering chart 20 also re-rendered review/charts-x/x-20-score-card.png, so the thread's image now shows "2-1" with a hyphen in place of "2–1" with an en dash. No numbers changed. If the Typefully draft already has the old image, the change is cosmetic only.

## Other

- "Rodri against the club he left" was dropped. It was supported only by the sweep. It now reads "That was Rodri's evening."

## Re-check after the fixes

Recomputed from raw only:

- draft_check.py: 109 claims (6 added for the new wording), 0 errors.
- charts_check.py: 134 chart values, 0 errors. Its chart 20 expectation was updated to the hyphen form.
- Word count: 2,821 after the fixes; final.md is 2,828.
