# Check A (data), round 3: Real Zaragoza 0-3 FC Barcelona, event 17625402

Checker A, round 3. This is a full re-run on review/draft.md (saved 23:58:03 UTC), not only the lines that changed. I recomputed every value in fresh Python from raw/review/*.json, plus raw/teams-standings-lastMatches.json for Zaragoza's division. I did not use chart-data/ or the writer's src comments as evidence. The press lines were checked against review/sweep.md.

Conventions are the same as in rounds 1 and 2:
- Barça = away.
- Incidents and shotmap: x is the distance from the opponent's goal line (1 unit = 1.05 m). y is in 0.68 m units, goal centre y50, and high y is the attacking side's RIGHT.
- averagePositions: low averageY is the right flank.
- Momentum: positive values are Zaragoza.

The chart PNGs 01-17 were last written at 23:52 UTC, before round 2 was finished (23:57), and have not been re-rendered since. I reuse my round 2 PNG verification. I spot-opened 04 and 09 against the new alt text (item 9).

**Items checked: 112. PASS: 112. FAIL: 0.**

## A. Round 2 fixes (diff draft-r2.md -> draft.md)
1. A-E1, l.181 "Rubén Díez, on the hour": the substitution time is 60. PASS.
2. A-E2, l.47 "Reports say Flick first used Cancelo as a winger off the bench at Málaga three days earlier": the "after the match" wording is gone and this matches sweep item 24. Málaga was 12 Dec (Saturday), three days before Tuesday 15 Dec. PASS.
3. A-E3, l.69 chart 04 alt, Zaragoza part: back four (Iranzo x33.3, González 38.2, Pereira 41.0, Gabilondo 44.0), Ademo 28.4 and Tobajas 42.1 are all in their own half. Pinilla 50.8, Cuenca 52.5 and Saidu 53.0 are just past halfway. Sans is at 64.1 and the subs at 54.7-78.1. PASS.
4. A-E4, l.104 chart 09 alt "cross from about seven metres short of the byline": the cross is at x7.0, which is 7.35 m. PASS.
5. B-R1, l.121: the duplicate sentence is deleted and the paragraph ends "... five of eight." PASS.
6. B-R2, l.145 "Barça all but stopped crossing and Zaragoza started": second-half crosses are 2. PASS.
7. B-R3, l.147, the rewritten caveat:
   - Zaragoza's momentum run starts at 63', before the red at 66'.
   - Barça had 0 big chances in the 2nd half, while Cancelo was on until 66'.
   - Barça v Real Sociedad is at home on Saturday 19 Dec.

   PASS.
8. B-R4, B-R5, B-R6, B-R7 and B-R8:
   - FútbolFantasy is named for the Flick quote (sweep item 4). PASS.
   - "start on one side, switch quickly, cross early". PASS.
   - "twice as often as any team-mate": Cancelo has 4 offsides, the next-highest is Jesus with 2. PASS.
   - The motive sentence after the half-time subs is deleted. PASS.
   - "Jesus was the finisher: three shots, all three on target, two goals". PASS.
9. Spot-open of charts 04 and 09:
   - 04: Pereira 3, Tobajas 31, D. González 21, Iranzo 14, Gabilondo 2 and Ademo 6 sit below the halfway line. Pinilla 10, Saidu 15 and Cuenca 7 sit just above it. Sans 9 and subs 26/19/22/17/11 are higher. The Barça side matches the alt.
   - 09: the card says "crossed from about seven metres short of the byline ... about five metres". The ball is low RIGHT in the goal frame, and the move runs Fariñas > Adeyemi (right) > Gavi > Bernal > Cancelo (left).

   Both alts match. PASS.
10. Advisory A1 from round 2 was taken up: caption 01 now reads "among Barcelona's rated outfield players". PASS.
11. Unchanged lines (l.1-28, 32-45, 49-61, 65-67, 72-89, 93-98, 102-105, 109-119, 123-143, 149-179, 183-193) are byte-identical to r2 and were re-verified below.

## B. Identity and frontmatter
12. Event 17625402: Real Zaragoza (home, 2815) 0-3 FC Barcelona (away, 2817), HT 0-3, 15 Dec 2026 20:00Z, Copa del Rey 26/27, Round of 32, Estadio Ibercaja. PASS.
13. Referee Alejandro Quintero (Gonzalez); Ibai Gómez; Flick; formations 4-4-2 and 4-3-3. PASS.
14. Title, H1, standfirst, meta_title and meta_description: 3 assists, 3 headers, last goal 42', straight red 66', round of 32. PASS.
15. Date 2026-12-16, slug, author, structure and tags. PASS.
16. Zaragoza are in Primera Federación (third tier, "two divisions below"). PASS.
17. Next match: id 16462559, FC Barcelona (home) v Real Sociedad, LaLiga, 19 Dec 2026, a Saturday. The draw is Friday 18 Dec (sweep item 29). PASS.
18. Lamine Yamal and Roony Bardghji are in away missingPlayers. PASS.

## C. Goals, cards, subs (incidents, shotmap)
19. Goal 7': Jesus header, assist Cancelo, 0-1. The chain is Fariñas, Adeyemi (y88, right), Gavi, Bernal, Cancelo (y5.8, left), cross from (7, 16.2), header from (1.7, 56.9). That is six players and three passes from right to left. The header is 5.02 m from goal and inside the six-yard box, and goalMouthLocation is low-right. PASS.
20. Goal 12': Adeyemi header, assist Cancelo, 0-2. Olmo starts at (21.5, 96.1) on the right touchline, then Adeyemi, Bernal, Gavi, and Cancelo crosses from the left (y19). The header is from 6.83 m. PASS.
21. Goal 42': Jesus header, set piece, assist Cancelo, 0-3. The delivery is from (26.1, 81.2), on the right and 27.4 m from the byline. The header is from 8.10 m, low-left. PASS.
22. Red card: Cancelo 66', incidentClass red, no earlier yellow. PASS.
23. Substitutions:
    - Barça: 46' Goren for Olmo and Gordon for Adeyemi; 74' G. Martín for Gavi; 82' Campos for Fariñas; 83' Fermín for Balde.
    - Zaragoza: 46' Monzón and Vadillo; 60' Rubén Díez and Espiau; 76' Jardí.

    PASS.
24. "none in the last 48", "ten men from the 66th", "with Cancelo for 21 minutes": PASS. Goren was born 10 Mar 2009, so he is 17. PASS.

## D. Team statistics (statistics.json)
25. Possession 66-34 (1st half 73-27, 2nd half 58-42). PASS.
26. Big chances 3-1. Barça had 3 in the 1st half, 0 in the 2nd, and scored 3. Zaragoza's 1 came in the 2nd half and was missed. PASS.
27. Shots 9-14 (6-4, then 3-10). On target 6-3. Outside the box 2-8. Barça inside the box 7. PASS.
28. Passes 667-333 (375-139, then 292-194). Accuracy 93.3% and 81.7%. PASS.
29. Final-third entries 87-44 (57-10, then 30-34). PASS.
30. Corners 5-7, offsides 8-1, interceptions 3-10, tackles 10-8. PASS.
31. Clearances 27-21. Barça 7 then 20. Zaragoza 16 then 5. PASS.
32. Crosses: Barça 16 then 2, with 5 of 18 accurate. Zaragoza 6 then 17. PASS.
33. Aerial duels: Zaragoza won 5 of 8. Barça goalkeeper saves 3. PASS.
34. Radar: Zaragoza lead only interceptions and total shots. PASS.

## E. Player statistics (lineups, bestPlayers)
35. Cancelo: 66 min, rating 8.5, 3 assists, 3 big chances created, 4 key passes, 10 crosses (5 accurate), 4 recoveries, 38 opposition-half passes, 65 touches, 0 shots, 4 offsides. PASS.
36. Pizza: there are 14 rated outfield players. Percentiles are 96 x5, 86, 89, 61 and 54. Six team-mates have more touches and five have more opposition-half passes. PASS.
37. Key passes total 9 (Cancelo 4; Bernal, Adeyemi, Gavi, Jesus and Fermín 1 each, with Fermín playing 7 min). Crosses by player: Cancelo 10, Fariñas 4, Balde 2, Bernal 1, Adeyemi 1. PASS.
38. Shots by player:
    - Jesus: 3 shots, 3 on target, 2 goals.
    - Gordon: 3 shots (57', 87', 90+2'), 45 min.
    - Saidu: 4 shots (the most on the pitch), 8 duels won.
    - Monzón: 2 shots. Cuenca: 2 key passes.

    PASS.
39. Ratings: Jesus 8.8, Cancelo 8.5, E. García 8.2, Koundé 8.0, Fariñas 7.9, Joan García 7.7, Olmo 7.4, Adeyemi 7.4, Balde 7.1, Bernal, Gavi and Goren 6.7, G. Martín and Campos 6.6, Gordon 6.5. Fermín is unrated. Monzón and Díez are both 7.0 and are Zaragoza's best. PASS.
40. Back line:
    - E. García: 8 clearances (most for Barça), 85/86 passes, lost possession 2, 1 tackle, duels 3-2.
    - Koundé: 72/73 passes, lost possession 1, 4 clearances, 1 interception, 2 tackles.
    - Fariñas: 92/94 passes, 113 touches (most on the pitch), duels 4-0, 5 recoveries, 82 min.
    - Balde: 83 min, 60/65 passes.
    - Joan García: 15/27 passes, 8 recoveries.

    PASS.
41. Midfield:
    - Bernal: 58/64 passes, 36 opposition-half passes, duels 1-4, lost possession 12.
    - Gavi: 59/61 passes, 44 opposition-half passes, duels 2-3, 2 tackles, lost possession 9.
    - Olmo: 27/28 passes, duels 5-0.
    - Goren: 20/21 passes.
    - Iranzo (Zaragoza): 10 clearances.

    PASS.

## F. Positions, heatmaps, momentum, shot map
42. Barça average positions: Cancelo 68.9/81.8, Balde 57.8/86.8, Gavi 58.7/71.1, Fariñas 53.4/17.3, Bernal 53.5/54.2, Adeyemi 72.8/12.5. Koundé (41.9) and E. García (40.6) are the deepest outfield starters. PASS.
43. Heatmap share with x > 50: Barça 567/879 = 64.5%, Zaragoza 267/549 = 48.6%. Barça's points at x 60-80 split right 126, left 125, centre 42. PASS.
44. Momentum: Barça better in 37 of 46 first-half points. Zaragoza ahead in all 25 points from 63' to 87'. Zaragoza's peak is +86 at 65'. Barça are next better at 88'. Barça's peaks are -100 at 7' and -92 at 42'. PASS.
45. Shot map:
    - Zaragoza: 14 shots, 8 from outside the box, 3 on target, 10 after HT, 8 from 66' on.
    - Barça: 7 of 9 inside the box, 4 headers.
    - Goals: one inside the six-yard box, two just outside it (6.8 m and 7.9 m).

    PASS.

## G. Alt text and captions
46-62. All 17 alt texts were re-checked against raw. Alts 04 and 09 now match raw and the PNGs (items 3, 4 and 9). PASS x17.
63-79. All 17 captions: round of 32, 15 Dec 2026, score order Real Zaragoza 0-3 Barcelona. PASS x17.
80. No em-dashes or en-dashes. "Sofascore" does not appear anywhere in the draft text. PASS.

## H. Prose, line by line
81. l.28-34 opening scene (Cancelo high on the left with Balde behind him; the route of goal 1; 5 m header; straight red). PASS.
82. l.43 "highest figure in the side, and in most cases nobody else even registered" (3 of 5 metrics are 0 for everyone else). l.45 "behind only the man who finished two of his crosses" (both Jesus goals came from Cancelo eventType "cross"). PASS.
83. l.54, l.56, l.63. PASS.
84. l.67, l.72 ("first two goals ... crossed the pitch in three passes", counted from the first right-side receiver in both goals; Bernal and Gavi are in both sequences). PASS.
85. l.79, l.81, l.86, l.91. PASS.
86. l.100, l.107, l.109, l.114, l.116. PASS.
87. l.121 (front line Adeyemi, Jesus, Cancelo, all position F; aerial duels 5 of 8 to Zaragoza), l.123 (hasXg null; 3 big chances, all in the first half, all scored). PASS.
88. l.127, l.129, l.131. PASS.
89. l.136, l.138. PASS.
90. l.145, l.147. PASS.
91. l.149, l.154, l.156. PASS.
92. l.160, l.165. PASS.
93. l.170. PASS.
94. l.172: Fariñas "at right-back" (listed D), "average position almost in midfield" (x53.4). PASS.
95. l.174, l.179 (Bernal and Gavi won 3 of 10 duels between them; Goren 17, 20/21 passes). PASS.
96. l.181 (Iranzo 10 clearances, Saidu 4 shots and 8 duels won, Monzón on at 46', Díez on at 60', both 7.0). PASS.
97. l.187 "three big chances and three goals in 42 minutes against a third-tier side". PASS.
98. l.189 "Every big chance and every completed cross came from one player" (Barça: 3 of 3 and 5 of 5); "two crosses in 45 minutes". PASS.
99. l.191 (Copa-only ban, Real Sociedad at home in LaLiga on Saturday 19 December, competition committee decides, draw on Friday). PASS.
100. l.193. PASS.
101. "blue and white" for Zaragoza (playerColor primary ffffff, number 3844c2). PASS.
102. Headings: "Three Crosses, Three Headers" (eventType cross on all three assists), "Fariñas's 113 Touches", "the Ten Who Held On". PASS.

## I. Press (sweep.md)
103. Flick, "good job as a winger ... crosses very good", attributed to FútbolFantasy (item 4). PASS.
104. "Reports say Flick first used Cancelo as a winger off the bench at Málaga" (item 24). PASS.
105. The referee's report on the glasses gesture with both hands at eye level, "as quoted by ESPN" (item 16). PASS.
106. No VAR, "according to Goal" (item 18). PASS.
107. Bernal, "according to Barça Blaugranes" (item 8). PASS.
108. Flick, "Me ha pedido disculpas, pero tengo que hablar con él", as reported by Okdiario: verbatim, and the English translation matches (item 1). PASS.
109. Ibai Gómez, "Estoy muy orgulloso de los chicos", according to EFE: verbatim, and the translation matches (item 11). PASS.
110. Suspension and draw (items 21-23, 29): hedged with "Reports say" and "the federation says". PASS.
111. Lamine Yamal and Bardghji "injured" (item 25, plus missingPlayers). PASS.
112. No other quote or outlet claim appears in the draft. PASS.

## Could not verify (unchanged from round 2)
- "A midfielder by trade" for Fariñas. Incidents gives position M and lineups gives D. There is no profile in raw/review.
- Every sweep item is SNIPPET. The quotes match sweep.md but could not be checked against the original articles.
- That Málaga was the first time Cancelo played on the wing. This comes from the sweep only; there are no Málaga positions in raw/review.
- The goalMouthLocation side convention (shooter's view). It is consistent across all checks but is not documented in raw.

## Advisory (not counted)
- A2 (carried over): the goal markers on chart 12 float at fixed heights. They are decorative and print no number.

OPEN ERRORS: 0
