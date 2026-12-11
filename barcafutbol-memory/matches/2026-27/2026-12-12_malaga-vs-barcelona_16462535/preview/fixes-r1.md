# Fixes, round 1 (check-a.md: 7 open; check-b.md: 13 open)

All changes are in draft.md and then carried into malaga-vs-barcelona-match-preview.md/.html (rebuilt with build_html.py), plus chart-data, charts, charts-x and thread.md as listed. Every chart was re-rendered through the house validator (`build_charts.py`, all 14 + 4 X versions, no errors). Changed PNGs were opened and checked: 06, 07, 09, 14, x-14. The new HTML body is 2,183 words with 14 figures, 0 provider mentions and 0 trace comments.

| # | Error (checker) | Fix |
|---|---|---|
| A1 / B11 | Flick quote from Barça Blaugranes not confirmed on the page | Ruling 2: no direct quote. Replaced with "Flick said his side had taken a big step forward but still had a long way to go, according to Barça Blaugranes" (linked). |
| A2 / B11 | Andalucía Información Spanish headline quoted | Replaced with a paraphrase: "reported that Málaga and Funes had parted ways and that Francis Bravo would take charge on an interim basis" (linked). Translation removed. |
| A3 / B11 | FútbolFantasy Bernal/Cancelo line quoted | Replaced with a paraphrase: "which said Marc Bernal and João Cancelo are available again after returning to the squad against City" (linked). |
| A4 | Chart 07 alt text said most conceded goals came "from inside the six-yard area and penalty spot" | Computed in code (chart-data 07 `conceded_goal_locations`): 2 of 11 inside the six-yard box, 10 of 11 within 12.6 m of the goal line. New alt: "ten of the 11 goals scored from within about 12.6 metres of the goal line". The Málaga half of the alt now says their shots split almost evenly inside/outside the box. |
| A5 / B5 | Chart 09 caption "four most-used attackers" unsupported | Caption changed to "Four Málaga attackers pulled for this preview…". Chart title changed to "FOUR MÁLAGA ATTACKERS, PER 90". |
| A6 / B7 | Chart 10 alt text said Fermín leads key passes | New alt: "Adeyemi leads key passes, xA, box touches, dribbles and big chances missed, with Fermín close behind on key passes and xA". |
| A7 / B10 | Canal Sur attribution for Funes's apology | Ruling 2: sentence cut entirely. |
| B1 | Box-shot counts from shot-map coordinates (16/32, 35/43) disagree with the match statistics | Ruling 1: chart-data 07 now sums `totalShotsInsideBox` / `totalShotsOutsideBox` (period ALL) across the three matches in code: Málaga 17 inside, 15 outside of 32; opponents 36 inside of 43 (asserted equal to the shot totals). The coordinate-based `inside_box` field was removed. Chart 07 subtitle: "17 of Málaga's 32 shots came from inside the box; 36 of the 43 they faced did". Note: "location only; box counts from the match statistics". Prose: "Fifteen of Málaga's 32 shots came from outside the box. Opponents took 36 of their 43 from inside it." The last section now reads "almost half" (15 of 32 = 47%, which the totals support). The caption says the map is for location only. |
| B2 | Niño v Chupete was not like-for-like on minutes | Prose: "Chupete, the other striker, has a similar xG total, 4.21, but over 1,025 minutes, and one goal from it. Seven goals against one from a similar total." Thread post 3: "Chupete has 4.21 xG in 1,025 minutes and one goal." |
| B3 | Opening overreached on Barça's second halves | Changed to "stop letting the last quarter of an hour turn into a race against its own legs?" |
| B4 | Line-ups heading compared against an unstated baseline | New H2: "Predicted Line-ups: A Back Three For Málaga, Chupete On The Bench". |
| B6 | Chart 06 alt text said "a flat 4-4-2" at Osasuna | New alt: "listed as 4-4-2 at Osasuna with Pastor the deepest defender, a 4-2-3-1 against Athletic, a back three with Puga high on the right at Sevilla". |
| B8 | Chart 06 name labels drifted away from their markers | `mal_charts.shapes_triple` redrawn: markers show shirt numbers only, a shirt-number key sits under each pitch, and overlapping markers are nudged further apart (5.2 m threshold, three passes). There are no floating name labels left. |
| B9 | Chart 14 / x-14: "Herrero" label touched Recio's marker; "Joan García" label sat on the box line | Keeper labels now sit below their markers like every other player. Keepers moved inward (x 9 and 96) so the labels clear the goal line and the six-yard box. Checked in 14 and x-14. |
| B12 | Heading "Half The Ball, Very Little In The Box" contradicted the shot data | Changed to "How Málaga Play: Half The Ball, Few Real Chances". |
| B13 | Thread post 4: clean-sheet run unlabelled | Now reads "→ 9 straight wins and 7 games without a clean sheet (both all competitions)". |
| Voice (ruling 3) | "we" used for the publication | "the match data we pulled" became "the match data, as pulled late on Thursday"; "We do not have the numbers" became "There are no season numbers … in this data set"; "our set" became "the set". The remaining "we/our" refer only to Barça as the stake. |

Thread recounted in code (len): 300, 342, 300, 341, 335. All are 500 or under. There are no exclamation marks, one emoji, and three hashtags on the last post only.

Not committed, not pushed. Ghost and Typefully were not touched.

## Round 2 (check-b-r2.md: 3 open, 1 advisory)

| # | Error | Fix |
|---|---|---|
| B-r2 1 | Chart 09 alt text still said "Málaga's four main attackers" | Now reads "Per-90 matrix for four Málaga attackers pulled for this preview: …". The rest is unchanged. |
| B-r2 2 | "something we should not ignore" used "we" for writer and reader | Now reads "That run of wins hides something easy to miss: Barça have not kept a clean sheet in seven matches (all competitions)." |
| B-r2 3 | "Francis Bravo" named in full twice in a row | The second mention now reads "101TV reported that Bravo, the reserve-team coach, will sit on the bench against Barça." |
| Advisory | Chart 03 subtitle "create almost nothing" | Changed to "then create very little". Re-rendered 03 through the validator and opened the PNG. |

draft.md was edited, then .md and .html were rebuilt with build_html.py. All three copies carry the three text fixes. The HTML body is 2,181 words, with 0 provider mentions and 0 comments. Not committed. Ghost and Typefully were not touched.
