# Check A (data): Real Zaragoza 0-3 FC Barcelona, event 17625402

Checker A, independent of the writer. Every value below was recomputed in my own Python from raw/review/*.json (and raw/teams-standings-lastMatches.json for Zaragoza's division). I did not use chart-data/ or the writer's src comments as evidence. All 17 PNGs referenced in the draft were opened and read.
Conventions used: Barça = away. Incident coordinates: x = units from the opponent goal line (1 unit = 1.05 m), y in 0.68 m units, goal centre at (0,50). In the incidents/shotmap frame high y = Barça's RIGHT (Olmo "right touchline" y96, Fariñas y71, Adeyemi y88-90, Cancelo y6-19 on the left). In averagePositions low averageY = RIGHT (Fariñas 17.3, Adeyemi 12.5; Balde 86.8 left), as briefed.

**Items checked: 112. PASS: 93. FAIL: 19.**

## A. Event identity and frontmatter
1. Event id 17625402, Real Zaragoza (home, 2815) v FC Barcelona (away, 2817): PASS (details.json).
2. Date/time 15 Dec 2026 20:00 UTC (startTimestamp 1797364800): PASS (details.json; team-2817 lastMatches).
3. Copa del Rey 26/27, Round of 32: PASS (details.json season, roundName; lastMatches roundName).
4. Score 0-3, half-time 0-3 (period1 0-3, period2 0-0): PASS (details.json).
5. Venue Estadio Ibercaja: PASS. Referee "Alejandro Quintero" (raw: Alejandro Quintero Gonzalez): PASS.
6. Formations 4-4-2 (home) / 4-3-3 (away): PASS.
7. Title "3-0 ... Copa last 16 ... three Cancelo deliveries, three headers, then a red card": PASS (3 goals, all bodyPart head, assist1 Cancelo; red 66').
8. Standfirst "set up all three goals inside 42 minutes ... sent off in the 66th": PASS.
9. meta_title / meta_description (round of 32, three headers, three Cancelo deliveries, red at 66, half Zaragoza owned): PASS.
10. Next fixture Barça v Real Sociedad, home, LaLiga, Sat 19 Dec 2026 20:00 UTC (id 16462559): PASS (team-2817 nextMatches[0]).
11. Málaga 0-6 Barça was 12 Dec 2026 (16462535) = THREE days before 15 Dec, not four: **FAIL** (see E1).
12. Orian Goren DOB 1236643200 = 10 Mar 2009 -> age 17 on 15 Dec 2026: PASS (incidents.json playerIn).
13. Tuesday = 15 Dec 2026; Friday = 18 Dec (draw); Saturday = 19 Dec: PASS.

## B. Goals, sequences, cards, subs (incidents.json)
14. Goal 1: 7', Gabriel Jesus, header, assist Cancelo, 0-1: PASS.
15. Goal 1 sequence Fariñas pass -> Adeyemi pass -> Gavi pass -> Bernal pass -> Cancelo ball-movement + cross -> Jesus goal: PASS.
16. "Six Barça players touched the ball": PASS (Fariñas, Adeyemi, Gavi, Bernal, Cancelo, Jesus).
17. "the switch ... took three passes" (Adeyemi y88 -> Gavi y63 -> Bernal y34 -> y5.8): PASS. (Chart 09 subtitle says "right side to left side in four passes", counting Fariñas's pass; both defensible, see advisory.)
18. Goal 1 cross from x=7.0 -> 7.35 m short of the byline ("about seven metres"): PASS.
19. Goal 1 header at (1.7, 56.9): 1.78 m from the goal line, 5.02 m from the goal centre. Prose "about two metres" vs chart 09 "shot from 5 m": **FAIL** (inconsistent; see E9).
20. Goal 1 cross lands inside the six-yard box (x1.7 < 5.24; lateral 4.7 m < 9.16 m): PASS.
21. Goal 2: 12', Karim Adeyemi, header, assist Cancelo, 0-2: PASS. "Five minutes later": PASS.
22. Goal 2 sequence Olmo (21.5, 96.1, right touchline) -> Adeyemi -> Bernal -> Gavi -> Cancelo cross (from left, y19) -> Adeyemi: PASS.
23. Goal 2 header from (6.5, 50) = 6.83 m ("about seven metres"; chart "7 m"): PASS.
24. Goal 3: 42', Jesus, header, situation set-piece, assist Cancelo, 0-3: PASS. "Thirty minutes after that": PASS.
25. Goal 3 delivery from (26.1, 81.2) = right side, 27.4 m from the byline ("about 27 metres from the byline"): PASS. Prose "a delivery from about 27 metres out" ambiguous (34.7 m from goal centre): advisory.
26. Goal 3 header from (7.5, 47.2) = 8.10 m ("about eight"; chart "8 m"): PASS.
27. Goal-mouth side, goal 1: goalMouthLocation "low-right"; ball y53.4 in the incidents frame = the shooter's right; chart 09 plots it on the side labelled RIGHT. Alt text "low to the goalkeeper's right" = the opposite: **FAIL** (E2).
28. Goal-mouth side, goal 3: "low-left", ball y45.4 = shooter's left; chart 11 plots it LEFT. Alt "low to the goalkeeper's left": **FAIL** (E3).
29. Red card Cancelo 66', incidentClass red (straight; no prior yellow for Cancelo): PASS.
30. "ten men from the 66th"; "for 24 minutes without an 11th man" (90-66): PASS.
31. Subs Barça: 46 Goren for Olmo, 46 Gordon for Adeyemi, 74 Gerard Martín for Gavi, 82 Campos for Fariñas, 83 Fermín for Balde: PASS.
32. Subs Zaragoza: 46 Monzón for Ademo, 46 Vadillo for Sans, 60 Rubén Díez for Tobajas, 60 Espiau for Pinilla, 76 Jardí for Cuenca: PASS.
33. "Three goals in the first 42 minutes, none in the last 48": PASS.
34. Olmo "the scorer of the second goal"? Draft says "taking off Adeyemi and Dani Olmo, the scorer of the second goal and one of the midfield three" (appositives in order): PASS.

## C. Team statistics (statistics.json)
35. Possession 66-34; 1st 73-27; 2nd 58-42: PASS.
36. Big chances 3-1; 1st 3-0; 2nd 0-1; Barça big chances scored 3; Zaragoza bigChanceMissed 1 (2nd): PASS.
37. Total shots 9-14; 1st 6-4; 2nd 3-10: PASS.
38. Shots on target 6-3; 1st 5-1; 2nd 1-2: PASS.
39. Shots outside box 2-8; Barça inside box 7: PASS.
40. Passes 667-333; 1st 375-139; 2nd 292-194: PASS.
41. Pass accuracy 622/667 = 93.3%; 272/333 = 81.7%: PASS.
42. Final-third entries 87-44; 1st 57-10; 2nd 30-34 ("nearly twice", "more than tripled"): PASS.
43. Corners 5-7; offsides 8-1; interceptions 3-10; tackles 10-8: PASS.
44. Clearances 27-21; Barça 1st 7, 2nd 20; Zaragoza 2nd 5: PASS (numbers). "nearly all of them, 20" = 20/27 = 74%: **FAIL** wording (E15).
45. Crosses (accurateCross totals) Barça 18 (16 / 2), accurate 5; Zaragoza 1st 6, 2nd 17: PASS.
46. "Barça stopped crossing altogether" in the 2nd half: raw shows 2 crosses (1 accurate) in the 2nd half: **FAIL** (E12).
47. Aerial duels Zaragoza 5 of 8: PASS.
48. Goalkeeper saves Barça 3 (Joan García saves 3): PASS.
49. Radar: 8 axes, Zaragoza lead only interceptions and total shots ("won two axes"): PASS.

## D. Player statistics (lineups.json, bestPlayers.json)
50. Cancelo 66 min, rating 8.5, assists 3, big chances created 3, key passes 4, accurate crosses 5 of 10, recoveries 4, opp-half passes 38, touches 65, shots 0, offsides 4: PASS.
51. Pizza pool = 14 rated outfield players (Fermín unrated, GK excluded): PASS.
52. Pizza percentiles (rank = (below + 0.5 x equal)/14): assists/big chances/key passes/acc. crosses/crosses 96.4 -> 96; recoveries 85.7 -> 86; rating 89.3 -> 89; opp-half passes 60.7 -> 61; touches 53.6 -> 54: PASS.
53. "each of those is the highest figure in the side, and in most cases nobody else even registered" (assists, big chances, accurate crosses: nobody else >0): PASS.
54. "Six team-mates had more touches than his 65" (Fariñas 113, E. García 99, Koundé 85, Balde 85, Gavi 79, Bernal 76): PASS.
55. "five completed more passes in Zaragoza's half than his 38" (70, 56, 46, 44, 43): PASS.
56. "His 8.5 rating was the second-highest on the pitch, behind only the man who finished two of his crosses" (Jesus 8.8; Zaragoza max 7.0): PASS.
57. Team key passes 9: Cancelo 4; Bernal, Adeyemi, Gavi, Jesus, Fermín 1 each: PASS. Fermín 7 minutes: PASS.
58. Crosses attempted: Cancelo 10, Fariñas 4, Balde 2, Bernal 1, Adeyemi 1; none accurate except Cancelo: PASS.
59. Jesus 3 shots, 3 on target, 2 goals (both headers), rating 8.8, best on the pitch: PASS.
60. Gordon 3 shots (57', 87', 90+2'), all 2nd half, 0 goals, 45 min: PASS.
61. Saidu 4 shots, most on the pitch, duels won 8: PASS.
62. Monzón 2 shots; Adeyemi 1 shot 1 key pass; Cuenca 2 key passes 0 shots: PASS.
63. Monzón "their best-rated player at 7.0": Rubén Díez is also 7.0 (bestHomeTeamPlayers lists both at 7.0): **FAIL** (E10).
64. Ratings order Jesus 8.8, Cancelo 8.5, E. García 8.2, Koundé 8.0, Fariñas 7.9 (3rd, 4th, 5th on the pitch): PASS.
65. Eric García 8 clearances (most of any Barça player), 85/86 passes, possession lost 2: PASS. Koundé 72/73, lost 1: PASS.
66. Fariñas 92/94, 113 touches (most on the pitch; Zaragoza max 69), duels 4-0, recoveries 5, 82 min: PASS.
67. Bernal + Gavi duels won 3 of 10 (1-4, 2-3); Bernal possession lost 12: PASS.
68. Olmo duels 5-0 in 45 min; Goren 20/21 passes, 45 min: PASS.
69. Iranzo 10 clearances: PASS.
70. "Barça's front line that night was Adeyemi, Jesus and Cancelo" (starters listed F): PASS.
71. "Zaragoza ... in blue and white" (playerColor primary ffffff, number 3844c2): PASS.

## E. Positions, heatmaps, momentum, shot map
72. Avg positions: Cancelo x68.9 y81.8 (high left), Balde x57.8 y86.8 (behind him), Gavi x58.7 y71.1 (inside him), Fariñas x53.4 y17.3, Bernal x53.5 y54.2 ("almost level"), Adeyemi x72.8 y12.5 (right touchline): PASS.
73. Chart 04 alt "Koundé and Eric García the two deepest outfield players": the chart plots substitutes G. Martín (x27.5) and Campos (x23.1) deeper: **FAIL** (E4).
74. Chart 04 alt "Zaragoza's 4-4-2 compact in its own half": Sans 64.1, Saidu 53.0, Cuenca 52.5, Pinilla 50.8 (starters) and all five subs (50.6-78.1) are at or past halfway: **FAIL** (E5).
75. Heatmap shares (x>50): Barça 567/879 = 64.5% ("about 65"), Zaragoza 267/549 = 48.6% ("about 49"): PASS. Point counts on chart 05 (879, 549): PASS.
76. Barça heaviest zones the two wings (opp-half y bands 0-20: 139, 80-100: 157 vs centre 54): PASS.
77. Chart 05 alt "heaviest on the two flanks and around the edge of the box": hotspots sit between halfway and the final third; x 80-100 holds only 73 of 879 points and is dim on the chart: **FAIL** (E6).
78. Chart 05 printed subtitle "Zaragoza's touches sat deep": 48.6% of Zaragoza's points are in Barça's half, and the chart shows a hotspot high on the right: **FAIL** (E7).
79. Momentum: 46 first-half points (incl. 45.5), Barça 37: PASS.
80. Minutes 63-87: 25 points, all Zaragoza: PASS. Peak Zaragoza 86 at 65': PASS. Barça peaks -100 at 7', -92 at 42': PASS.
81. Zaragoza shots after HT 10; from 66' onward 8 (67, 68, 76, 78, 83, 84, 90+1, 90+3): PASS.
82. Barça headers 4 (Jesus x2, Adeyemi, Eric García 38'): PASS.
83. Chart 14 alt "Barcelona's nine shots all close to Zaragoza's goal": two (Gordon 57' and 90+2') were from 19-21 m, outside the box, plotted outside it: **FAIL** (E16). "three goals ... inside or just outside the six-yard box" (1.8 m, 6.8 m, 7.9 m): PASS.

## F. Chart PNGs (printed numbers)
84. 01 pizza: 3, 3, 4, 5, 10, 4, 8.5, 38, 65; "14 rated outfield players"; 66 minutes; colour bands consistent with percentiles: PASS.
85. 02 creators: all 32 bar values: PASS.
86. 03 scatter: Saidu (0,4), Gordon (0,3), Jesus (1,3), Monzón (0,2), Adeyemi (1,1), Cuenca (2,0), Cancelo (4,0): PASS.
87. 04 average positions: plotting matches raw orientation; subtitle "Cancelo high on the left beside Balde; Fariñas stepped in from right-back": PASS.
88. 05 heatmaps: counts PASS; subtitle FAIL (item 78).
89. 06 radar: 6v3, 3v1, 66v34, 9v14, 93.3v81.7, 3v10, 10v8, 87v44: PASS.
90. 07 match stats: all 22 values PASS. Subtitle "Barça made all three big chances": there were four big chances in the match (Zaragoza 1): **FAIL** (E8).
91. 08 timeline: goals 7/12/42, red 66, subs as raw: PASS.
92. 09 goal 1: sequence, 0-1, header, assist: PASS; "shot from 5 m" vs card text "about two metres": FAIL (item 19).
93. 10 goal 2: sequence, 0-2, "7 m", goal side: PASS.
94. 11 goal 3: set piece from right, 27 m from byline, 8 m, 0-3, ball LEFT: PASS.
95. 12 momentum: subtitle and markers: PASS.
96. 13 two halves: all 32 cells PASS.
97. 14 shot map: 9 Barça / 14 Zaragoza markers, 3 goals, 8 Zaragoza outside the box: PASS.
98. 15 ratings: 15 ratings, G+A, touches, minutes; Fermín note: PASS.
99. 16 back line: all 50 cells (pass % 98.8->99, 98.6->99, 97.9->98, 92.3->92, 55.6->56): PASS.
100. 17 midfield: all 36 cells (90.6->91, 96.7->97, 96.4->96, 95.2->95): PASS.
101. Captions on all 17 blocks ("Real Zaragoza 0-3 Barcelona, Copa del Rey 26/27, round of 32, 15 Dec 2026"): PASS.

## G. Press material vs sweep.md
102. "Flick first used Cancelo as a winger off the bench at Málaga": PASS on substance (item 24); "four days earlier" FAIL (item 11).
103. Absences Lamine Yamal, Bardghji (lineups missingPlayers; sweep 24/25): PASS.
104. Flick "good job as a winger ... crosses very good" (item 4, reported speech): PASS.
105. Referee's report, glasses gesture, "as quoted by ESPN" (item 16): PASS.
106. No VAR, "according to Goal" (item 18): PASS.
107. Bernal quote (item 8): wording PASS; no outlet named and the sweep flags a misattribution risk: **FAIL** attribution (E18).
108. Flick "Me ha pedido disculpas, pero tengo que hablar con él" + translation (item 1): wording PASS; outlet (Okdiario) not named: **FAIL** attribution (E17).
109. Ibai Gómez "Estoy muy orgulloso de los chicos" (item 11): wording PASS; outlet (Infobae/EFE) not named: **FAIL** attribution (E19).
110. Suspension: Copa-only, available v Real Sociedad, committee to decide, draw Friday ("Reports say"): PASS (items 21-23, 29).
111. "a top-flight side away at a team from the division below": Zaragoza are in Primera Federación (third tier) per raw/teams-standings-lastMatches.json: **FAIL** (E11).
112. Causal/time framing of the second half (items 13/14 below): second-half figures include 21 minutes with Cancelo on; Barça's big chances stopped at half-time, 21 minutes before he left: **FAIL** (E13, E14).

## Could not verify
- Whether Fariñas is "a midfielder by trade" (incidents position "M", lineups position "D"; no profile data in raw/review). Plausible, not provable.
- The sweep items are all SNIPPET; the quotes match sweep.md but could not be checked against the original articles.
- "Flick first used Cancelo as a winger off the bench at Málaga": no Málaga lineup/positions in raw, sweep only.
- The goalkeeper-side reading in E2/E3 depends on goalMouthLocation being from the shooter's view. Three independent checks agree (incident goalShot y vs. the frame set by the wingers' y, the chart's own LEFT/RIGHT labels, all three goals consistent), but Sofascore does not document it in the raw files. The safe fix removes the keeper's perspective.
- Visual claims "Zaragoza defended deep" and "a side that defended deep" are opinion; heatmap data (48.6% in Barça's half) leans against them.

## Advisory (not counted)
- A1. "a delivery from about 27 metres out" -> "a delivery from about 27 metres from the byline" (the delivery was 34.7 m from goal centre).
- A2. Chart 09 subtitle "in four passes" vs prose "the switch ... took three passes". Both are right (four with Fariñas's pass), but readers may see a clash. Suggest chart subtitle "Right side to left side, Cancelo's cross, Jesus's head".
- A3. Title uses "Barca", body uses "Barça". House style.

OPEN ERRORS: 19

E1. "Reports after the match say Flick first used Cancelo as a winger off the bench at Málaga four days earlier" -> "Reports say Flick first used Cancelo as a winger off the bench at Málaga three days earlier" (Málaga match 12 Dec 2026, team-2817 lastMatches 16462535).
E2. Chart 09 alt: "headed in by Jesus from about two metres, low to the goalkeeper's right" -> "headed in by Jesus from about two metres off the goal line, low into the right side of the goal as he looked at it" (or simply "low to the goalkeeper's left").
E3. Chart 11 alt: "Jesus heads in from about eight metres, low to the goalkeeper's left" -> "Jesus heads in from about eight metres, low into the left side of the goal as he looked at it" (or "low to the goalkeeper's right").
E4. Chart 04 alt: "Koundé and Eric García the two deepest outfield players" -> "Koundé and Eric García the two deepest outfield starters".
E5. Chart 04 alt: "Zaragoza's 4-4-2 compact in its own half" -> "Zaragoza's back four and Ademo in their own half, the rest of their starters around the halfway line and their substitutes higher".
E6. Chart 05 alt: "heaviest on the two flanks and around the edge of the box" -> "heaviest on the two flanks between the halfway line and the final third".
E7. Chart 05 printed subtitle: "Barça camped in Zaragoza's half; Zaragoza's touches sat deep" -> "Barça camped in Zaragoza's half; Zaragoza's touches split almost evenly" (re-render). Also chart 05 alt "Zaragoza's touches spread through their own half with less presence high up the pitch" -> "Zaragoza's touches split almost evenly between the two halves".
E8. Chart 07 printed subtitle: "Zaragoza shot more; Barça made all three big chances" -> "Zaragoza shot more; Barça made three big chances to one" (re-render).
E9. Chart 09 printed footer "shot from 5 m" contradicts the card text and prose "about two metres" (1.78 m from the goal line, 5.02 m from goal centre). Change footer to "header 1.8 m from the goal line" (re-render); or keep the footer and change prose "Gabriel Jesus heads it in from about two metres" / "Jesus met it about two metres out" -> "...about two metres off the goal line".
E10. "Diego Monzón, on at half-time, was their best-rated player at 7.0" -> "Diego Monzón, on at half-time, and Rubén Díez, on just after the hour, were their best-rated players at 7.0".
E11. "the pattern is familiar for a top-flight side away at a team from the division below" -> "the pattern is familiar for a top-flight side away at a team two divisions below".
E12. "Barça stopped crossing altogether, and Zaragoza started." -> "Barça all but stopped crossing, two in the half, and Zaragoza started." (2nd-half Barça crosses = 2, statistics.json 2ND accurateCross away 1/2)
E13. "Without Cancelo, and for 24 minutes without an 11th man, Barça stopped crossing altogether" -> "With Cancelo gone after 66 minutes, and for 24 minutes without an 11th man, Barça all but stopped crossing" (combine with E12); and "Without the player who made every big chance, there were no more." -> "The big chances had already dried up at half-time, with Cancelo still on the pitch; once he went, there was no way back to them."
E14. "once he was gone the crossing stopped and the big chances stopped with it" -> "after half-time the big chances stopped, and once he was gone the crossing all but stopped too".
E15. "nearly all of them, 20, came after half-time" -> "most of them, 20, came after half-time".
E16. Chart 14 alt: "Barcelona's nine shots all close to Zaragoza's goal" -> "seven of Barcelona's nine shots inside Zaragoza's box".
E17. "Flick did not hide behind it. \"Me ha pedido disculpas, pero tengo que hablar con él,\" he said." -> "Flick did not hide behind it. \"Me ha pedido disculpas, pero tengo que hablar con él,\" he said, as reported by Okdiario."
E18. "Marc Bernal said afterwards that he had not seen it himself..." -> "Marc Bernal said afterwards, according to Barça Blaugranes, that he had not seen it himself..."
E19. "\"Estoy muy orgulloso de los chicos,\" he said afterwards" -> "\"Estoy muy orgulloso de los chicos,\" he said afterwards, according to EFE"
