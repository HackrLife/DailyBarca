# Check A (data), round 2: Barcelona 3-0 Real Sociedad, event 16462559

Checker A, round 2, working independently of the writer. I re-checked the whole of `review/draft.md`, not only the changes. Every figure was recomputed in Python from `raw/`. Charts 08 and 09, both re-rendered at 23:58, were checked against their chart-data and against raw. Charts 12–18 chart-data were re-checked wherever an alt text or the prose relies on them.

Abbreviations: **SIM** = `raw/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json` items[0]; **LU** = `raw/lineups.json` items[0].lineups; **DET** = `raw/details.json`; **SQ** = `raw/team-2817-squad.json`; **ST** = `raw/standings-TRANSCRIBED.json`; **NX** = `raw/team-2817-nearEvents-nextMatches.json`; **SW** = `review/sweep.md`; **CD** = `review/chart-data/`.
Metres: Δx × 1.05 (105 m pitch); widths: Δy × 0.68 (68 m).

Result: **142 items checked, 3 FAIL.** All six round-1 errors (E1–E6) are fixed.

## Frontmatter, title, standfirst

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 1 | 3-0 win, at home | DET homeScore/awayScore | 3-0, FC Barcelona home | PASS |
| 2 | Two goals in five minutes | SIM shotmap goals timeSeconds | 34 s, 286 s (4:46) | PASS |
| 3 | With ten men; Gerard Martín sent off on 38 minutes | SIM incidents card red | time 38, Gerard Martín | PASS |
| 4 | Rodri's 10 / "perfect night" | LU Rodri rating; DET playerOfTheMatchRating | 10 | PASS |
| 5 | Raphinha twice before the clock reached six | shotmap | 0:34, 4:46 | PASS |
| 6 | Cancelo off the bench to finish it | incidents sub 46, goal 51 | yes | PASS |
| 7 | 11 points clear going into 2027 | ST total 51 v RM 40; NX next 2027-01-02 | 11 | PASS |
| 8 | Meta: 52 minutes with ten men | 90-38 | 52 | PASS |
| 9 | Meta: Rodri 104 of 108 passes | LU accuratePass/totalPass | 104/108 | PASS |
| 10 | Tags: names spelled (Livaković, João Cancelo, Gerard Martín) | LU | match | PASS |

## Intro

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 11 | Last home game of the year at Spotify Camp Nou | DET venue; NX next two both away (2 Jan, 6 Jan) | yes | PASS |
| 12 | Lamine Yamal out with a muscle injury | LU home missingPlayers | "Muscle Injury" | PASS |
| 13 | No de Jong, Christensen, Bardghji | LU missingPlayers | all three listed | PASS |
| 14 | 4-3-3, Rodri at the base, Fermín and Olmo either side | DET homeFormation; avgPos Y Fermín 45.5, Rodri 48.8, Olmo 63.1 | yes | PASS |
| 15 | Front three Adeyemi, Raphinha, Gordon | LU starters | yes | PASS |
| 16 | Matarazzo, 4-4-2 | DET awayManager, awayFormation | yes | PASS |
| 17 | Arrived top on 48 points, five straight wins | SQ pregameForm | position 1, value 48, WWWWW | PASS |
| 18 | 11 v 11 for 37 minutes, then the rest of the first half with ten | red 38 | yes | PASS |
| 19 | 28 of the first 37 minutes tilted Barça's way | momentum.graphPoints minute ≤37, value >0 | 28/37 | PASS |
| 20 | Last 16, from 76' to the whistle, four positive | graphPoints minute ≥76 (incl. 90.5) | 4/16 | PASS |
| 21 | Alt 01: low point -76 at 79' | graphPoints min | 79, -76 | PASS |
| 22 | Alt 01: second half split evenly | minutes 46–90.5 | 23 positive / 23 negative | PASS |
| 23 | Alt 01: goals 1, 5, 51; red line 38 | incidents | yes | PASS |
| 24 | Alt 01: RS strongest spell from 76' | 5-minute sums of graphPoints | 76–80 = -219, lowest window | PASS |

## Act One

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 25 | Olmo → Cubarsí → Koundé → Adeyemi → Rodri → Raphinha | incidents goal 1 footballPassingNetworkAction | same order | PASS |
| 26 | Olmo turned back to Cubarsí | x 60.8 → 46.3 | backwards | PASS |
| 27 | Cubarsí switched it to Koundé | y 67.3 → 41.1, Koundé at y 32.1 | across the pitch | PASS |
| 28 | Adeyemi down the right | y 6.5 (low y = right) | right | PASS |
| 29 | Rodri inside the box near the byline on the right; pass across six-yard box | Rodri x 92.4 y 27.3 → end x 97 y 51 | yes | PASS |
| 30 | Raphinha almost on the goal line; alt "about three metres" | shotmap x 3, y 49 | 3.2 m | PASS |
| 31 | xG 0.86 | shotmap xg 0.8613 | 0.86 | PASS |
| 32 | Alt 05: xGOT 0.99 | xgot 0.9895 | 0.99 | PASS |
| 33 | Took 34 seconds | timeSeconds 34 | 34 | PASS |
| 34 | Rodri assist | incidents assist1 Rodri; isAssist | yes | PASS |
| 35 | Four minutes later, direct free kick | shotmap 286 s, situation free-kick | 4 min 12 s | PASS |
| 36 | Low, left foot, bottom-left corner | bodyPart left-foot; goalMouthLocation low-left | yes | PASS |
| 37 | xG 0.04, xGOT 0.02 | 0.0352 / 0.0237 | 0.04 / 0.02 | PASS |
| 38 | Alt 06: about 33 m | x 24.7, y 19.2 → 25.9 m deep, 20.9 m wide | 33.3 m | PASS |
| 39 | Matarazzo "No estoy nada contento con los primeros minutos" | SW 11 (Noticias de Gipuzkoa headline) | verbatim | PASS (SNIPPET) |
| 40 | Matarazzo called the first goal "muy fácil" | SW 11 (EFE/Infobae) | verbatim fragment | PASS (SNIPPET) |
| 41 | Alt 03: 2.53 v 0.53 at half-time; 2.85 v 0.90 final | stats 1ST/ALL xG; shotmap sums 2.535 / 0.527 | yes | PASS |
| 42 | Before 38': Barça 11 shots, 2.26 xG | shotmap time<38 home | 11, 2.258 | PASS |
| 43 | Before 38': La Real 4 shots, 0.42 | shotmap time<38 away | 4, 0.415 | PASS |
| 44 | First-half final-third entries 46 v 12 | stats 1ST finalThirdEntries | 46/12 | PASS |
| 45 | 12 of 15 first-half shots inside the box | stats 1ST totalShotsInsideBox / totalShots | 12/15 | PASS |
| 46 | Adeyemi 4 shots, 45 minutes, 1.12 xG | LU totalShots 4, minutesPlayed 45, expectedGoals 1.1211 | yes | PASS |
| 47 | 0.62 chance in 26th minute, Remiro saved | shotmap 1513 s, xg 0.619, save | yes | PASS |
| 48 | Raphinha 4 shots, 1.20 xG, two goals | LU 4, 1.1955, 2 | yes | PASS |
| 49 | "between them the two finishers ended level with the model" | 1.1211 + 1.1955 = 2.32 xG, 2 goals | 0.32 below the model, not level | **FAIL (E3)** |
| 50 | Alt 16: Adeyemi 4 shots 1.12; 0.62 saved at 26'; Raphinha 4 for 1.20, two goals, one a 0.04 FK | CD 16 = shotmap | yes | PASS |
| 51 | Adeyemi furthest forward of the starters, on the right | avgPos X 68.6 (next Raphinha 63.1), Y 32.7 | yes | PASS |
| 52 | Raphinha central | Y 50.2 | yes | PASS |
| 53 | Gordon inside-left, a little narrower on average than Olmo | Y 57.2 v Olmo 63.1 | yes | PASS |

## Act Two

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 54 | 38th minute | card red time 38 | 38 | PASS |
| 55 | Gerard Martín at left-back | avgPos Y 85.7; LU D | yes | PASS |
| 56 | Caught Gorrotxategi in the face with his boot; club: "inadvertently" | SW 8 club match report | verbatim | PASS (SNIPPET) |
| 57 | Yellow first, referee to the screen, became a red | SIM varDecision cardUpgrade 37; SW 8 | yes | PASS |
| 58 | 52 minutes plus stoppage time with ten | 90-38 | 52 | PASS |
| 59 | Gorrotxategi did not come out for the second half | incidents sub 46 injury, Herrera for Gorrotxategi | yes | PASS |
| 60 | Archivo VAR, quoted by Goal, "a clear, straight red card" | SW 9 | verbatim | PASS (SNIPPET) |
| 61 | Pedro Martín on COPE's Tiempo de Juego: 15 years, once seen as accidental | SW 9 | paraphrase accurate; no "former referee" | PASS (SNIPPET) |
| 62 | Flick changed nothing until half-time | first home sub at 46 | yes | PASS |
| 63 | Adeyemi off, Cancelo on at half-time | incidents sub 46 | yes | PASS |
| 64 | Cancelo went to the left side | avgPos Cancelo Y 83.0 | yes | PASS |
| 65 | Both sides used six subs, one forced on each | incidents: home 46/63/72/72/82/90; away 46/56/72/79/90/90; injury flags Livaković, Herrera | 6 and 6, one injury each | PASS |
| 66 | Alt 02: steps at 1, 5, 51; red at 38; Livaković for Joan García 63, Herrera for Gorrotxategi 46, both after injuries | incidents | yes | PASS |
| 67 | "In the eight minutes between the red card and half-time" | red at 38'; first half ran to 45+5 (injuryTime length 5; last shot timeSeconds 2992 = 49:52) | about 8 minutes plus 5 of stoppage, about 12–13 minutes of play. The shots counted include 45+4 and 45+5 | **FAIL (E1)** |
| 68 | Barça four more shots, 0.28 xG | shotmap 43 Olmo 0.091, 44 Gordon 0.031, 45 Fermín 0.032, 45+4 Fermín 0.123 | 4, 0.277 | PASS |
| 69 | Through Olmo, Gordon and Fermín twice | same | yes | PASS |
| 70 | La Real two shots, 0.11 | 42 Jon Martin 0.037, 45+5 Turrientes 0.075 | 2, 0.112 | PASS |
| 71 | Alt 08: Adeyemi furthest forward | CD 08 x 68.6 max | yes | PASS |
| 72 | Alt 08: Rodri level with Eric García, about ten metres ahead of Cubarsí | 43.8 v 42.1 (1.8 m); 43.8 − 34.6 = 9.2 → 9.7 m | yes | PASS |
| 73 | Alt 08: Eric García wide on the left of the back line | Y 74.2; leftmost back-line dot in own half on chart (G. Martín's dot is at x 61) | yes | PASS |
| 74 | Alt 08: Gerard Martín's dot covers only his 38 minutes | minutesPlayed 38 | yes | PASS |
| 75 | Alt 08: RS 4-4-2, Sučić and Oyarzabal around halfway | X 58.3, 53.3 | yes | PASS |
| 76 | Eric García well to the left of Cubarsí | Y 74.2 v 45.0 (19.9 m) | yes | PASS |
| 77 | ...and "a few metres higher" | X 42.1 v 34.6 = 7.5 → 7.8 m | 7.8 m. The same draft calls Rodri's 9.7 m gap "about ten metres", so "a few" understates it | **FAIL (E2)** |
| 78 | Gerard Martín beside him for 38 minutes; Cancelo held the touchline all second half | minutes 38; Cancelo Y 83.0, 45 min | yes | PASS |
| 79 | "slid across ... in the eight minutes before the break" | as #67 | same timing error | **FAIL (E1)** |
| 80 | Rodri central, level with Eric García and ahead of Cubarsí | as #72 | yes | PASS |
| 81 | Caption 08: starters, whole 90, including ten-men period | CD 08 note | yes | PASS |

## Charts 08 and 09 (re-rendered) and chart-data

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 82 | CD 08 x/y/points for all 22 starters | SIM averagePositions home/away | exact match, all 22 | PASS |
| 83 | CD 08 shirt, minutes, starter flags | LU shirtNumber, minutesPlayed, substitute | all 22 match | PASS |
| 84 | PNG 08 orientation: higher Y drawn on the left, both teams attack up | G. Martín/Eric left, Koundé right; S. Gómez left, Fort right | correct | PASS |
| 85 | PNG 08 subtitle "Rodri level with Eric García, Adeyemi the furthest forward" | as #71–72 | yes | PASS |
| 86 | PNG 08 footer: 52 minutes with ten; G. Martín 38 minutes | yes | yes | PASS |
| 87 | CD 09: 10 rows (61/39, 2.85/0.90, 20/11, 7/4, 3/1, 42/19, 683/403, 64/41, 6/18, 47/42) | stats ALL ballPossession, expectedGoals, totalShotsOnGoal, shotsOnGoal, bigChanceCreated, touchesInOppBox, accuratePasses, finalThirdEntries, totalTackle, ballRecovery | all match | PASS |
| 88 | PNG 09 bar lengths normalised to the row max | e.g. 39/61 = 64, 0.90/2.85 = 32, 6/18 = 33, 42/47 = 89 | drawn correctly | PASS |
| 89 | PNG 09 subtitle "61% over 90, 59% after the break with ten men" | stats ALL/2ND possession | yes | PASS |
| 90 | Alt 09 (all ten pairs) | as #87 | yes | PASS |

## Act Three

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 91 | Flick: defending like that against 11 "increíble" | SW 3 Flashscore headline | matches headline | PASS (SNIPPET; wording disputed, SW contradiction 9) |
| 92 | Alt 10: possession 65/35, 59/41 | stats 1ST/2ND | yes | PASS |
| 93 | Alt 10: xG 2.53/0.53, 0.32/0.38 | yes | yes | PASS |
| 94 | Alt 10: shots 15/6, 5/5 | yes | yes | PASS |
| 95 | Alt 10: FTE 46/12, 18/29 | yes | yes | PASS |
| 96 | Alt 10: passes 364/196, 372/256 | stats passes | yes | PASS |
| 97 | Alt 10: tackles 3/7, 3/11 | yes | yes | PASS |
| 98 | 59% possession in the second half with ten | 2ND 59 | yes | PASS |
| 99 | 343 passes completed v 232 | 2ND accuratePasses | 343/232 | PASS |
| 100 | Shots five each; xG 0.32 v 0.38 | 2ND | yes | PASS |
| 101 | RS FTE 12 → 29; Barça 46 → 18 | 1ST/2ND | yes | PASS |
| 102 | Barça 32 long balls after the break v 18 before | accurateLongBalls totals 2ND 32, 1ST 18 | yes (attempted) | PASS |
| 103 | La Real 11 tackles in the second half to Barça's three | 2ND totalTackle 3/11 | yes | PASS |
| 104 | Flick: deeper after the red, at times six back, defended as a unit | SW 3 context | paraphrase, not presented as a quote | PASS (SNIPPET) |
| 105 | 51st minute; Raphinha led a quick counter, found Cancelo | incidents goal 51 assist1 Raphinha; SW 15 club "Raphinha led a swift counterattack" | yes (shotmap labels situation "assisted") | PASS |
| 106 | Five minutes into his evening | 3025 s − 2700 s = 5 min 25 s | yes | PASS |
| 107 | Outside the box, right foot, top-right | shotmap x 23.9 (25.1 m), right-foot, high-right | yes | PASS |
| 108 | xG 0.02; alt xGOT 0.07; alt about 27 m | 0.0211; 0.0661; √(25.1² + 8.8²) = 26.6 m | yes | PASS |
| 109 | Two of three goals from chances worth 0.04 or less | 0.035, 0.021 | yes | PASS |
| 110 | Remiro −1.08 goals prevented; xGOT 1.92; three went in | stats goalsPrevented −1.084; expectedGoalsOnTarget 1.92 | 1.92 − 3 = −1.08 | PASS |
| 111 | Alt 04: 20 shots, 15 inside; RS 11, seven outside; Herrera post | stats; shotmap count 20/11; 90+5 post | yes | PASS |
| 112 | 20 v 11 shots; 15 v 4 inside the box | stats ALL | yes | PASS |
| 113 | Visitors' shots mostly from range; their one big chance in the second half | outside 7/11; bigChanceCreated 1ST 0, 2ND 1 | yes | PASS |
| 114 | Joan García off injured at 63'; accidental knee from Cubarsí | incidents 63 injury; SW 7 | yes | PASS (SNIPPET for cause) |
| 115 | RS best spell from 76' | as #24 | yes | PASS |
| 116 | 78' Sučić 0.21 xG, saved by Livaković | shotmap 4629 s, 0.213, save, GK Livaković | yes | PASS |
| 117 | Fifth minute of stoppage time, Herrera hit the post | shotmap 90+5, post | yes | PASS |
| 118 | Livaković three saves, 27 minutes, 0.43 goals prevented | LU saves 3, minutes 27, goalsPrevented 0.434 | yes | PASS |
| 119 | Alt 11: xG, xGOT 1.92/0.47, big chances 3/1, shots 20/11, SoT 7/4, goals 3/0, GP +0.47/−1.08 | stats ALL | yes | PASS |
| 120 | 2.85 v 0.90; three big chances to one; 42 v 19 touches in box | stats ALL | yes | PASS |
| 121 | 2.53/0.53 first half, 0.32/0.38 second | yes | yes | PASS |
| 122 | Six tackles all night to RS's 18 | totalTackle 6/18 | yes | PASS |
| 123 | RS led on only two radar counts, tackles and duel share | CD 12: Barça ahead on possession, SoT, xG, FTE, pass accuracy (92.8 v 89.2 = 683/736, 403/452); RS ahead on tackles 18/6, duels 51/49 | yes | PASS |
| 124 | Alt 12 | CD 12 | matches axes | PASS |

## The Players

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 125 | Rodri 104/108; 120 touches, most on the pitch; four losses | LU; next highest touches Eric García 101 | yes | PASS |
| 126 | Alt 13: ten outfielders with 45+ min; 96.3%; 3 key passes; 0.79 xA; 10 long balls; 57 opposition-half passes | CD 13 set n=10 matches LU minutes; 104/108 = 96.30 | yes | PASS |
| 127 | 10 of 11 long balls; 57 of 59 in opposition half | LU | yes | PASS |
| 128 | Three key passes, a big chance, the assist, 0.79 xA, highest in the match | LU keyPass 3, bigChanceCreated 1, goalAssist 1, xA 0.787 (next Óskarsson 0.29) | yes | PASS |
| 129 | Won all three of his duels | duelWon 3, duelLost 0 | yes | PASS |
| 130 | Alt 18 and midfield paragraph: Fermín 82, 63/66, duels 3 of 4; Olmo 72, 68/72, 5 of 8, off for Pedri 72; Pedri 18, 37/39; Eric García 90, 80/90, 101 touches (second in team), big chance | LU; CD 18 | yes | PASS |
| 131 | Cubarsí 74/75, six clearances, most in the team | LU totalClearance 6 (next Rodri 4) | yes | PASS |
| 132 | Koundé four interceptions | interceptionWon 4 | yes | PASS |
| 133 | RS offside five times, four in second half | stats offsides ALL 5, 2ND 4 | yes | PASS |
| 134 | Raphinha four key passes, most on the pitch; Rodri three | LU keyPass (Guedes 3) | yes | PASS |
| 135 | Alt 14: Rodri 0.79 of team 1.60, almost half; G. Martín 0.24; big chances Rodri, Raphinha, Eric García | CD 14 sum 1.604, share 0.491 | yes | PASS |
| 136 | Gerard Martín second on xA, two key passes worth 0.24 | xA 0.237 second; keyPass 2 | yes | PASS |
| 137 | Alt 15 and paragraph: Raphinha 1.20 xG / 0.05 xA; Adeyemi 1.12 / 0.07; Rodri 0.79 xA, no shots; Raphinha supplied the pass for Cancelo's goal | LU; goal 51 assist1 | yes | PASS |
| 138 | Alt 17: substitute pairs, Livaković three saves v Joan García's one | CD 17; LU saves 3/1 | yes | PASS |
| 139 | Cancelo scored with his only shot on target; lost six of seven duels | LU onTarget 1, goals 1, duelWon 1, duelLost 6 | yes | PASS |
| 140 | Espart 25 of 25 after replacing Raphinha | LU 25/25; sub 72 | yes | PASS |
| 141 | Sučić six shots, four on target, 0.48 xG, 6.9 the visitors' best; Guedes their one big chance; Gorrotxategi lost at half-time | LU; bestPlayers away; Guedes bigChanceCreated 1 | yes | PASS |

## Closing section

| # | Claim | Raw path | Raw value | Result |
|---|---|---|---|---|
| 142 | Recap: two before the sixth minute, 2.26 v 0.42, next 52 minutes, 59% and a third goal; G. Martín misses the derby, minimum one match, Competition Committee; Joan García broken nose, "I think Joan Garcia will need a mask", COPE: not ruled out; Flick's pre-match hope on Lamine; 51 pts from 18, 17 wins, 11 clear, RM game in hand; Espanyol 2 Jan, Sporting Gijón Copa R16 four days later | as above; SW 6, 7, 10, 13; ST (RM 17 played, 40 pts); NX 16462582 2027-01-02, 17625377 2027-01-06 Round of 16 | all match | PASS (press items SNIPPET) |

## Errors and exact fixes

**E1. "Eight minutes" between the red card and half-time (two places).** The red came in the 38th minute, and the first half then ran to 45+5 (injuryTime length 5; the last first-half shot came at 49:52). That is about 8 minutes of regulation plus 5 of stoppage. The shot count in the same sentence includes the 45+4 and 45+5 shots, so "eight minutes" contradicts the draft's own figures.
- Replace: "What happened in the eight minutes between the red card and half-time is the part most people will have forgotten."
  With: "What happened between the red card and half-time, eight minutes plus five of stoppage time, is the part most people will have forgotten."
- Replace: "so the likeliest reading is that he slid across to cover the gap in the eight minutes before the break."
  With: "so the likeliest reading is that he slid across to cover the gap for the rest of the first half."

**E2. Eric García "a few metres higher" than Cubarsí.** averageX 42.1 v 34.6 is a gap of 7.5 units, or 7.8 m. Two lines later the draft calls Rodri's 9.7 m gap "about ten metres", so "a few metres" understates this one.
- Replace: "Eric García played well to the left of Cubarsí and a few metres higher."
  With: "Eric García played well to the left of Cubarsí and about eight metres higher."

**E3. "ended level with the model".** Adeyemi (1.12) plus Raphinha (1.20) is 2.32 xG from eight shots, for two goals. That is 0.32 below the model, not level.
- Replace: "so between them the two finishers ended level with the model."
  With: "so between them the two finishers scored two goals from 2.32 xG, close to what the model expected."

## Not verifiable / notes

- Every press item is SNIPPET in sweep.md, so no quote has been checked against a full page. Flick's "increíble" line matches the Flashscore headline, but the wording varies by outlet (sweep contradiction 9).
- The hidden comment credits "muy fácil" to Noticias de Gipuzkoa. In sweep.md it comes from EFE/Infobae. The prose names no outlet, so the article text is unaffected.
- "Five straight wins": SQ pregameForm WWWWW does not label the competition. The draft no longer says "league", so it stands as written.
- Cancelo's third goal is described as a counter ("on the break", "quick counter"). This rests on the club report's wording (SW 15). The Sofascore shotmap labels the shot situation "assisted", not "fast-break".
- Opinions and readings ("the likeliest reading", "hard to argue with", "the version worth starting from") were not checked as data.
- Visual elements of charts not re-rendered this round (gold rings on the shot map and similar) were taken from the alt texts and chart-data, not re-inspected pixel by pixel. Only PNGs 08 and 09 were viewed.
