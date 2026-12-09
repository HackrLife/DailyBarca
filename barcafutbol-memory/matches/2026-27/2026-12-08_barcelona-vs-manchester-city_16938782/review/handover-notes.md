# Handover notes: Barcelona 2-1 Manchester City review + match thread (event 16938782)

Match link for checking: https://www.sofascore.com/football/match/fc-barcelona-manchester-city/rsrgb#id:16938782

## Thread (late: due 4 h after full time)
- review/thread.md and review/THREAD_READY.md: 7 posts (325/266/340/310/294/354/297 chars), 🧵 only emoji, 3 hashtags on last post.
- Charts: post 1 x-20-score-card (re-rendered after the independent check: '2-1' hyphen instead of en dash; cosmetic), post 2 x-04-xg-race, post 3 x-12-shot-map, post 4 x-02-momentum (review/charts-x/, 3600x2025, 300 dpi).
- Not saved to Typefully (orchestrator's job).

## Review
- Headline: Barça beat Manchester City 2-1. Raphinha answers Haaland inside five minutes, at the end of City's longest spell of the second half
- Structure THE MOMENT (structure.md; STRUCTURES.csv row added). 20 charts in review/charts/, chart data in review/chart-data/, builders in review/chart-lib/.
- Status: independent Checker A (4 errors) and B (9 errors) all fixed (fixes-independent.md); self re-check 109 + 134 checks, 0 errors; Gemini run in 3 parts and reconciled (reconcile.md); final.md re-checked (check-a-final.md, 0 errors). Outputs: barcelona-2-1-manchester-city-match-review.html / .ghost.html / .md (2,828 words, 20 figures, no h1).

## Suggested Ghost metadata
- slug: barcelona-2-1-manchester-city-match-review
- meta_title (64): Barça 2-1 Man City: Raphinha answers Haaland inside five minutes
- meta_description (160): Barcelona 2-1 Manchester City match review: Raphinha's 78th-minute winner, from Olmo's pass, came while City were on top. How the night got there, in 20 charts.
- tags: Match review, Champions League, Barca vs Manchester City, Raphinha, Dani Olmo, Karim Adeyemi, Fermín López, Hansi Flick
- feature image: charts/20-score-card.png (placed last in the body by design)

## Data gaps and care points
- No per-player heatmaps (playerDetails unreadable); team heatmaps only, labelled "heatmap points".
- No quotes: press hosts fail DNS; two attributed paraphrases (Olmo/Goal, Maresca/EFE) flagged unverified in sweep.md.
- Player of the match: rating facts only (Raphinha 8.0, top rating). Press disagree (some say UEFA named Olmo); no award claimed.
- City woodwork: team stat 2; per-player hitWoodwork credits Enzo Fernández and Khusanov, whose shotmap entries read "save" (stated as "credited with").
- Big chance v xG: Rodri's 30' header is a "big chance missed" at 0.04 xG; used as a self-audit, not as a fact about the chance.
- Goal-mouth height on goal cards approximate (bar at z = 40 units); the location label is authoritative.
- No UCL table in the pull (team standings are LaLiga); no table claims made.
- Sub-agents could not be launched from this agent; self-checks were run by code (review/checka/, review/checkb/); independent checkers are run by the orchestrator.
