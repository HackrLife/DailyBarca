# Check B, round 2: analysis, visuals, structure, style
Real Zaragoza 0-3 FC Barcelona, Copa del Rey 26/27 R32, event 17625402. Checked 2026-12-15 against review/draft.md (r2), draft-r1.md, check-b.md, check-a.md, charts 01-18 (all opened), raw/review/*.json, sweep.md, matches/STRUCTURES.csv. No re-pull (run Vy9KfhaRUNbHK8gsW already diffed identical). Draft not edited, nothing committed.

## A. Round 1 fixes (check-b E1-E28, check-a E1-E19)
1. B-E1 / A-E1 Málaga "three days earlier", "with Lamine Yamal and Roony Bardghji injured": PASS.
2. B-E2 / A-E11 "two divisions below": PASS.
3. B-E3 "Cancelo was all creation": PASS.
4. B-E4 / A-E15 "Two other numbers matter", "20 of them came after half-time": PASS.
5. B-E5 / A-E12 / A-E13 crossing sentence: PASS on facts; the merge leaves "two" said twice in one paragraph (new item R2).
6. B-E6 / B-E7 caveat paragraph: PASS on facts; the rewrite leaves a "But" with nothing to contrast and an incomplete idiom (new item R3).
7. B-E8 "Barça did not have the better of a minute again until the 88th": PASS (momentum 88' positive).
8. B-E9 / A-E14 closing dependency lines: PASS.
9. B-E10 first two goals "ball started on the right, crossed the pitch in three passes": PASS.
10. B-E11 target-man line: FAIL. The new sentence duplicates the one two sentences earlier (new item R1).
11. B-E12 "The second half stayed at 0-3 with those two in front of Joan García": PASS.
12. B-E13 / A-E9 goal 1 "about five metres" in opening, goal paragraph, alt text and chart 09 card: PASS (card, footer "shot from 5 m" and prose agree).
13. B-E14 / A-E2 / A-E3 goal-mouth sides in 09 and 11 alt text: PASS (match the RIGHT/LEFT plotted).
14. B-E15 chart 09 subtitle "three passes": PASS.
15. B-E16 / A-E8 chart 07 subtitle "three big chances to one": PASS.
16. B-E17 / A-E7 chart 05 subtitle and alt "split almost evenly": PASS.
17. B-E18 chart 04 label collisions: PASS ("Jesus" now above the 9 marker, "Goren" to the right of 32; no overlaps left).
18. B-E19 chart 04 alt "Fariñas inside and behind him": PASS.
19. B-E20 / A-E16 chart 14 alt "seven of Barcelona's nine shots inside Zaragoza's box": PASS (counted on PNG: 7 in box, 2 outside).
20. B-E21 half-time subs sentence order: PASS.
21. B-E22 chart 14 lead-in no longer a question: PASS.
22. B-E23 heading "Fariñas's 113 Touches and the Ten Who Held On": PASS.
23. B-E24 "Barça" in title and H1: PASS.
24. B-E25 "the federation says the round-of-16 draw is on Friday": PASS.
25. B-E26 opening no longer pins average positions to the first seven minutes: PASS.
26. B-E27 "Cancelo made every goal that got them there": PASS.
27. B-E28 "against a third-tier side": PASS.
28. A-E4 / A-E5 / A-E6 chart 04 and 05 alt text: PASS.
29. A-E10 Monzón and Rubén Díez both 7.0: PASS.
30. A-E17 / A-E18 / A-E19 Okdiario, Barça Blaugranes, EFE attributions: PASS.

## B. Analysis (full re-read)
31. Pizza, creators, scatter paragraphs: numbers PASS. Scatter paragraph mixes tense, "Jesus is the finisher" among past-tense sentences: FAIL (R8).
32. Flick "good job as a winger ... crosses very good": snippet-only (sweep item 4, FútbolFantasy) and the only press quote left without an outlet now that the others carry one: FAIL (R4).
33. Positions, heatmap, radar numbers: PASS. "a side that wanted to cross the ball" reads intent from touch share; advisory only.
34. "Barça were caught offside eight times, four of them Cancelo, which is what happens when a full-back plays on the last defender's shoulder all night": the numbers PASS (Cancelo 4, next Jesus 2), but "on the last defender's shoulder all night" is scene detail the data does not show (his average x is 69): FAIL (R6).
35. "With the tie at 0-3 that looks like management of minutes rather than a tactical correction": guesses at why Flick made the changes, the same class as round-1 E7: FAIL (R7).
36. Goal 1 "cross before the defence has reset": Zaragoza's defensive shape is not in the data, the same class as round-1 E10: FAIL (R5).
37. Goal 2 "is what this shape is for": interpretive, kept as advisory.
38. Goal 3 paragraph numbers (27 m, 8 m, aerial duels 5 of 8): PASS. Duplicate sentence: FAIL (R1).
39. xG paragraph: no model value implied; "three big chances, all in the first half, scored all three": PASS (bigChanceScored 3).
40. Red card, VAR, Bernal, Flick and Ibai Gómez press lines all hedged and attributed: PASS.
41. Momentum paragraph (37 of 46, 25 of 25, peak 65', 88'): PASS.
42. Two-halves paragraph numbers: PASS. Redundant "two in the half": FAIL (R2).
43. Caveat paragraph logic: FAIL (R3).
44. Shot paragraph (8 of 14 outside, 3 on target, 10 after HT, 8 from 66', 1 big chance missed, 3 saves, 7 of 9 inside, 4 headers): PASS.
45. Ratings, back line, Fariñas, midfield, Zaragoza paragraphs: PASS. "A midfielder by trade" is supported by the player's listed position "M" in incidents.json; advisory.
46. Closing section (suspension hedged as "Reports say", draw attributed, fixture 19 Dec from data): PASS.

## C. Visuals (01-18 opened)
47. 01 pizza: values, bands, alt PASS.
48. 02 creators: 32 values match alt and prose: PASS.
49. 03 scatter: labels readable, alt matches: PASS.
50. 04 average positions: no overlaps, alt matches: PASS.
51. 05 heatmaps: subtitle and alt consistent with 65% / 49%: PASS.
52. 06 radar: 8 axes, labels clear, alt matches: PASS.
53. 07 match statistics: subtitle corrected, 22 values match alt: PASS.
54. 08 timeline: goals, red at 66, subs rail match alt: PASS.
55. 09 goal 1: subtitle, card text, "shot from 5 m", ball RIGHT: PASS. Cosmetic, not counted: the "shot from N m" footer on 09, 10 and 11 sits on the bottom pitch line.
56. 10 goal 2: PASS.
57. 11 goal 3: PASS (incidents eventType "cross" for Cancelo, so "All three came from Cancelo's crosses" on card 09 holds).
58. 12 momentum: PASS. Cosmetic, carried from round 1, not counted: the Adeyemi 12' marker floats above a small bar.
59. 13 two halves: 32 cells match prose; alt omits Zaragoza's first-half big chances, crosses and clearances but says nothing wrong: PASS.
60. 14 shot map: 9 v 14 markers, 8 Zaragoza outside the box, goals at or just outside the six-yard box: PASS.
61. 15 ratings, 16 back line, 17 midfield: every alt value checked against the PNG: PASS.
62. 18 score card (not in body): PASS.
63. Credit "Dev Das · BarcaFutbol · @HackrLife" and small dark-grey "Data: Sofascore" on all 18; Sofascore in no title, subtitle or legend: PASS.

## D. Dev's rules, structure, style
64. Sofascore never named in title, standfirst, meta, headings, body, captions or alt text: PASS.
65. No chart walkthroughs: PASS.
66. Headings match-specific (all six): PASS.
67. No em-dashes or en-dashes: PASS.
68. No bullet lists in body: PASS.
69. Structure ONE PLAYER'S EVENING followed (Cancelo close-up, pizza first, team built around him, goals, the red, close back on the left touchline with prescription), matching the STRUCTURES.csv row: PASS.
70. Rotation: differs from the previous five (LEDGER, MOMENT, QUESTION, CALLBACK, UNSUNG); first chart differs from Málaga's xG card: PASS. Housekeeping only: the first two data rows of STRUCTURES.csv appear twice.
71. Chart lead-ins: questions at 02, 05 and 13 only, never consecutive; 09/10/11 each introduced differently: PASS.
72. Spelling: PASS. Advisory: tag "Real Zaragoza vs Barca" keeps the unaccented form (left alone in case it matches an existing site tag); "Barça are 0-3 up" reads oddly from Barça's side.
73. No invented scene detail: FAIL only for R6 (above); opening scene otherwise matches incidents and positions.

**73 items checked: 63 PASS, 10 FAIL lines, folded into 8 errors.**

## OPEN ERRORS: 8

R1. Goal 3 paragraph, duplicate introduced by the round-1 E11 fix. Delete the last sentence: "Zaragoza actually won more aerial duels across the match, five of eight. None of the three scorers is a target man, and all three goals came from Cancelo's delivery." -> "Zaragoza actually won more aerial duels across the match, five of eight."

R2. Two-halves paragraph, "two" said twice after the merged fix: "Barça all but stopped crossing, two in the half, and Zaragoza started." -> "Barça all but stopped crossing and Zaragoza started."

R3. Caveat paragraph, the "But" no longer contrasts with anything and "take their foot off" is an incomplete idiom: "The usual caveat applies. At 0-3 at half-time, Barça were always likely to take their foot off, and Real Sociedad come to Barcelona on Saturday. The second half is partly a team managing a lead. But the momentum started turning before the red, and the big chances had already stopped at half-time, while Cancelo was still on the pitch." -> "The usual caveat applies. At 0-3 at half-time, Barça had little reason to push, and Real Sociedad come to Barcelona on Saturday. The second half is partly a team managing a lead, and the red card does not explain all of it either: the momentum started turning before it, and the big chances had already stopped at half-time, while Cancelo was still on the pitch."

R4. Unattributed snippet quote (sweep item 4): "Flick said afterwards that Cancelo had done a good job as a winger" -> "Flick said afterwards, according to FútbolFantasy, that Cancelo had done a good job as a winger"

R5. Goal 1, Zaragoza's defensive shape not in the data: "It is a goal you can coach: overload one side, switch quickly, cross before the defence has reset." -> "It is a goal you can coach: start on one side, switch quickly, cross early."

R6. Offsides, invented scene detail: "Barça were caught offside eight times, four of them Cancelo, which is what happens when a full-back plays on the last defender's shoulder all night." -> "Barça were caught offside eight times, four of them Cancelo, twice as often as any team-mate." (lineups: Cancelo 4, Jesus 2, Fariñas 1, Gordon 1)

R7. Motive guess on the half-time changes: "Flick made his first changes at half-time, taking off Adeyemi, the scorer of the second goal, and Dani Olmo, one of the midfield three, for Gordon and Orian Goren. With the tie at 0-3 that looks like management of minutes rather than a tactical correction." -> "Flick made his first changes at half-time, taking off Adeyemi, the scorer of the second goal, and Dani Olmo, one of the midfield three, for Gordon and Orian Goren."

R8. Tense: "Jesus is the finisher, three shots, all three on target, two goals." -> "Jesus was the finisher: three shots, all three on target, two goals."
