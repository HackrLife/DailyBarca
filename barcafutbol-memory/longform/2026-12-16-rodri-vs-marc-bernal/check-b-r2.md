# Check B, round 2: analysis, visuals, style. Rodri vs Marc Bernal

Checker B. I re-ran the full check on the files as they stand after `fixes-round1.md`. The only file I wrote is this one. Line numbers refer to `rodri-vs-marc-bernal.md`.

## What was checked

- Read in full: `fixes-round1.md`, the new `rodri-vs-marc-bernal.md` and `.html`, and the changed `draft.md` source comments (Elche tackles, formations, Kannan quote).
- Reopened all 12 PNGs.
- Recomputed new figures from `data.json` (per-match lineups):
  - Bernal's per-match LaLiga tackles.
  - Substitute minutes, 309/11 = 28.1.
  - Dribble totals, 7 and 3.
  - Per-touch ratio, 1.86.
  - The "four of the other five" possession-lost claim.
  - The rating-breakdown sums.
  - The six 4-2-3-1 pairings.
  - Chart 08 wedge radii against percentiles.
- Mechanical: grep for Sofascore, em/en dashes, "the chart", "look at", "tells you", lane words, "Emisoras", "singled out", banned handles and lists. Also word count, meta lengths, MD/HTML parity and accents.

### Item counts

| Item | Result |
|---|---|
| Body paragraphs (MD = HTML) | 46, parity passes, 0 diffs, 0 HTML comments |
| Body words | 2,993. Inside 2,500-3,000, but only 7 words of headroom (see N9) |
| h2 / charts / figcaptions | 14 / 12 / 12 |
| meta_title / meta_description | 49 / 148 chars, pass |
| Em dashes, en dashes, Sofascore in text/alt/captions/meta, banned handles, lists, "tells you", walk-through phrases | 0 each, pass |
| Accents | Pass (no Fermin/Malaga/Alaves/Atletico/Garcia; "Barca Blaugranes" is the outlet name) |
| Credit line exact, small #3a3a3a "Data: Sofascore", solid #0d1117 background, Rodri crimson / Bernal gold | 12/12 charts, pass |
| Round-1 errors (A1-A16, C1-C11, S1-S8) | 33 items: 31 resolved, 2 partly resolved (A11, S2) |
| New problems introduced or newly found | 11 (N1-N11) |

## Round-1 errors: status

| R1 | Issue | Status |
|---|---|---|
| A1 | "Neither does" | **Resolved.** Lines 35-40 now say Rodri leads 7 of 11 on both sides of the ball; caption 2 says "seven of eleven". |
| A2 | Ball security "in the squad ranking" | **Resolved.** Line 154 now says Bernal loses the ball less than 4 of the other 5 (checked: Pedri 11.03, Olmo 11.71, Eric 9.21, Fermín 13.88). |
| A3 | Standfirst per-90 "far less" | **Resolved.** Now "per touch, loses it about half as often" (5.69/10.59 = 0.54). |
| A4 | Swaps stated as fact; "all season" | **Resolved.** Lines 12 and 124 now say "fits one replacing the other", name the 3 Bernal-started matches, and say only Málaga is confirmed. |
| A5 | "Year of Growth" | **Resolved.** Heading changed; "on 15 aerial duels" added. |
| A6 | "On these numbers worth trying again" | **Resolved.** Line 162 now says nothing measures the pair side by side. |
| A7 | Double pivot generic | **Resolved.** Line 129 is specific. Pairings verified in the draft comment (Elche Bernal+Gavi; Rayo, PSG Bernal+Pedri; Betis, Villa, Atlético h Rodri+Pedri). |
| A8 | Key-pass sample | **Resolved** (lines 58, 148, 160). |
| A9 | "Deeper" | **Resolved.** Both own-third and final-third shares now given. |
| A10 | Heatmap called touches; lane convention | **Resolved.** Left/right claims removed; "heatmap points"; weight v touches stated. |
| A11 | Game state asserted | **Partly resolved.** Line 150 is now hedged and supported (11/11 wins). Line 115 still says "comes on around the hour with the game decided" as a flat statement; see N6. |
| A12 | "Singled out one quality" | **Resolved.** Q2 quote cut. |
| A13 | "Rating rewards passing" | **Resolved**, but the replacement sentence raises N4. |
| A14 | Errors framed by 570 min only | **Resolved** (line 91). |
| A15 | Tackle-success sample | **Resolved** (line 67, "28 and 21 tackles"). |
| A16 | Hamstring (no change asked) | N/A |
| C1 | Chart 04 caption ignored dribbles | **Resolved.** Caption and prose now mention dribbles. |
| C2 | Chart 10 hidden markers, lines over gaps, labels struck through | **Resolved.** Offsets make Athletic and PSG Rodri points visible; lines break at every absence; average labels sit above their lines. |
| C3 | Chart 11 order and empty axis | **Resolved.** Starter first (Athletic, Rayo, PSG gold first); x 0-95; legend below. |
| C4 | Chart 08 no percentiles, 0 slices invisible, "Intercep- tions" | **Resolved.** "value / pct" labels; 0-pct slivers visible; label fixed; wedge radii check out (e.g. Rodri xA about 0.39 of full length at 40 pct). |
| C5 | Chart 07 subtitle units | **Resolved.** "unit in each row label" plus footnote. |
| C6 | Chart 09 "every LaLiga minute" | **Resolved.** Subtitle now "Season heatmap points: where their on-ball actions were recorded". |
| C7 | Chart 12 hidden dots, no aerial counts | **Resolved**, with a cosmetic side effect (N10). Aerials footnote added. |
| C8 | Chart 01 "0" for unused | **Resolved** ("unused"). |
| C9 | Chart 02 crowding (minor) | Unchanged; acceptable. |
| C10 | Charts 03, 05, 06 | Unchanged; still correct. |
| C11 | Captions 11, 12 lacked season | **Resolved.** |
| S1 | "Last two rows" | **Resolved** ("Losing a duel has a price."). |
| S2 | Consecutive chart intros | **Partly resolved.** 05/06 and 08/09 are now different. 07 and 08 are now the same construction; see N5. |
| S3 | Charts 02 and 12 introduced by question or caveat | **Resolved.** |
| S4 | Undefined metrics | **Resolved.** Touches, long balls, interceptions, aerial duels, dribbled past, dispossessed and errors are now defined. |
| S5 | Translation not marked | **Resolved** ("as reported in English by" for Q4 and Q5). |
| S6 | Stock-label headings | **Resolved.** All 14 headings are specific. |
| S7 | Grammar items | **Resolved** (all six). |
| S8 | writer-notes h2 count | **Resolved** per fixes log. |

## New problems (N)

**N1. The tackle lead rests on one match, and the new intro builds on it (line 62, also lines 35, 67, 160 and caption 5).** The new close-up says "At Elche ... Bernal made eight tackles in 80 minutes. That appetite runs through his season". Per-match data shows those 8 are 8 of his 21 league tackles. Without Elche he has 13 tackles in 490 minutes, which is **2.39 per 90, below Rodri's 2.72**. "Runs through his season" is therefore wrong. And "Bernal tackles more", which the radar, chart 05, the pizza and the verdict all repeat, depends on a single afternoon. This is the same small-sample problem the article flags elsewhere, now on its headline defensive finding.
Fix (line 62): "At Elche, Bernal made eight tackles in 80 minutes, and that one afternoon carries his season figure: take it out and he makes 2.39 tackles per 90, fewer than Rodri's 2.72." Add "(eight of them at Elche)" after "from 28 and 21 tackles" at line 67. In the verdict (line 160), change to "He makes more tackles per 90, though eight of his 21 came in one match". Add the derived figure to derived.json with a trace.

**N2. The verdict's role for Bernal contradicts the data (line 162).** Line 162 says "the man you bring on to win the ball back in a game that has turned physical". In LaLiga, 20 of Bernal's 21 tackles came in his five starts (370 minutes, 4.86 per 90). He made **1 tackle in about 200 minutes off the bench** (Valencia 28, Levante 24, Racing 29, Sevilla 10, Getafe 19, Alavés 45, Málaga 45). The ball-winning comes when he starts, not as a substitute. It is also the opposite of the old "chasing opponent inflates his tackling" idea, which the writer cut.
Fix: "...a different tool rather than a copy: a starter for the matches that will be fought on the ground, where his tackles have come (20 of 21 in his five league starts), and a half-time option to rest Rodri at 3-0, as Flick did at Málaga." Consider adding the start/bench tackle split to the "game state" warning (line 150).

**N3. "Opening weekend" is unsourced (line 62).** The data starts at Elche on 23 Aug, but nothing in the data, scrape-log or sweep says it was LaLiga matchday 1.
Fix: "At Elche on 23 August" or "in Barça's first league match in our data".

**N4. The rating breakdown undercuts the point it supports (line 102, and verdict line 158).** The new sentence gives passing 0.34 v 0.11 and shooting -0.03 v -0.34. The gap in the shooting component (0.31) is larger than the passing gap (0.23). So more of the 7.66 v 6.85 difference comes from Bernal's shooting than from his passing, and shooting is barely part of a No. 6's job. The verdict still uses "His 7.66 average rating is the best of the six" as evidence that Rodri is better "at the things a Barça No. 6 exists to do".
Fix: end line 102 with "so the biggest single piece of the gap is Bernal's shooting, not his passing." Either drop the rating sentence from the verdict at line 158 or qualify it. This should be word-neutral if line 158's rating sentence is cut.

**N5. Charts 07 and 08 are introduced the same way (lines 84, 95).** Both are a single-sentence paragraph of the form "[framing phrase]: [claim]":
- "The consequence first: per touch, Bernal gives the ball away 1.86 times as often as Rodri."
- "Inside the squad the split is starker: Rodri is the best... on six of fourteen measures, Bernal on two."

This breaks the no-two-consecutive-intros rule that round 1 fixed for 05/06 and 08/09.
Fix (08): merge into the end of the previous section's audit paragraph, or rephrase without the colon frame, e.g. "Rank them against the rest of the midfield and Rodri comes out best on six of fourteen measures, Bernal on two."

**N6. A flat game-state claim remains (line 115).** "He comes on around the hour with the game decided" is stated as fact. Line 150 correctly says the score at each substitution is not in the data.
Fix: "...because he comes on around the hour, often with the game already won."

**N7. "This week" is out of date (line 73).** Kannan's piece is dated Sunday 13 Dec. The article is dated Thursday 17 Dec, so that is the previous week.
Fix: "argued on 13 December" or "argued at the weekend".

**N8. Subject-verb agreement (line 162).** "The two of them together, the 45 minutes against Alavés, has been tried once at length."
Fix: "Playing them together, as in the 45 minutes against Alavés, has been tried once at length."

**N9. No word headroom (body 2,993).** Any fix that adds words (N1, N2, N4, N6) will push the body past 3,000.
Fix: make offsetting cuts. Candidates:
- Line 131's standalone "One more usage figure." sentence (4 words).
- "The detail goes phase by phase." (line 40, 6 words).
- "That is less than two full matches of joint football in four months." (line 129, 13 words; the heading already says it).

**N10. Chart 12 offset dots read as stray markers (`12-year-on-year.png`).** Where old and new values are within 5 points, the grey dot is lifted above the row with no connector. This happens for Bernal's accurate passes and pass accuracy, and Rodri's recoveries, duels won % and aerial %. The lifted dot looks like a third data point.
Fix: keep the dots on the row and draw the old dot as a hollow ring behind a smaller filled new dot. Or add a short vertical tick linking the lifted dot to its row.

**N11. Chart 11 axis label and subtitle pull against each other (`11-swaps-overlaps.png`).** The x-axis label says "Minutes, in match order: the starter's minutes first". The subtitle says "not a timeline of exact substitutions". Both are true, but together they confuse.
Fix: change the axis label to "Minutes (starter's share first; order approximate)".

## Charts reopened: other observations (no error)

- 01: "unused" cells correct, everything else unchanged and correct.
- 02, 03, 04, 05, 06: unchanged files, still correct.
- 07: subtitle and footnote now consistent.
- 08: value/pct labels legible. Minor crowding: Bernal's "1.42 / 40 pct" (key passes) and "0.79 / 60 pct" labels sit across wedge borders, but they are not clipped.
- 09: lane rows removed; "central lane = middle third of the width" defined in the footnote.
- 10: line breaks verified at Betis/Real Madrid (Bernal), Atlético a/Villarreal/Sabah (Rodri) and Deportivo/Atlético h/Celta (Bernal).
- 11: segment order verified against chart-data (Bernal first for Athletic, Rayo, PSG).
- 12: subtitle names both seasons.

## Could not be verified

- That Elche was LaLiga matchday 1 (N3).
- The scoreline at each Bernal substitution.
- Quote originals behind the relays (unchanged from round 1).
- The provider's exact definitions for "defensive contributions" and the rating components.
- Whether the "4-2-3-1" pairings in the draft comment (from `barca_starting_midfielders_position_M`) reflect the actual on-pitch double pivot rather than nominal lineup positions.
