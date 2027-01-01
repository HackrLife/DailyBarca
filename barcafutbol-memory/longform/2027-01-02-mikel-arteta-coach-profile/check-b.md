# Check B: analysis, visuals, style (2 Jan 2027, Sydney)

## Re-pull (zen-studio/sofascore-scraper, cap $1.00 a run)
| Run | Dataset | Items | Content |
|---|---|---|---|
| yw7JT3Wse0uqQSEOU | m8bLgJufYEOJUQGW3 | 4 | matches 16938805, 16363907, 16938807, 16363749 |
| jAP0Jml40t7XAiUMy | Z7Boq0PAXfahnHzwq | 1 | Arsenal: standings, seasonStatistics |

Scores, managers, formations, every team statistic (all periods), every shot and its xG, and average positions match raw/r0201-*. Goals, substitutions, line-ups and minutes match the 30 Dec raw/match-* files (there is no r0201 line-up file). Season totals and the top-of-table rows quoted in the article match. No numerical mismatch found in this scope.

Not re-pulled: the other four sampled matches, Champions League and Barça data, player totals, heatmaps, earlier seasons. Those were checked against the saved raw files only. Quotes were checked against sweep.md, not reopened.

## MUST FIX
M1. "Are they actually worse at defending? / Less than the scorelines suggest." Wrong against last season. League xG allowed rose from 0.74 to 1.08 a match (+46%) and shots faced from 8.16 to 11.72; goals conceded rose less, 0.71 to 0.89 (+25%). Best xG gap in the league is a comparison with rivals and does not answer the heading.
Fix: "Yes, compared with last season. They allow 1.08 expected goals a match, up from 0.74. They are still hard to beat by the standards of this league: no team in England has a better gap between the chances it makes and the chances it allows." Also change "a less tidy winter": these are whole-season figures.

M2. "So far the opening up has cost goals at one end without adding any at the other" and "have not yet been paid for it in goals". Cause is asserted, and the attack's rise in chances is left out: xG is up from 1.71 to 1.82 a match.
Fix: "So far they are conceding more and scoring slightly less, although the chances they create have risen a little, from 1.71 expected goals a match to 1.82." (Define expected goals here, its new first use.)

M3. Standfirst: "won England without the ball is trying to win it again with more of it". Arsenal had 56.1% possession in the title season and 58.6% now; they had 59.8% in 2022/23.
Fix: "The La Masia boy who won England with its best defence is trying to win it again by taking more risks".

M4. "With the ball, it is not close." Contradicted two sentences later. In the competition the draft calls fairer, xG is 2.40 v 2.18 and shots 20.2 v 19.2.
Fix: "With the ball, Barça score far more, but in Europe the chances are much closer."

M5. Anfield "was the old Arsenal" v Madrid as the new one. Both are this season, 38 days apart. Arsenal led from the 16th minute in one and trailed from the 2nd in the other, which can explain the height by itself.
Fix: "That looked like last season's Arsenal." After the Madrid sentence add: "The score explains part of it: they led early in one match and trailed early in the other."

M6. Chart 04 title "THE LEFT-BACK PLAYS HIGHER THAN THE MIDFIELDER". Not supported. Mean height is level (Calafiori 49.2, Rice 49.0), Rice has more actions in the opposition half (49.2% v 47.2%) and Calafiori more in his own third (30.4% v 25.7%).
Fix: "THE LEFT-BACK IN THE FINAL THIRD" or "CALAFIORI REACHES THE FINAL THIRD MORE OFTEN".

M7. "It is still where the pain has come from." Fast breaks gave 3 of the 13 goals conceded in the eight matches. Corners also gave 3.
Fix: "Three of the 13 goals they conceded in those matches came that way, one each for Brighton, City and Madrid." Delete the last two sentences of the paragraph.

M8. "The team that scored most did not win the league. In 2023/24 Arsenal scored 91 goals and came second." Reads as if Arsenal were the league's top scorers; City scored 96 and won it.
Fix: "His highest-scoring team did not win the league."

M9. "One thing should be said for the full-backs." The evidence clears Calafiori, not the full-backs. Hincapié and Timber started there and averaged 59.7 and 59.5 up the pitch, level with the team's gold line. "Two of the players most often blamed" rests on one fan-site summary (sweep 38).
Fix: "One thing should be said for Calafiori. He and Bruno Guimarães, both blamed by some for Arsenal's openness, started on the bench and were not on the pitch for any of the four goals."

## SHOULD FIX: analysis
S1. "Mostly the space behind." Two of four goals. The first was a settled move, the fourth a corner. Fix: "The space behind, twice, and a good deal else."
S2. "He had looked at Mbappé ... and decided that his centre-back could manage." and "I read that as an admission." Claims his thinking. Fix: "I read that as a sign the one-on-one was planned, though he did not say so." Delete the next sentence.
S3. "That is the lesson he took from it". No source. Fix: "It would be a natural lesson to take from it".
S4. "it suggests a team that takes time to solve a problem and usually does solve it". 16 goals cannot carry it, and they conceded none from 16 to 30. The lead-in "There is a pattern ... too" also follows Madrid goals at 2, 4, 19 and 45+3. Fix: "In the league the goals have clustered around half-time" and end "Sixteen goals is too few to build a theory on."
S5. "They were well on top against City". xG 1.95 v 1.04, but City had more shots (15 v 13) and Arteta called the game "too hectic" (sweep 39). Fix: "They had the better chances against City and drew 2-2."
S6. Calafiori and "stepping into midfield". 73.8% of his actions are in the left lane, 23.5% in the centre. Fix: add "He does most of it from the left, so he is an extra attacker more than an extra midfielder."
S7. "Much of it comes down the right." No location data for chances, and Tzolis, from the left, is third for key passes (1.83), highlighted in chart 06 and missing from the prose. Fix: "The two most frequent creators play on the right", then add "Christos Tzolis is next from the left with 1.83."
S8. "What they do not do is beat people." They are 11th of 20, which is mid-table. Fix: "They are only mid-table for beating a man."
S9. "Some of that is the price of ambition." Cause not shown. Fix: "Some of that may be the price of ambition."
S10. Substitutions section. Three picked successes; no counter-case. At Brighton changes on 60 and 73 minutes altered nothing. "Against City ... Arsenal drew level" implies cause: Timber, a starter, scored and no assist is recorded. Fix: cut the City sentence or add "It does not always work: Brighton away stayed 3-0." Also cut "gets too little credit" and "when most managers would sit down", neither sourced.
S11. "He also manages people better than his touchline manner suggests." One quote, and Rice's assists do not prove it. Fix: "He has a good line on leadership, too." Move the assists to the chances section.
S12. Offside comparison uses the leagues (65 v 24) after calling Europe fairer. In Europe it is 4.5 v 2.5 a match. Fix: add "In Europe the gap is smaller, 27 to 15." "Mostly a starting position" should read "it looks more like a starting position".
S13. "Ødegaard, Madueke and a fit Saka on one side". Madueke and Saka share a position; Saka replaced Madueke against Lille. Fix: "With Ødegaard and a fit Saka on one side, and Madueke to come on".
S14. Verdict: "A team that wins by one goal and a corner is always one bad bounce from a draw". Eight of this season's 12 league wins are by one goal, so the new side is that team too. Fix: add "This team still wins that way, eight times out of 12, which is why the change is unfinished."
S15. "which is the only time a dressing room will let you". Unsupported. Fix: "which is the easiest time to ask it of a dressing room."
S16. "the two biggest wins, the two heaviest defeats". The 3-0 is tied with Coventry and the Community Shield, and these are their only two defeats. Fix in prose and chart 09 note: "two of the biggest wins, the two defeats".
S17. Xg balance section leaves out that Brighton have the best goal difference, +25 to Arsenal's +15. Fix: one clause.
S18. "could have spent the summer protecting what he had. He signed a contract to June 2030 in October". October is not the summer. Fix: move the contract to a later sentence.

## SHOULD FIX: visuals
V1. Chart 03: the "Lewis-Skelly" label box cuts the top off Rice's marker and sits on the gold line. Move it left of 49. The foot note runs edge to edge (about 10 px margins at 2000 px wide); break it into two lines.
V2. Chart 06: "Timber" and "Hincapié" labels touch. Move Timber left. Saka is grey although the prose calls him the best; highlight him or explain the blue dots, which have no key.
V3. Chart 10, first goal: the "Diomande" label hides the arrowhead of the return pass, "Cucurella" covers another, and Güler's second touch has no name. Move both labels above the line and name the dot. Fourth goal: "Bellingham" runs over the goal line; move it left.
V4. Chart 07 title "THE HEADER HAS GONE MISSING": 12.9% is above three earlier seasons and rests on 4 goals. Fix: "FEWER GOALS WITH THE HEAD".
V5. Chart 01: "Man City (H)" is the Community Shield, a neutral-ground fixture. Label it "(N)".
V6. Charts 05, 06, 08, 11 say "26/27"; the others say "2026/27". Use one.
V7. Chart 02: the 1.61 label touches the line. Nudge it left.
V8. Charts 13 and 14: "Arsenal and Barça per match" then "Arsenal and Barcelona" repeats. Drop the second.

## SHOULD FIX: style
H1. All ten headings are questions and most would fit any coach ("What does the shape look like?", "So is he right to change?"). The rule is factual and specific. Suggestions: "From eighth to champions, defence first", "A 4-2-3-1 with full-backs in the final third", "First for expected assists, 11th for shots", "Four headed goals after 16 last season", "Nineteen errors leading to shots", "More chances allowed, still the best balance in England", "How Madrid scored four in a half", "Lille and the finishers", "Arteta against Flick's Barça", "A change made from the top of the table".
H2. Short single-sentence paragraphs before charts: "There is a pattern to when they concede, too." / "Lille in October was the theory in practice." / "With the ball, it is not close." / "Without the ball the difference is in the trap." Expand or join to neighbours. The last two introduce charts 13 and 14 in the same way.
H3. "Big chances" is never explained. Fix: "57 big chances, the ones a player would be expected to score".
H4. Door image five times: "locked door", "guard the door", "walking through it", "opened the door", "closes the door". Keep two.
H5. "the most pain that I felt as a manager" has no source beside it. It is from the ESPN page linked in the next paragraph; link it here.

## Passed
Body 2,514 words, without headings, standfirst, captions and alt text. No em-dashes, lists, banned phrases, chart walk-throughs or "Sofascore" in draft.md. "X, not Y" is not overused. Spelling and accents clean. All 14 charts: credit line exact, small dark grey "Data: Sofascore" bottom left, name absent from titles, subtitles and legends, matches and dates correct, pitch sides correct.
