# Check B (self-check, review): Barcelona 2-1 Manchester City, event 16938782

Run by the lead writer as a separate step, not by an independent sub-agent. The orchestrator will run independent checkers.

## Result: 0 open errors (round 1)

## 1. Data re-pull

- **Run:** zen-studio/sofascore-scraper run dsTp5SJV16E9mAiP8, dataset VmEL9n9V11LfLTO19, matchSections without playerDetails, cap USD 1.00.
- **Diff:** `review/checkb/diff_repull.py`.
- **Compared:** meta, 92 momentum points, goals, 8 subs, 2 cards, 24 shots, goal timestamps, 46 stat pairs and the rating leaderboard.
- **Result:** 0 differences.
- **Not re-pulled into the diff:** lineups player statistics (large field).

## 2. Analysis

These claims follow from the numbers:

- "Against the run of play" follows from 6 of 6 City momentum readings at 73'-78' and City's second-half xG lead.
- "Not a reward for control" is supported.

Like for like:

- Team stats are compared within this match only. No cross-competition comparison is made, and LaLiga season numbers are not used.
- Per-90 figures state minutes, and Bernal's 20 minutes are flagged as a small sample.
- The pizza states its set (14 Barça outfield players, raw totals) and its limit.

Self-audits in the piece:

- momentum is a model
- big chance against 0.04 xG (Rodri)
- heatmap points are not touches
- percentiles are within one squad

Softened during the check:

- "usually a side…" became "you might expect…"
- "went over them" became "on these numbers…"
- "last half hour" became "last 24 minutes"
- the close's "second best for the last half hour" became "second best after Maresca's changes"
- heading "Kept It Level" became "Kept City To One"

Other:

- No overreach beyond these. No predictions and no betting.
- Player of the match: rating facts only.

## 3. Visuals (20 PNGs + 4 X renders)

**Opened:** all 20 article charts and all 4 X renders. Charts 01, 02, 03, 05, 06, 07, 08, 10, 11, 12, 13, 14, 15, 16, 17, 18 and 19 were opened at final or near-final state; charts 04, 09 and 20 were opened in their X versions, which use the same code.

**Every chart:**

- Subtitle: "Barcelona 2-1 Manchester City · Champions League 26/27, league phase · 8 Dec 2026".
- Credit: "Dev Das · BarcaFutbol · @HackrLife".
- Attribution: "Data: Sofascore" in #3a3a3a, small, bottom left, on #0d1117.
- Sofascore never appears in a title, subtitle or legend.
- 300 dpi, solid facecolor.

**Sides:** Barça attack right on the shot map. Both teams attack upward on positions and heatmaps. Adeyemi is on the right (y < 50), consistent with Koundé at RB.

**Fixed:**

- Shot map label overlaps.
- Momentum sub-label crowding.
- Bench-impact legend covering Olmo's bar.
- Fermín card subtitle (just outside the six-yard box).
- Creators subtitle, which was false.
- Adeyemi subtitle scope.

## 4. Structure and house rules

- **Structure:** THE MOMENT. It is not among the last five structures in STRUCTURES.csv.
- **Opening:** a present-tense scene. Celta's was the reader's question, so this differs.
- **First chart:** the goal card. Not the score card, match statistics or average positions.
- **Headings:** 10, all match-specific, with no stock labels.
- **Chart intros:** 20 intro comments, no two consecutive the same (checked in code). The prose before each chart matches its method.
- **Banned phrasing:** "Sofascore" appears 0 times in visible text (title, standfirst, headings, captions, alt text). "The chart shows" appears 0 times, and no chart is walked through.
- **Word count:** 2,938 (body without comments and alt text, captions included). The range is 2,500–3,000.
- **Spelling and accents:** checked (Fermín López, Joško Gvardiol, Jérémy Doku, Marc Guéhi, Málaga, Spotify Camp Nou). "Barca" without the accent in the headline is house style.
