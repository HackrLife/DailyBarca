# Check A (data), round 2: Real Zaragoza 0-3 FC Barcelona, event 17625402

Checker A, round 2. Full re-run on review/draft.md, not only the lines that changed. I recomputed every value in my own Python from raw/review/*.json, plus raw/teams-standings-lastMatches.json for Zaragoza's division. I did not use chart-data/ or the writer's src comments as evidence. I opened all 17 PNGs referenced in the draft (charts/01..17) and checked each printed number against raw.

Conventions: Barça = away. Incident and shotmap frame: x = distance from the opponent's goal line (1 unit = 1.05 m); y in 0.68 m units, with the goal centre at y = 50. High y = the attacking side's RIGHT. Olmo's "right touchline" is y96.1; Cancelo's crosses come from y16.2, y19 and y5.8 on the left. averagePositions: low averageY = right.

**Items checked: 108. PASS: 104. FAIL: 4.**

Note: draft.md was edited on disk (23:56 UTC) while this check was running. Every changed line was re-checked against raw (section K). The edit removed the "three scorers" sentence, so that error is closed. The four errors below are in the current file.

## A. Round-1 fixes (check-a.md E1-E19, check-b.md E1-E28)
1. All 19 check-a errors: PASS. None of the flagged wording remains. "four days", "goalkeeper's", "deepest outfield players", "compact in its own half", "edge of the box", "sat deep", "all three big chances", "about two metres", "best-rated player at", "division below", "stopped crossing altogether", "Without Cancelo", "nearly all" and "all close to" all return 0 matches. The re-rendered charts 05, 07 and 09 carry the corrected subtitles and footers.
2. All 28 check-b errors: PASS. The fixed wording is in place. Chart 09 subtitle now reads "three passes" and its card text reads "about five metres". Chart 04 markers are nudged apart: Bernal 22 no longer sits on the Jesus label, and Koundé 23 no longer sits on the Goren label. The heading, title "Barça" and closing line are all updated.
3. The chart 04 alt text supplied as check-a E5 in round 1 is still inexact; see item 48. The "three scorers" sentence introduced by check-b E11 has since been deleted (item 80).

## B. Identity and frontmatter (details.json, team-2817-next-last-standings.json, teams-standings-lastMatches.json)
4. Event 17625402, Real Zaragoza (home, 2815) v FC Barcelona (away, 2817), 0-3, half-time 0-3: PASS.
5. 15 Dec 2026, 20:00Z, Copa del Rey 26/27, Round of 32, Estadio Ibercaja: PASS.
6. Referee Alejandro Quintero (raw: Alejandro Quintero Gonzalez); managers Ibai Gómez and Flick: PASS.
7. Formations 4-4-2 (home) and 4-3-3 (away): PASS.
8. Title, H1, standfirst, meta_title and meta_description: three goals, all headers, all assisted by Cancelo, last one at 42'; straight red at 66'; round of 32: PASS.
9. Zaragoza are in Primera Federación ("third-tier", "two divisions below"): PASS.
10. Málaga 0-6 Barça (16462535) was played 12 Dec, three days earlier: PASS.
11. Next match Barça v Real Sociedad (16462559), LaLiga, home, Sat 19 Dec 2026 20:00Z: PASS. "Tuesday" = 15 Dec and "Friday" = 18 Dec: PASS.
12. Lamine Yamal and Roony Bardghji listed in lineups away missingPlayers with injuries: PASS.

## C. Goals, cards, subs (incidents.json, shotmap.json)
13. Goal 1, 7', Jesus header, assist Cancelo, 0-1: PASS.
14. Goal 1 sequence: Fariñas, Adeyemi (y88, right), Gavi, Bernal, then Cancelo (y5.8, left). Cross, then Jesus. Six players; the switch takes three passes: PASS.
15. Goal 1 cross from x7.0 = 7.35 m short of the byline ("about seven metres"): PASS.
16. Goal 1 header from (1.7, 56.9) = 5.02 m from goal centre, inside the six-yard box: PASS.
17. Goal 1 goalMouthLocation low-right, matching "right-hand side of the goal": PASS.
18. Goal 2, 12', Adeyemi header, assist Cancelo, 0-2, "five minutes later": PASS.
19. Goal 2 sequence: Olmo (21.5, 96.1) on the right touchline, then Adeyemi, Bernal, Gavi, then Cancelo's cross from the left (y19): PASS.
20. Goal 2 header from (6.5, 50) = 6.83 m ("about seven"): PASS.
21. Goal 3, 42', Jesus header, situation set-piece, assist Cancelo, 0-3, "thirty minutes after that": PASS.
22. Goal 3 delivery from (26.1, 81.2): right side, 27.4 m from the byline. Header from (7.5, 47.2) = 8.10 m. low-left: PASS.
23. Red card, Cancelo 66', incidentClass red (no earlier yellow), reason "Argument": PASS.
24. Barça subs: 46' Goren for Olmo, 46' Gordon for Adeyemi, 74' G. Martín for Gavi, 82' Campos for Fariñas, 83' Fermín for Balde: PASS.
25. Zaragoza subs: 46' Monzón and Vadillo, 60' Rubén Díez and Espiau, 76' Jardí: PASS.
26. "Three goals in the first 42 minutes, none in the last 48", "ten men from the 66th", "with Cancelo for 21 minutes" after the break: PASS.
27. Goren born 10 Mar 2009, so 17 years old: PASS.
28. Rubén Díez "on just after the hour": the sub time is 60 (Sofascore minute 60 = 59:00-59:59). **FAIL** (E1).

## D. Team statistics (statistics.json)
29. Possession 66-34 (1st half 73-27, 2nd 58-42): PASS.
30. Big chances 3-1. Barça 3-0 in the 1st half, 0 in the 2nd, 3 scored. Zaragoza missed 1 in the 2nd: PASS.
31. Shots 9-14 (6-4, 3-10). On target 6-3 (5-1, 1-2). Outside the box 2-8. Barça inside the box 7: PASS.
32. Passes 667-333 (375-139, 292-194). Accuracy 622/667 = 93.3% and 272/333 = 81.7%: PASS.
33. Final-third entries 87-44 (57-10, 30-34). "Nearly twice" and "more than tripled" hold: PASS.
34. Corners 5-7, offsides 8-1, interceptions 3-10, tackles 10-8: PASS.
35. Clearances 27-21. Barça 7 then 20. Zaragoza 16 then 5: PASS.
36. Crosses: Barça 16 then 2 (accurate 5 of 18). Zaragoza 6 then 17: PASS.
37. Aerial duels: Zaragoza won 5 of 8: PASS.
38. Joan García 3 saves: PASS.
39. Radar: Zaragoza lead only interceptions and total shots ("won two axes"): PASS.

## E. Player statistics (lineups.json, bestPlayers.json)
40. Cancelo: 66 min, 8.5, 3 assists, 3 big chances created, 4 key passes, 5 of 10 crosses accurate, 4 recoveries, 38 opp-half passes, 65 touches, 0 shots, 4 offsides: PASS.
41. Pizza pool: 14 rated outfield players. Percentiles: 96 x5, recoveries 86 (11 below, 2 equal), rating 89, opp-half passes 61, touches 54: PASS.
42. Six team-mates with more touches (113, 99, 85, 85, 79, 76). Five with more opp-half passes (70, 56, 46, 44, 43). 8.5 second-highest on the pitch, behind Jesus 8.8: PASS.
43. Key passes: 9 in total. Cancelo 4; Bernal, Adeyemi, Gavi, Jesus and Fermín 1 each. Fermín played 7 min. Crosses: Cancelo 10, Fariñas 4, Balde 2, Bernal 1, Adeyemi 1; only Cancelo's were accurate: PASS.
44. Jesus 3 shots, all on target, 2 goals. Gordon 3 shots (57', 87', 90+2'), 45 min. Saidu 4 shots (most on the pitch), 8 duels won. Monzón 2 shots. Cuenca 2 key passes: PASS.
45. Ratings order: Jesus 8.8, Cancelo 8.5, E. García 8.2, Koundé 8.0, Fariñas 7.9 (Zaragoza max 7.0). Monzón and Rubén Díez both 7.0 and best for Zaragoza: PASS.
46. Eric García: 8 clearances (most for Barça), 85/86 passes, possession lost 2. Koundé: 72/73, lost 1. Fariñas: 92/94, 113 touches (most on the pitch), duels 4-0, 5 recoveries, 82 min. Bernal and Gavi: 3 duels won of 10; Bernal lost possession 12 times. Olmo: duels 5-0. Goren: 20/21. Iranzo: 10 clearances: PASS.

## F. Positions, heatmaps, momentum, shots
47. Average positions: Cancelo x68.9 y81.8; Balde 57.8/86.8; Gavi 58.7/71.1; Fariñas 53.4/17.3; Bernal 53.5/54.2; Adeyemi 72.8/12.5. Koundé 41.9 and E. García 40.6 are the deepest outfield starters: PASS.
48. Chart 04 alt "Zaragoza's back four and Ademo in their own half, the rest of their starters around the halfway line": starter Tobajas is at x42.1, clearly in his own half (plotted beside Pereira), and Sans is at x64.1. **FAIL** (E3).
49. Heatmap share with x > 50: Barça 567/879 = 64.5% ("about 65"), Zaragoza 267/549 = 48.6% ("about 49"). Barça's heaviest zones are the flanks at x 60-80 (85 and 94 points against 18 in the centre): PASS.
50. Momentum: Barça better in 37 of the 46 first-half points. Minutes 63-87: 25 of 25 Zaragoza. Zaragoza peak 86 at 65'. Barça next better at 88'. Barça peaks -100 at 7' and -92 at 42': PASS.
51. Zaragoza: 14 shots, 8 from outside the box, 3 on target. 10 after half-time, 8 from 66' onwards. One big chance, missed, in the 2nd half: PASS.
52. Barça: 7 of 9 shots inside the box. 4 headers (Jesus x2, Adeyemi, E. García 38'): PASS.

## G. Chart PNGs (every printed number)
53. 01 pizza: 3, 3, 4, 5, 10, 4, 8.5, 38, 65; "14 rated outfield players"; 66 min; colour bands match the percentiles: PASS.
54. 02 creators: all 32 values: PASS.
55. 03 scatter: Saidu (0,4), Gordon (0,3), Jesus (1,3), Monzón (0,2), Adeyemi (1,1), Cuenca (2,0), Cancelo (4,0): PASS.
56. 04 average positions (re-rendered): every marker sits where raw puts it. All 32 shirt numbers match lineups. Subtitle "Cancelo high on the left beside Balde; Fariñas stepped in from right-back": PASS.
57. 05 heatmaps (re-rendered): 879 and 549 points. Subtitle "Zaragoza's touches split almost evenly". Zaragoza's high-right hotspot matches raw x60-80, y0-20 = 42 points: PASS.
58. 06 radar: 6v3, 3v1, 66v34, 9v14, 93.3v81.7, 3v10, 10v8, 87v44. Normalised radii look right: PASS.
59. 07 match statistics (re-rendered): all 22 values. Subtitle "three big chances to one": PASS.
60. 08 timeline: goals 7/12/42, red 66, every substitution: PASS.
61. 09 goal 1 (re-rendered): 0-1, header, assist, "three passes", "seven metres short of the byline", "about five metres", "shot from 5 m". Positions to scale: Cancelo 7.3 m from the byline and 23 m left; Jesus 1.75 m from the line and 4.7 m right. Ball low on the RIGHT: PASS.
62. 10 goal 2: 0-2, Olmo at 22.6 m and 31.3 m right, header from 6.8 m, "7 m", ball low right: PASS.
63. 11 goal 3: 0-3, set piece, 27.4 m from the byline and 21.2 m right, header from 7.9 m, ball low LEFT: PASS.
64. 12 momentum: bars match all 92 graphPoints. Subtitle "Mostly Barça's until the hour; Zaragoza's in every minute from the 63rd to the 87th": PASS.
65. 13 two halves: all 32 cells: PASS.
66. 14 shot map: 9 Barça and 14 Zaragoza markers; 3 goals; 8 Zaragoza and 2 Barça markers outside the box; subtitle: PASS.
67. 15 ratings: 15 ratings, G+A, touches and minutes; Fermín note: PASS.
68. 16 back line: all 50 cells (99, 99, 98, 92, 56 %): PASS.
69. 17 midfield: all 36 cells (91, 97, 96, 95 %): PASS.

## H. Alt text and captions (each block)
70. Alt 01: PASS. Alt 02: PASS. Alt 03: PASS.
71. Alt 04: Barça part PASS; Zaragoza part FAIL (item 48).
72. Alt 05: PASS. Alt 06: PASS. Alt 07: PASS. Alt 08: PASS.
73. Alt 09 "whose cross from close to the byline": the cross came from 7.35 m short of the byline, and the card and prose say "about seven metres short of the byline". **FAIL** (E4).
74. Alt 10: PASS. Alt 11: PASS. Alt 12: PASS. Alt 13: PASS. Alt 14: PASS. Alt 15: PASS. Alt 16: PASS. Alt 17: PASS.
75. All 17 captions ("Real Zaragoza 0-3 Barcelona, Copa del Rey 26/27, round of 32, 15 Dec 2026"): PASS.

## I. Prose claims (line by line, not covered above)
76. l.28-32 opening, l.43-45, l.54, l.63: PASS (items 13-16, 40-44).
77. l.67, l.72 (route "crossed the pitch in three passes" holds for both goals counted from the first right-side receiver): PASS.
78. l.79, l.86, l.91: PASS.
79. l.100, l.107, l.114: PASS.
80. l.121 "None of the three scorers is a target man" (there were two scorers) was in the draft when this check started. It is deleted in the current file, which now ends "... five of eight.": PASS (resolved).
81. l.121 "Zaragoza actually won more aerial duels across the match, five of eight": PASS.
82. l.123: PASS. l.136: PASS. l.145: PASS. l.147: PASS. l.154: PASS.
83. l.165, l.170, l.172, l.179, l.181 (apart from item 28): PASS.
84. l.187, l.189 ("two crosses in 45 minutes"), l.191, l.193: PASS.

## J. Press (sweep.md)
85. Flick "good job as a winger ... crosses very good" (item 4): reported speech matches: PASS.
86. "Reports after the match say Flick first used Cancelo as a winger off the bench at Málaga": sweep item 24's sources are a post-Málaga piece and a pre-match Yahoo piece, not post-match reports. **FAIL** (E2).
87. Referee's report, glasses gesture, both hands at eye level, "as quoted by ESPN" (item 16): PASS.
88. No VAR, "according to Goal" (item 18): PASS.
89. Bernal, "according to Barça Blaugranes" (item 8): PASS.
90. Flick "Me ha pedido disculpas, pero tengo que hablar con él", "as reported by Okdiario", plus the translation (item 1): PASS (verbatim).
91. Ibai Gómez "Estoy muy orgulloso de los chicos", "according to EFE" (item 11, Infobae/EFE), plus the translation: PASS.
92. Copa-only ban, available v Real Sociedad, committee to decide, federation says the draw is Friday (items 21-23, 29): PASS.
93-104. Remaining items: frontmatter date, slug, author and tags (the tag "Real Zaragoza vs Barca" matches the Málaga review's convention); structure label; "blue and white" (playerColor primary ffffff, number 3844c2); "Ten Who Held On" (ten men from 66'); "Goren ... came on for the second half"; "Olmo ... in his 45 minutes"; "Fermín López, in his seven minutes off the bench"; "Joan García, who made three saves"; "Iranzo ... at centre-back" (D, average y 37.2, central); "Saidu ... in midfield" (M); "Lamine Yamal and Bardghji out"; "Real Sociedad come to Barcelona on Saturday": all PASS.

## K. Lines changed during this check (draft.md saved 23:56 UTC)
105. l.30 "Barça lead 3-0": PASS.
106. l.47 "Flick said afterwards, according to FútbolFantasy, ...": PASS (sweep item 4 names FútbolFantasy).
107. l.63 "Jesus was the finisher: three shots, all three on target, two goals" and l.91 "eight times, four of them Cancelo, twice as often as any team-mate" (next highest is Jesus with 2; Fariñas and Gordon 1 each): PASS.
108. l.100 (sentence removed), l.107 "start on one side, switch quickly, cross early", l.121 (last sentence removed), l.145 "Barça all but stopped crossing and Zaragoza started" (2nd-half crosses 2), l.147 rewritten caveat (momentum turned at 63', before the red; big chances 0 in the 2nd half, with Cancelo on until 66'): PASS.

## Could not verify
- Whether Fariñas is "a midfielder by trade". He is listed D in lineups and M in averagePositions; there is no profile in raw/review.
- Every sweep item is SNIPPET. Quotes match sweep.md but could not be checked against the original articles.
- "Flick first used Cancelo as a winger ... at Málaga": no Málaga positions in raw; sweep only.
- goalMouthLocation side convention (shooter's view) is consistent across three checks but not documented in raw.

## Advisory (not counted)
- A1. Caption 01 "against Barcelona's other rated outfield players": the 14-player pool includes Cancelo himself. The alt text ("Barcelona's 14 rated outfield players") is exact; the caption could read "among Barcelona's rated outfield players".
- A2. Chart 12 goal markers float at fixed heights (Adeyemi 12' marker at about 72 over a bar of 14). They are decorative and print no number.

OPEN ERRORS: 4

E1. l.181: "and Rubén Díez, on just after the hour," -> "and Rubén Díez, on the hour," (incidents.json substitution time 60).
E2. l.47: "Reports after the match say Flick first used Cancelo as a winger off the bench at Málaga three days earlier" -> "Reports say Flick first used Cancelo as a winger off the bench at Málaga three days earlier" (the sources for sweep item 24 were published after Málaga or before this match, not after it).
E3. l.69 chart 04 alt: "Zaragoza's back four and Ademo in their own half, the rest of their starters around the halfway line and their substitutes higher" -> "Zaragoza's back four, Ademo and Tobajas in their own half, Pinilla, Cuenca and Saidu just past halfway, Sans and the substitutes higher" (averagePositions home: Tobajas x42.1; Pinilla 50.8, Cuenca 52.5, Saidu 53.0; Sans 64.1; subs 54.7-78.1).
E4. l.104 chart 09 alt: "whose cross from close to the byline is headed in by Jesus" -> "whose cross from about seven metres short of the byline is headed in by Jesus" (incidents.json goal 7' cross x7.0 = 7.35 m; the card and prose both say "about seven metres short of the byline").
