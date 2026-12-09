# Check A (thread): FC Barcelona 2-1 Manchester City, event 16938782

**Method.** The Agent tool is not available in this session, so no separate sub-agent could be launched. This pass was run by the lead as a separate step: new code (`review/checka/thread_check.py`) that reads only `raw/*.json` (never data.json) and recomputes every number, name and minute in `thread.md`.

## Result: PASS, 0 open errors (round 1)

- **Checks:** 43, covering identity plus posts 1 to 7.
- **Identity:** event 16938782, 2026-12-08, FC Barcelona v Manchester City, UEFA Champions League 26/27 round 6, 2-1 (HT 1-0).
- **Derived figures, recomputed:**
  - 298 s, from shotmap timeSeconds 4651 − 4353.
  - The longest negative momentum run of the second half is 73'-78' with 6 readings. It is unique; the next longest is 4.
  - City from 66': 4 shots, 0.393 xG.
  - Barça from 66': 2 shots, 0.362 xG, both Raphinha's.
- **Ratings:** from lineups statistics and the bestPlayers leaderboard. Raphinha's 8.0 is the only 8.0. No award is claimed.
- **Next fixture:** team nextMatches[0] is Málaga CF v FC Barcelona, LaLiga, 2026-12-12T17:30Z, a Saturday.
- **Absences:** lineups missingPlayers lists Lamine Yamal, Pedri and Frenkie de Jong, each with type "missing".

The full output of `python3 review/checka/thread_check.py` is 43 OK lines, 0 errors.

## Round 2 (after the independent check)
The 5 wording fixes from check-thread-independent.md and its advisory were applied. thread_check.py was re-run: 43 checks, 0 errors. New lengths: 306, 283, 331, 337, 294, 354, 281 (matching thread-final.json).
