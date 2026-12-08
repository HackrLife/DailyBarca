# Check A on final.md (post-Gemini), 9 Dec 2026
Run of the same independent raw-only script, `checks/checker_a.py ../final.md` (output: checks/check-a-final-run.txt). As with check-a.md, this was run inside the writer session because no Agent tool was available; the orchestrator should repeat it with an independent agent.
- 159 checks: every number, name, minute, scorer, assist, rating, date and rank in the prose, plus all 12 chart-data files: **159 PASS, 0 FAIL**.
- Numeric tokens in final.md prose not covered by a check: none.
- Sorted list of every numeric token in final.md is identical to verified_clean.md (Gemini changed no numbers; its own number_check also returned none missing / none new).
- "Sofascore" occurrences in final.md: 0.
Open errors: **0**.
