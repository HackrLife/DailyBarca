# Check B, round 3: analysis, structure, style

Draft: review/draft.md (re-read in full, 194 lines). Diff against draft-r2.md reviewed line by line. Charts not reopened (verified in round 2, unchanged).

## A. Round 2 fixes (diff draft-r2.md -> draft.md)
1. l.30 "Barça lead 3-0": landed, reads cleanly: PASS.
2. l.41 caption "among Barcelona's rated outfield players": PASS.
3. l.47 "Reports say ..." and "according to FútbolFantasy": PASS.
4. l.63 "Jesus was the finisher: three shots, ...": PASS.
5. l.69 chart 04 alt (Tobajas, Pinilla, Cuenca, Saidu, Sans): PASS.
6. l.91 "twice as often as any team-mate" (Cancelo 4, Jesus 2, Fariñas 1, Gordon 1): PASS.
7. l.100 motive sentence removed; paragraph still ends naturally: PASS.
8. l.104 chart 09 alt "about seven metres short of the byline": PASS.
9. l.107 "start on one side, switch quickly, cross early": PASS (see advisory A3).
10. l.121 duplicate sentence removed: PASS.
11. l.145 "Barça all but stopped crossing and Zaragoza started": PASS.
12. l.147 caveat rewrite: logic now consistent (momentum turned at 63', before the red; no big chances after half-time with Cancelo still on): PASS.
13. l.181 "Rubén Díez, on the hour" (sub at 60): PASS.

## B. Claims against numbers (re-spot-checked)
14. l.43 "Six team-mates had more touches than his 65" (Fariñas 113, E. García 99, Koundé 85, Balde 85, Gavi 79, Bernal 76) and "five completed more passes in Zaragoza's half than his 38" (70, 56, 46, 44, 43): PASS.
15. l.43 "in most cases nobody else even registered" (assists, big chances, accurate crosses: 3 of 5): PASS.
16. l.45 "the man who finished two of his crosses" (goals 7' and 42', both eventType cross): PASS.
17. l.47 "on Tuesday": 15 Dec 2026 is a Tuesday: PASS.
18. l.72 "first two goals ... crossed the pitch in three passes": goal 1 exact (Adeyemi y88 -> Gavi -> Bernal -> Cancelo y5.8); goal 2 is three from Adeyemi (y70) but four from Olmo (y96): PASS, advisory A1.
19. l.86, l.91, l.136, l.145, l.154, l.165-181 numbers: unchanged since round 2, re-read for consistency: PASS.
20. l.114 "Adeyemi, Bernal and Gavi carried the ball across": all three actions are eventType "pass" (incidents goal 12'); "carried" means dribbled in football writing: FAIL (B1).
21. l.138 "was right to be pleased with the second half": sweep item 11 (SNIPPET) has only "Estoy muy orgulloso de los chicos" and paraphrase about a great game; nothing ties his pride to the second half. The draft attributes a specific sentiment to him: FAIL (B2).
22. l.187 "a role Flick only found at Málaga": restates the hedged l.47 claim as a callback; acceptable after the earlier "Reports say": PASS.
23. l.189-193 closing (dependency warning, suspension hedged, draw attributed, prescription): PASS.

## C. Press handling
24. Every snippet-only fact hedged and attributed (FútbolFantasy, ESPN, Goal, Barça Blaugranes, Okdiario, EFE, "Reports say" x2, "the federation says"): PASS.
25. Spanish quotes verbatim with English given: PASS.

## D. Dev's rules
26. Sofascore absent from text, captions, alt, frontmatter (grep): PASS.
27. No chart walkthroughs or reading instructions: PASS.
28. Headings match-specific (six): PASS.
29. No em-dashes or en-dashes (grep): PASS.
30. No bullet lists in body (grep): PASS.
31. Structure ONE PLAYER'S EVENING held: Cancelo close-up open, his pizza first, side built around him, goals, the red, close back on the left touchline: PASS.
32. Chart lead-ins: questions at 02, 05, 13 only, never consecutive; 06/07 and 15/16 pairs introduced differently; 09/10/11 each distinct: PASS.
33. No invented scene detail (opening matches incidents and positions; venue "Estadio Ibercaja" matches details.json): PASS.

## E. Spelling, grammar, wording
34. Spelling and accents (Fariñas, Koundé, Fermín, Málaga, FútbolFantasy, Barça): PASS.
35. Tense consistent (present-tense opening scene, past tense elsewhere): PASS.
36. l.28 "crosses into the six-yard box. Gabriel Jesus heads it in from about five metres, inside the six-yard box.": "six-yard box" twice in consecutive sentences: FAIL (B3).
37. "a midfielder by trade" appears at l.72 and l.172: repetition, and still not verifiable from raw (D in lineups, M in averagePositions): advisory A2.
38. Frontmatter title, standfirst, meta lengths and slug: PASS.

**38 items checked: 35 PASS, 3 FAIL.**

## Advisory (not counted)
- A1. l.72 "crossed the pitch in three passes" is exact for goal 1; for goal 2 it is three passes from Adeyemi, four from Olmo on the touchline. Optional: "crossed the pitch in three or four passes".
- A2. "a midfielder by trade" twice (l.72, l.172). Consider keeping it only at l.172.
- A3. l.107 "cross early" sits a little oddly beside l.28 "takes it on towards the byline"; the cross was about seven metres short of the byline, so it holds.
- A4. l.131 "What the red card did to the match is clearer from the flow of the game" leads into a paragraph showing the turn began before the red; fine, but "What happened around the red card" would match the finding more closely.

## OPEN ERRORS: 3

B1. l.114 (and chart 10 alt is already correct): "Adeyemi, Bernal and Gavi carried the ball across, Cancelo crossed from the left" -> "Adeyemi, Bernal and Gavi moved the ball across, Cancelo crossed from the left"

B2. l.138, sentiment attributed beyond the snippet: "Ibai Gómez, Zaragoza's coach, was right to be pleased with the second half." -> "Ibai Gómez, Zaragoza's coach, had reason to be pleased with the second half."

B3. l.28, repetition: "Gabriel Jesus heads it in from about five metres, inside the six-yard box." -> "Gabriel Jesus heads it in from about five metres."

## Orchestrator follow-up
B1-B3 applied verbatim. Also removed both "midfielder by trade" phrases (Checker A could not verify; now "both full-backs pushing on." and "Listed at right-back, he completed"). Wording only; no number, name or minute changed, so Checker A's round 3 result (112/112) stands. OPEN ERRORS: 0
