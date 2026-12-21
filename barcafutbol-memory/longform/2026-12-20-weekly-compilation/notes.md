# Notes: weekly compilation, week Mon 14 to Sun 20 Dec 2026 (Sydney), written Mon 21 Dec

## Headline (used, round 2)
Barça have learned to win without Lamine and Pedri, and lead by eight after 18 games. The week's five best reads

Alternatives:
1. Eight points clear and built without Lamine and Pedri. The five best reads on Barça's most mature month
2. Barça found structure when they lost their stars. The week's five best reads, tested against the numbers
3. Ten men, four centre-backs, eight points. The five best Barça reads of the week

## Standfirst (215 chars)
Three assists and a red card for Cancelo at Zaragoza, fifty-two minutes with ten men against Real Sociedad, and a back four built from centre-backs. The week's best Barça writing, read and tested against the numbers

## custom_excerpt (283 chars, round 2)
Cancelo made three goals and was sent off, Barça played 52 minutes with ten men and won anyway, and the lead over Madrid stands at eight after 18 games. The week's five best Barça reads, from SPORT, El País, Barca Blaugranes, Ara and Mundo Deportivo, each tested against our numbers.

## meta_title (58 chars)
Barça without Lamine and Pedri: the week's five best reads

## meta_description (182 chars)
Barcelona weekly compilation: the five best reads on Barça without Lamine and Pedri, Eric García, Cancelo at Zaragoza and the ten-man win over Real Sociedad, tested against the data.

## Suggested tags
Weekly compilation (primary), FC Barcelona, LaLiga, Copa del Rey, Real Sociedad, Real Zaragoza, Hansi Flick, Eric García, João Cancelo, Raphinha, Rodri

## Picks (five different outlets)
1. SPORT, Dídac Peyret, "¿Por qué el Barça ha sido capaz de mejorar sin Lamine y Pedri?", 20 Dec 2026 09:35 CET (sweep #1)
2. El País, Lorraine Delorenzo, "Eric García, el pilar de la apuesta defensiva de Flick", 19 Dec 2026 05:30 CET, pre-match (sweep #2)
3. Barca Blaugranes, Nick Batlle, "Three assists and one red card: João Cancelo’s brilliant and baffling night for Barcelona", 16 Dec 2026 02:00 UTC (sweep #3)
4. Ara (English edition), Toni Padilla, "A day of demands in the box and on the pitch: the hot takes from Barça-Real Sociedad", 19 Dec 2026 22:58 CET (sweep #4). Copy says it was read in the English edition, labelled an unverified translation; quotes are Ara's English text.
5. Mundo Deportivo, Javier Gascón, "Las claves de la elogiada gestión táctica de Flick en un Barça con diez" (sweep #6, FETCHED), replacing The Athletic (#5) as instructed. Timestamp stated honestly in copy: "Actualizado 20/12/2026 14:56 CET" = 21 Dec 00:56 Sydney, about an hour after the window closed; no first-publication time shown.

All quotes are copied from sweep.md and checked by script as exact substrings (incl. curly apostrophes in "won’t" and "38’"). Spanish quotes are followed by "(Our translation: ...)", using the sweep's translations. Article statistics (Peyret's 5 wins, 3.6/0.6 per game; Delorenzo's 8 pairings in 24 games; Gascón's 52 minutes) are attributed to the article and marked "article claim" in the trace comments.

## Calculations (script: datapoints.py, output: datapoints.txt)
1. Year-end gap: FR standings rows[0].points 51 - rows[1].points 43 = 8 (both on 18 matches).
2. Saturday-night gap: RS/raw/standings-TRANSCRIBED.json total[0].points 51 - total[1].points 40 = 11 (Madrid then on 17 matches). Madrid's Sunday win is inferred: 17 -> 18 matches and 40 -> 43 points between the two tables (updatedAtTimestamp 1797717753 vs 1797803523). Opponent not named in copy (only sweep headlines say Deportivo).
3. Finishing over model: scoresFor 71 - expectedGoals 59.32 = 11.68. Defence: scoresAgainst 18 vs expectedGoalsAgainst 18.70 (difference -0.70).
4. Eric García week passing: Zaragoza 85/86 (ZR lineups away players[3]) + Real Sociedad 80/90 (RS lineups home players[3]) = 165/176 = 93.75%, printed as 94 per cent. Minutes 90 + 90 = 180.
5. Zaragoza shots split at the red card (66'): from ZR/shotmap.json, shots with time <= 66: Barça 7, Zaragoza 6; time > 66: Zaragoza 8, Barça 2. No shot at minute 66 itself, so the split is clean.
6. Cancelo week: minutes 66 + 45 = 111; goals 0 + 1 = 1; assists 3 + 0 = 3.
7. Raphinha xG v Real Sociedad: sum of shotmap xg for Raphinha = 0.8613 + 0.0352 + 0.0565 + 0.2425 = 1.1955, printed 1.20.
8. Ten-man minutes: 90 - 38 = 52 (matches Gascón's figure; used in standfirst).
9. Touches ranking v Real Sociedad: max over both lineups' statistics.touches: Rodri 120, Eric García 101, then Olmo 88.
10. Eric average position: averageY 74.2 vs Cubarsí 45.0; Martín (LB) 85.7, Koundé (RB) 18.3, so high Y = left side. Whole-match average; it mixes his 38 minutes at centre-back with his time on the left, so the copy only says "on the left of the defensive line, well wide of Cubarsí".

## Contradictions handled
- First goal second: outlets say 33/34/35 seconds. Raw shotmap timeSeconds = 34; used 34.
- Red card minute: raw has varDecision cardUpgrade at 37 and the red card incident at 38. Copy uses 38 (the red card incident, also Gerard Martín's minutesPlayed 38 and Gascón's quote). Flag for Dev if he prefers to drop the minute.
- Rodri's passes: SPORT 103/107, Barca Universal 96% of 108. Raw: 104/108. Used raw only, in the MD section; Peyret's Rodri figure is not repeated.
- Joan García's injury: copy says only "injured" (raw substitution incidentClass "injury" at 63'); no diagnosis.
- Cancelo winger vs wing-back framing: addressed in copy (SPORT says winger, MD says wing-back).
- Matchday number: RS match is LaLiga round 17 in the data but Barça have 18 matches played; Espanyol is round 18. Copy avoids round numbers and says "18 league games".

## Could not verify / open
- Article contents rest on the sweep's FETCHED reading; I did not re-open any article.
- Batlle's "apparently mocking the referee" and "Jesse Bisiwu debut" are his claims, attributed to him. Raw records the red reason as "Argument".
- Batlle's account says the third Zaragoza goal was a free kick; raw incidents only give Jesus 42' assisted by Cancelo. The free-kick detail was cut from copy.
- Gascón's "third goal on a counter with only Cancelo and Raphinha" was cut (raw shotmap situation for Cancelo's goal is "assisted", not "fast-break").
- Ara politics (Puigdemont) kept out of copy by name; the copy only says Padilla defends "its guests in the presidential box" and the minute's silence for Pasqual Maragall. Ara subheading glitch ("enemy" vs "team") not mentioned.
- Lamine: raw lists him missing (Muscle Injury, expectedEndDate 2027-01-10). Copy says only that he was on the missing list and "is still to return"; no return date given.
- Gerard Martín suspension for the derby: not in our data, not mentioned.
- Real Sociedad position (7th, 25 pts) not used.
- Zaragoza match has no xG (hasXg null); none cited for it.
- No chart made. Copy never names the data provider; Dev adds the data-source line.
- Next matches: Espanyol v Barça 2 Jan 2027 20:00 UTC = 21:00 CET = Sun 3 Jan 07:00 Sydney; Sporting Gijón v Barça, Copa R16, 6 Jan 11:00 UTC = 12:00 CET = 22:00 Sydney (Wednesday). Copy gives the date only for the Copa tie.

## Word count (round 1)
2,193 words excluding trace comments and frontmatter (including H1 and standfirst line); 2,136 without them.

## Round 2 changes (after check-a.md and check-b.md)
Previous version saved as draft-r1.md.
- Checker A U1 / Checker B E1: headline and H1 now "Barça have learned to win without Lamine and Pedri, and lead by eight after 18 games. The week's five best reads" (tense fixed; "end 2026" dropped because Madrid's remaining 2026 fixtures are not in raw).
- Checker A U2 / B E4: dropped "that cost him his place at full-back" from the Batlle summary.
- Checker A U3: dropped "with no earlier time shown"; MD timing line now "The page shows an update at 14:56 CET on Sunday, about an hour after our week closed in Sydney, but it is the clearest tactical account...".
- Peyret translation: "key" changed to "proving decisive" for "decisivo" (our translation; no longer identical to the sweep's translation).
- E2: season xG/xGA no longer claimed to back the December structure "without reservation"; now says the season defence is not luck, notes the figure covers more than Peyret's December back line, and that finishing is most likely to cool.
- E3: Eric section now uses this week's two clean sheets as the defensive evidence, flagged as a small sample; season 18-in-18 line removed there.
- E5: "Padilla's first argument" -> "Padilla's main football argument".
- E6: "as Gascón says ... but only just" -> "The shape kept the ball and kept the game quiet, without ever owning it."
- E7/E8: close rewritten: Peyret tells the story head on, Delorenzo and Gascón fill in the back line; Batlle's is the one warning, Padilla's complaint is with the rule.
- E9: removed contrast/paired lines (opening gap sentence, "changed the margin, not the story", Eric "not the defending" line, final "not going anywhere" forecast). The SPORT-winger vs MD-wing-back sentence was cut for length rather than rewritten.
- Notes applied: N1 ("most reports", Madrid's game in hand added with trace), N2 ("rarely a rate that lasts"), N3 (dropped "more than brilliance"), N4 (Laporta attribution), N5 (rebuild "with Eric moved to left-back"), N6 ("For a half it worked"), N7 (game-state caveat on the Zaragoza shot split), N8 ("warning to their rivals"), N9 (heading now "Raphinha at Home, and a Red Card Without Bad Faith?"), N10 ("Barça won 3-0"), N11 ("finished the match with").
- Not applied: N12 (kept "García" with accent throughout, consistently), N13 (kept "Barça" in headline; editor's call). Cut "He even floats the Ballon d'Or" for length.
- December-only goals/xGA split was not built (would need new data pulls from match folders).
- Word count round 2: 2199 (excluding comments and frontmatter, including H1 and standfirst line).
Gemini attempt 1 (full body, 21 Dec): timed out after 60s, no output.
