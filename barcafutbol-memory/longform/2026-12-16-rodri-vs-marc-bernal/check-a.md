# Check A (data): Rodri vs Marc Bernal

Checker A, 16 Dec 2026. Independent of the writer. The draft was not edited.

## Method

- Every figure was re-derived in my own Python from the **raw** actor files (zen-studio/sofascore-scraper output). I opened `data.json`, `derived.json` and `chart-lib/build.py` only to find out how a figure was defined (for example the centre-box definition in chart 09). I did not use them as proof.
- Raw files used:
  - `raw/season-ratings-laliga2627.json`: LaLiga 26/27 totals and per-match ratings. Byte-identical stats blocks were confirmed in `profile-season-laliga2627.json`, `barca-midfield-laliga2627.json` and `bernal-career-season-ratings.json`.
  - `raw/barca-midfield-laliga2627.json`: the 9-player squad context.
  - `raw/ucl2627-season-ratings-lastmatches.json`: UCL 26/27.
  - `raw/season-ratings-laliga2526.json`: Bernal LaLiga 25/26.
  - `raw/rodri-pl2526-transfers.json`: Rodri PL 25/26 and transfer record.
  - `raw/*-lastmatches-heatmap.json`: heatmap points and the Málaga half-time score.
  - `raw/lineups/*.json`: all 23 lineup files.
  - `profile-season-laliga2627.json`: date of birth and preferred foot.
- Completeness of the 23 matches: `matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/team-2817-next-last-standings.json` (Barça team lastMatches) lists exactly 23 LaLiga+UCL matches up to 12 Dec. All 23 event IDs and scores match the lineup files. The rest of that list is 6 friendlies plus Zaragoza (Copa, 15 Dec).
- Substitution times:
  - Alavés: `longform/2026-12-09-fermin-lopez-profile/raw/match-16421091-incidents.json`
  - City: `matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json`, also cross-checked with `raw/verification/fields_incidents,shotmap,lineups.json`
  - Málaga: `.../2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json`
  - Zaragoza: `.../17625402/raw/review/incidents.json`, `lineups.json` and `details.json`
- Formulas:
  - Per 90 = total x 90 / minutesPlayed.
  - Accuracy = accurate / total x 100.
  - Losses per 100 touches = possessionLost / touches x 100.
  - Percentile within the set = (number of other players worse) / (n-1) x 100, with possession lost and dribbled past inverted.
  - Minutes together = max(0, R + B - 90).
  - Bench share = minutes as substitute / all minutes.
  - Heatmap shares use count-weighted points.
- Quotes were compared character for character against `sweep.md`. The MD quote was also checked against the saved raw sweep `raw/sweep/rag-LKREwhJkw5gkqnl7E.json`.
- Export parity: comments were stripped from `draft.md`. Its paragraphs were then compared with the `.md` export body (71 blocks), and the `.md` (rendered to plain text) with the `.html` (tags stripped, 71 blocks), including alt text, captions and all 8 link URLs.
- Scripts: `/tmp/claude-0/-home-user-DailyBarca/08af4559-f9a5-58b7-be2f-3efa613f0bd4/scratchpad/check.py` through `check7.py`, plus `subs.py` (scratchpad; may be cleared).

## Summary

| Block | Items | PASS | FAIL |
|---|---|---|---|
| A. Draft prose, headings, captions and standfirst (numbers, names, dates, minutes, ratings, scores, subs, competitions), plus export frontmatter date | 169 | 165 | 4 |
| B. Quotes (wording, speaker, outlet, author, date, status, translation) | 8 quotes x 6 checks = 48 | 47 | 1 |
| C. Export parity (title, standfirst, 71 body blocks, 8 links, 12 alt texts, 12 captions) | 105 | 105 | 0 |
| D. Chart-data JSON values | 664 | 658 | 6 |
| E. Bans and scope (Sofascore mentions, press figures, cut-off, table scope) | 12 | 12 | 0 |
| **Total** | **998** | **987** | **11** |

All 11 FAILs are listed in full under "Errors" below. None of them changes a headline finding. Four are 0.01 rounding issues. Two are wording errors in the copy (one figure caption and one description of a quote). Five are 0.01 deltas in the chart 12 data file. Also listed: 4 warnings (accurate but open to challenge) and 6 items that could not be verified.

## Errors (FAIL)

1. **Accurate-pass gap: 44.36 should be 44.37.**
   - Where: draft.md line 41 ("A difference of 44.36 accurate passes per 90"), rodri-vs-marc-bernal.md line 44, and the first paragraph after the "Build-Up" h2 in the HTML.
   - Raw: Rodri 1101 x 90 / 927 = 106.8932; Bernal 396 x 90 / 570 = 62.5263. The difference is **44.3669, so 44.37**.
   - 44.36 is the difference of the two rounded figures. Either print 44.37, or keep 44.36 knowing it is rounded-minus-rounded. The heading "44 More" and the comparison with Fermín's 43.19 still hold.
2. **Figure 4 caption: "Bernal matches him only on key passes" is wrong.**
   - Where: draft.md line 53, md line 56, HTML figcaption 4.
   - The same chart shows Bernal ahead on successful dribbles per 90: **1.11 v 0.29** (raw successfulDribbles 7 in 570 min v 3 in 927 min).
   - Bernal leads on 2 of the 7 rows, key passes and dribbles. Suggested fix: "Bernal leads only on key passes and dribbles."
3. **"Flick singled out one quality" misdescribes the source.**
   - Where: draft.md line 70, md line 73.
   - sweep.md Q2 shows that in the same remarks Flick also called Rodri "un jugador fantástico". The outlet reports him as "el mejor '6'", able to "controlar los partidos, pero también ayuda mucho en defensa", who "aporta cosas especiales" and "elevará el nivel de todos los jugadores".
   - The aerial-duel line is one quality among several. Suggested fix: "Among the qualities Flick listed was one...".
4. **Chart 07 data, Rodri "Opp-half passes misplaced per 90": 3.78 should be 3.79.**
   - Where: chart-data/07-ball-security.json, and the bar label if printed on charts/07-ball-security.png.
   - Raw: (699 - 660) x 90 / 927 = **3.786, so 3.79**. 3.78 is 67.86 - 64.08 (rounded minus rounded). Bernal's 5.21 is correct.
5. to 9. **Chart 12 data, five deltas off by 0.01** (rounded-minus-rounded instead of the raw difference). Where: chart-data/12-year-on-year.json `delta`. Old and new values are all correct. The deltas are not quoted in the prose.

   | Player | Metric | File | Raw |
   |---|---|---|---|
   | Bernal | Accurate passes | 1.06 | **1.05** (62.5263 - 61.4717) |
   | Bernal | Tackles | 0.38 | **0.37** (3.3158 - 2.9434) |
   | Bernal | Duels won % | 3.41 | **3.40** (58.6667 - 55.2632) |
   | Rodri | Pass accuracy % | 4.89 | **4.88** (94.9957 - 90.1112) |
   | Rodri | Duels won % | 3.19 | **3.20** (69.8630 - 66.6667) |

10. **Export frontmatter date** (counted in A).
    - Where: rodri-vs-marc-bernal.md line 7, `date: 2026-12-17`.
    - The folder is 2026-12-16 and sweep.md says the piece is due Wed 16 Dec 2026 (Sydney). If the intended publication date is 16 Dec, this is wrong. If 17 Dec is deliberate (for example a European-time slot), ignore this item.
11. **Q2 sourcing caution not resolved** (counted in B).
    - sweep.md Q2 says: "Find the club-media original (fcbarcelona.com, 18 or 19 Aug) before quoting."
    - The draft (line 70) quotes the secondary relay (Emisoras Unidas). The relay is FETCHED, and the draft says honestly that it is the club's Spanish version as reported by that outlet. But the sweep's own pre-condition for quoting was not met.

## Warnings (accurate, but open to challenge)

- **W1, line 149: "[the ball-security gap] holds ... in the squad ranking".** In the six-player set, on possession lost per 90, Rodri is 1st (7.09) and **Bernal is 2nd (8.84)**, ahead of Eric García 9.21, Pedri 11.03, Olmo 11.71 and Fermín 13.88. The squad ranking shows Bernal as the second-safest, so as evidence of a gap it is weak. The per-touch gap (5.69 v 10.59) is the solid one.
- **W2, line 119 and the chart 11 caption: "In eight, their minutes add up to 90: one replaced the other" / "Eight straight swaps".**
  - The minutes add up to 90 in 8 matches, which is verified.
  - A direct Bernal-for-Rodri substitution is confirmed by incidents only at Málaga (46').
  - Aston Villa is supported by lineup minutes (45 + 45) and the Barça Universal report (sweep R5), with no incident file.
  - For Athletic, Rayo, Valencia, Racing, Getafe and PSG, a direct swap is inferred from minutes only.
- **W3, line 115: "the two league games he started for the injured Rodri".** At Elche (23 Aug) Rodri is also in `missingPlayers` (type "missing", reason 1), and Bernal started. "Two" is right only if this means the November hamstring injury. The context implies that, so it is acceptable.
- **W4, line 110: "he enters at 60 minutes".** Bernal's 11 substitute appearances total 309 minutes, an average of 28.1, so he enters around the 62nd minute. Fine as a generalisation.

## Could not be verified

1. Heatmap orientation: that y < 33.3 is Barça's right, and the "attacking upward" convention in the chart 09 caption. Raw points carry no side label. The writer imported this convention from the Fermín profile ("Fermín profile check"). The lane shares are correct under that convention (28.2/50.4/21.5 and 34.2/42.9/23.0). If the convention is flipped, "Bernal drifts right" becomes "drifts left".
2. What the points mean: "every point where the ball was played, not where each man stood" (line 101), and the rating described as "built from every on-ball action" (line 97). These describe the provider's methodology, which the raw data cannot show.
3. Whether the 9-player midfield pull is the complete list of Barça midfield-capable players. Within the file, the 450-minute set of 6 is correct (De Jong 298, Gavi 277 and Fariñas 145 are excluded). Another eligible player outside the pulled list (for example a defender with MC listed) cannot be ruled out from the raw.
4. Direct-swap status of 6 of the 8 "swap" matches (see W2).
5. Quotes from pages not saved as files (R3, Q2, Q3, Q4, Q5, Q8, R6). These match sweep.md word for word, but the source page text exists only inline in the writer's session (runs.md: "not saved"). Only the Mundo Deportivo quote (B5) could be checked against a saved raw page, and it matches.
6. The date of Flick's Sports Mole remarks (Q3). sweep.md says it is not given. The draft's order (Domènech on 3 Sep, then "Flick framed it differently") implies Flick spoke after him, which is not shown.

## A. Draft prose: item list (168 in the draft + 1 export frontmatter = 169)

Line numbers are draft.md. Raw values are given after the arrow.

**Title, standfirst, opening (lines 1-13)**

1. 23 LaLiga+UCL matches, confirmed complete against the team lastMatches. PASS
2. "not one shared start": no match in which both started. PASS
3. Standfirst, "moves the ball far more often" (106.89 v 62.53). PASS
4. Standfirst, "loses it far less" (5.69 v 10.59 per 100 touches). PASS
5. Standfirst, "Bernal tackles more" (3.32 v 2.72). PASS
6. Standfirst, "wins more duels" (6.95 v 4.95). PASS
7. Málaga half-time 0-3 → period1 0 / 3. PASS
8. Rodri off, Bernal on at Málaga → incident at 46', in Bernal, out Rodri. PASS
9. Málaga 0-6, 12 Dec, LaLiga. PASS
10. "Three days later": Zaragoza on 15 Dec. PASS
11. Copa del Rey. PASS
12. Zaragoza 0-3. PASS
13. Bernal started Zaragoza and played 90 → substitute false, 90 min. PASS
14. Rodri on the bench at Zaragoza and never came on → substitute true, no minutes, no substitution incident. PASS
15. 23 matches, never started together. PASS
16. Málaga is the last LaLiga game in the data. The next LaLiga match is Real Sociedad on 19 Dec, and the season totals include Málaga: Rodri's 14 rating rows end on 12 Dec, and LaLiga lineup minutes total 927. PASS

**Twenty-three matches (lines 15-26)**

17. Arrived from Manchester City → transfer record, from Manchester City. PASS
18. Arrived on 18 Aug → transfer timestamp 2026-08-18. PASS
19. "Within three weeks" (El Gol Digital piece, 3 Sep). PASS
20. Rodri started 15 of 23. PASS
21. Bernal started 6. PASS
22. Bernal started at Elche while Rodri was not in the squad. PASS
23. Bernal started v Athletic, Rodri came off the bench (27'). PASS
24. Bernal started v Rayo, Rodri came off the bench (26'). PASS
25. Bernal started at PSG away, Rodri came off the bench (30'). PASS
26. Bernal started at Atlético away (8 Nov), Rodri absent with "Hamstring Injury". PASS
27. Bernal started v Villarreal (22 Nov), Rodri absent. PASS
28. Chart 01 caption, "Fifteen ... six ... none together". PASS
29. Chart 01 caption, LaLiga+UCL to 12 Dec. PASS
30. Rodri off at half-time v Aston Villa (45'). PASS
31. Aston Villa on 3 Nov, UCL. PASS
32. "The next day the club said": statement dated 4 Nov ("ayer contra el Aston Villa"). PASS
33. Missed Atlético (8 Nov). PASS
34. Missed Villarreal (22 Nov). PASS
35. Missed Sabah (25 Nov). PASS
36. Came back off the bench at Deportivo (33'). PASS
37. Deportivo on 29 Nov. PASS
38. Bernal missed Deportivo → missingPlayers "Physical Discomfort". PASS
39. Bernal missed Atlético at home (2 Dec). PASS
40. Bernal missed Celta (5 Dec). PASS
41. Returned for the last 20 minutes v City → on at 70', 20 min. PASS
42. City is a UCL match. PASS

**Ground rules (lines 28-37)**

43. Rodri 927 LaLiga minutes. PASS
44. Rodri 14 appearances. PASS
45. Rodri 11 starts. PASS
46. Bernal 570 minutes. PASS
47. Bernal 12 appearances. PASS
48. Bernal 5 starts. PASS
49. 61.5% (61.49). PASS
50. Bernal 47.5 minutes per appearance. PASS
51. Rodri 66.2 minutes per appearance. PASS
52. Eleven measures on the radar. PASS
53. Rodri leads passing volume and touches per loss. PASS
54. Bernal leads tackles, duels and aerials. PASS
55. Bernal leads key passes. PASS
56. Chart 02 caption. PASS

**Build-up (lines 39-46)**

57. Heading "44 More". PASS
58. 44.36 → **44.37**. **FAIL (E1)**
59. Fermín 43.19 (43.185). PASS
60. Rodri 106.89. PASS
61. Bernal 62.53. PASS
62. Pedri 78.42. PASS
63. Touches 124.47. PASS
64. Touches 83.53. PASS
65. Pass accuracy 95.0% (94.996). PASS
66. Pass accuracy 90.0%. PASS
67. Own-half accuracy, Bernal 94.6% (382/404 = 94.55). PASS
68. Own-half accuracy, Rodri 95.9% (441/460 = 95.87). PASS
69. Rodri long balls 6.99. PASS
70. Rodri long-ball accuracy 85.7%. PASS
71. Bernal long balls 1.26. PASS
72. Bernal long-ball accuracy 61.5%. PASS
73. Bernal 13 long-ball attempts. PASS
74. Chart 03 caption (own-half gap narrow). PASS

**Progression (lines 48-55)**

75. Opposition-half passes 64.08. PASS
76. Opposition-half passes 32.37. PASS
77. Ratio 1.98. PASS
78. Final-third passes 25.34. PASS
79. Final-third passes 13.58. PASS
80. Chart 04 caption, "only on key passes". **FAIL (E2)**
81. Opposition-half accuracy 94.4%. PASS
82. Opposition-half accuracy 86.1%. PASS
83. "One in seven" (13.9%). PASS
84. Key passes 1.42. PASS
85. Key passes 1.36. PASS
86. xA 0.15. PASS
87. xA 0.07. PASS
88. Bernal 2 assists. PASS
89. From 0.44 xA. PASS

**Defending (lines 57-66)**

90. Kannan quote and date (see B). PASS
91. Tackles 3.32. PASS
92. Tackles 2.72. PASS
93. Interceptions 1.26. PASS
94. Interceptions 0.79. PASS
95. Tackles plus interceptions 4.11. PASS
96. Tackles plus interceptions 3.98. PASS
97. Tackle success 64.3%. PASS
98. Tackle success 52.4%. PASS
99. Recoveries gap 1.61. PASS
100. Recoveries 6.50. PASS
101. Recoveries 4.89. PASS
102. Pedri 7.83 and top of the midfield, also top across all 9. PASS
103. Defensive contributions 5.83. PASS
104. Defensive contributions 5.68. PASS
105. Chart 05 caption. PASS

**Duels (lines 68-77)**

106. Flick on Rodri's signing (Q2 wording). PASS
107. "Singled out one quality". **FAIL (E3)**
108. Aerials won 1.42. PASS
109. Aerials won 1.07. PASS
110. Aerial success 78.6%. PASS
111. Aerial success 60.0%. PASS
112. Aerial duels contested: 14 (11 + 3). PASS
113. Aerial duels contested: 15 (9 + 6). PASS
114. Duels won gap +2.0 (1.996). PASS
115. Duels lost 4.89. PASS
116. Duels lost 2.14. PASS
117. Duel success 58.7%. PASS
118. Duel success 69.9%. PASS
119. Dribbled past 1.42. PASS
120. Dribbled past 0.49. PASS
121. Fouls 2.05. PASS
122. Fouls 0.87. PASS
123. Bernal is 19 (born 26 May 2007). PASS
124. Chart 06 caption. PASS

**Ball security (lines 79-88)**

125. Heading 5.7 v 10.6. PASS
126. "Almost twice" (1.86x). PASS
127. Possession lost 7.09. PASS
128. Possession lost 8.84. PASS
129. Per 100 touches 5.69 (73/1282). PASS
130. Per 100 touches 10.59 (56/529). PASS
131. Touches per loss 17.6. PASS
132. Touches per loss 9.5. PASS
133. Rodri errors: 2 leading to a shot, 1 leading to a goal. PASS
134. Bernal errors: 0 and 0. PASS
135. Chart 07 caption. PASS

**Squad set (lines 90-97)**

136. Set of 6 with 450+ minutes, players named correctly. PASS
137. Each step is 20 points. PASS
138. Rodri first on 6 measures (accurate passes, pass accuracy, opposition-half passes, long balls, interceptions, possession lost). PASS
139. Bernal first on tackles and duels. PASS
140. Bernal last on final-third passes and long balls. PASS
141. Ratings 7.66 / 6.85. PASS
142. Ratings rank first / sixth (Fermín 7.62 is second). PASS
143. Chart 08 caption, 6 of 14 and 2 of 14. PASS

**Touch maps (lines 99-106)**

144. Central lane 50.4. PASS
145. Central lane 42.9. PASS
146. Right lane 34.2. PASS
147. Right lane 28.2. PASS (orientation not verifiable, see U1)
148. Middle third 65.3. PASS
149. Middle third 61.2. PASS
150. Own half 43.1. PASS
151. Own half 48.2. PASS
152. Bernal left-footed. PASS

**Form (lines 108-115)**

153. Rodri LaLiga ratings 6.7 to 9.0. PASS
154. Rodri 9 of 14 at 7.5 or better. PASS
155. 9.0 v Getafe on 10 Oct. PASS
156. Bernal ratings 6.5 to 7.6. PASS
157. Bernal 1 at 7.5 or better. PASS
158. Bernal's 7.6 v Rayo. PASS
159. Bernal's 5 LaLiga starts average 7.06. PASS
160. Bernal's 11 substitute appearances average 6.62 (6.618). PASS
161. Atlético 7.1. PASS
162. Villarreal 6.7. PASS
163. Barça won both (1-2 away, 3-2 at home). PASS
164. Chart 10 caption, September/October peaks. PASS

**Swaps (lines 117-126)**

165. 14 matches both played, 8 with minutes adding to 90 (W2), Málaga sub at 46', 6 overlaps, 136 estimated minutes, Alavés 45 (Bernal for Pedri at 46', Rodri 90), City (on for Anthony Gordon at 70', Rodri 90), cameos of 10 to 24 minutes in Sep/Oct (Sevilla 10, Galatasaray 17, Feyenoord 20, Levante 24), "less than two full matches" (136 < 180), chart 11 caption with 3 incident-confirmed. 16 sub-checks, all PASS. Counted as 1.
166. Bench share: 739 minutes; 41.8% (309/739); 9.2% (116/1265). PASS

**Year on year (lines 128-137)**

167. All of these PASS:
   - Bernal minutes: 795 (LaLiga 25/26) and 570.
   - Rodri: 1,513 minutes in PL 25/26, Manchester City.
   - Bernal recoveries 3.28 → 4.89.
   - Bernal aerial success 48.4 → 60.0.
   - Bernal tackles 2.94 → 3.32.
   - Bernal interceptions 1.36 → 0.79.
   - Bernal pass accuracy 92.0 → 90.0.
   - Bernal accurate passes 61.5 → 62.5.
   - Rodri accurate passes 86.7 → 106.9.
   - Rodri possession lost 12.08 → 7.09.
   - Rodri recoveries 6.36 → 6.50.
   - Chart 12 caption.

   14 sub-checks. Counted as 1.

**Caveats and verdict (lines 139-161)**

168. All of these PASS:
   - 570 minutes; 5 starts; 13 long balls; 15 aerial duels.
   - UCL 338 / 169 minutes; 7.08 / 6.52; 94.2% / 93.5% (UCL 26/27, Barça).
   - European accuracy gap smaller than the league gap.
   - 11 of 17 appearances off the bench.
   - Fermín 13.88, the highest in the set.
   - Rodri's starts: won 14 of 15. Bernal's starts: won 5 of 6.
   - The defeats were Real Madrid at home (1-2) and PSG away (4-2).
   - "44 more"; "twice as often" (1.98); "roughly half per touch" (0.54); more duel and tackle success; 7.66 the best of six.
   - "more headers per 90"; key-pass rate matches.
   - Rodri is 30 (born 22 Jun 1996); "most of November to a hamstring" (out 3 to 29 Nov; raw description "Hamstring Injury"); 6.99 long balls.
   - Málaga half-time at 3-0; Alavés 45 minutes "tried once at length"; Zaragoza "Bernal for 90 and Rodri on the bench".

   28 sub-checks. Counted as 1.

Not in the draft but checked against the .md export: frontmatter date (E10), title and subtitle identical to the draft H1 and standfirst (PASS).

Counting note: items 165, 167 and 168 bundle 58 sub-checks, all of which passed. Counted one by one, block A is 224 checks (169 - 3 + 58; the three bundled items hold 16 + 14 + 28 sub-checks) with 4 FAILs (E1, E2, E3 and E10; E10 is the export frontmatter).

## B. Quotes (8 quotes, each checked for wording, speaker, outlet/author, date, FETCHED status and translation)

| ID | Draft line | Wording v sweep.md | Speaker | Outlet / author / date | Status | Translation | Result |
|---|---|---|---|---|---|---|---|
| R3 | 17 | exact substring | Quim Domènech (El Chiringuito) | El Gol Digital, Andres Guzman, 3 Sep | FETCHED | OK | PASS |
| Q3 | 17 | exact | Flick | Sports Mole, Naim Beneddra, 5 Sep | FETCHED (English translation, disclosed) | n/a | PASS (U6 on timing) |
| Q8 | 24 | exact | FC Barcelona medical statement | embedded in Barça Universal, Michel Durant, 4 Nov | FETCHED | biceps femoris, OK | PASS |
| Q4 | 26 and 115 | exact (both uses) | Flick, after Villa | Barça Universal, Michel Durant, 4 Nov, citing SPORT | FETCHED | n/a | PASS |
| B5 | 26 | exact; also in raw/sweep JSON | Mundo Deportivo (reported) | MD, 6 Dec | FETCHED | OK | PASS |
| Q5 | 26 | exact (trailing comma dropped) | Flick, before Celta | Barca Blaugranes, Gill Clark, 4 Dec | FETCHED | n/a | PASS |
| R6 | 59 | exact | Pranav Kannan (author) | Barça Universal, 13 Dec | FETCHED | n/a | PASS |
| Q2 | 70 | exact | Flick (club's Spanish version) | Emisoras Unidas, Christoper Chang, 19 Aug | FETCHED, secondary relay | OK | wording PASS; **E3** framing; **E11** caution unresolved |

- No SNIPPET-only quote is used. Q9, R2 and B1 are SNIPPETs and are absent from the draft.
- None of the excluded handles appears.

## C. Export parity

- Title and subtitle in the `.md` match the draft H1 and standfirst exactly.
- The comment-stripped draft and the `.md` body: 71 of 71 blocks are identical.
- The `.md` rendered to plain text and the `.html` (tags stripped, entities unescaped): 71 of 71 blocks are identical, including all 12 alt texts and 12 captions/figcaptions.
- All 8 hrefs are identical and in the same order.
- The HTML is body-only (no title or standfirst). This is consistent with a Ghost body export; noted, not failed.

## D. Chart-data JSON (664 values)

| File | Values checked | Result |
|---|---|---|
| 01-never-together | 23 matches x 9 (both statuses, both minutes, date, score, result, comp, venue) = 207, plus 7 status counts | PASS |
| 02-phase-polars | 22 | PASS |
| 03-build-up | 14 | PASS |
| 04-progression | 14 | PASS (data correct; caption wrong, E2) |
| 05-defending | 16 | PASS |
| 06-duels | 14 | PASS |
| 07-ball-security | 12 | 1 FAIL (E4, Rodri 3.78 should be 3.79) |
| 08-squad-pizzas | 28 values + 28 percentiles + set/n/threshold 3 = 59 | PASS |
| 09-touch-maps | 2 x (matches, points, weight, 3 thirds, own half, 3 lanes, centre box) = 22 | PASS (orientation U1). Centre box 29.9 / 23.9 reproduced with 35<=x<65, 33.3<=y<=66.7 |
| 10-form | 36 appearances x 3 = 108, plus 24 summary/average fields | PASS |
| 11-swaps-overlaps | 14 x 6 = 84, plus 3 incident confirmations | PASS |
| 12-year-on-year | 36 old/new + 18 deltas + 4 minutes = 58 | 5 FAIL (E5-E9, deltas) |

- Scope of chart 12: Bernal's old season is LaLiga 25/26 for FC Barcelona. Rodri's old season is Premier League 25/26 for Manchester City, from the PL-specific pull.
- `season-ratings-laliga2526.json` resolves Rodri to UCL 25/26 rather than the PL. That season is not used anywhere, which is correct.

## E. Bans, scope, cut-off (12)

1. "Sofascore" in the visible text of draft.md (title, standfirst, headings, body, captions, alt text): 0. It appears only inside HTML comments (`sofascore_rates`). PASS
2. "Sofascore" in rodri-vs-marc-bernal.md: 0. PASS
3. "Sofascore" in rodri-vs-marc-bernal.html: 0. PASS
4. Press figures: every number in the visible draft text (268 tokens) was checked against each item marked "press figure, not for use" in sweep.md. That covers 505 / 13 apps / 34.4 / 88% / 2.7 / 3.2 / 0.9 / 189 / 349 / 70.6 / 54.1 / 52.9 / 68.5 / 2.65 / 1.33 / 78.6-33.3-50 / 22 in 242 / 8.2 / 11 v 9 / 28 matches / 1,050 / 48 minuts / €60m / €16.5m / €76.5m / 382 days / "one month". No match: 78.6% in the draft is our own Rodri aerial figure (11/14), not the press one. PASS
5. Cut-off is Málaga 0-6, 12 Dec 2026 (event 16462535): last LaLiga event in seasonRatings and lineups. PASS
6. LaLiga totals stop at the cut-off (lineup minutes total 927 / 570, equal to the season totals). PASS
7. Build-up, progression, defending, duels, security and squad tables are LaLiga 26/27 (season 97268) as labelled. PASS
8. Touch maps are LaLiga only (14 / 12 events, all LaLiga). PASS
9. Form and lineup grid are LaLiga+UCL as labelled. PASS
10. UCL figures are UCL 26/27 for Barça. PASS
11. Year on year is labelled LaLiga 25/26 and PL 25/26. PASS
12. The Copa tie is excluded from every table, as stated. PASS
