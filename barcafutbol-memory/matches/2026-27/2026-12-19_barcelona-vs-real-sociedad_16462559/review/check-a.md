# Check A (data): Barcelona 3-0 Real Sociedad, event 16462559

Checker A, working independently of the writer. Every figure was recomputed in Python from `raw/`. Chart-data was checked against raw, not trusted.
Abbreviations: **SIM** = `raw/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json` items[0]; **LU** = `raw/lineups.json` items[0].lineups; **DET** = `raw/details.json`; **SQ** = `raw/team-2817-squad.json`; **ST** = `raw/standings-TRANSCRIBED.json`; **NX** = `raw/team-2817-nearEvents-nextMatches.json`; **SW** = `review/sweep.md`.

Result: **119 items checked, 6 FAIL.**

## Frontmatter, title, standfirst

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 1 | 3-0, home Barça | DET homeScore/awayScore | 3-0 | PASS |
| 2 | Two goals in five minutes | SIM incidents goal time 1, 5 (timeSeconds 34, 286) | 1', 5' | PASS |
| 3 | Played with ten men | SIM incidents red 38 | Gerard Martín red 38' | PASS |
| 4 | Rodri's 10 / "perfect night" | LU Rodri rating; DET playerOfTheMatchRating | 10 | PASS |
| 5 | Raphinha twice before the clock reached six | SIM shotmap timeSeconds 34, 286 | 0:34, 4:46 | PASS |
| 6 | Gerard Martín sent off on 38 minutes | SIM incidents card red time | 38 | PASS |
| 7 | Cancelo off the bench to finish it | SIM incidents sub 46, goal 51 | yes | PASS |
| 8 | 11 points clear going into 2027 | ST total Barça 51, Real Madrid 40; NX next 2027-01-02 | 51-40 = 11 | PASS |
| 9 | Meta: 52 minutes with ten men | 90-38 | 52 | PASS |
| 10 | Meta: Rodri 104 of 108 passes | LU Rodri accuratePass/totalPass | 104/108 | PASS |

## Intro

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 11 | Last home game of the year | NX next matches 2 Jan (away), 6 Jan (away) | no 2026 home game left | PASS |
| 12 | Lamine Yamal out, muscle injury | LU home missingPlayers; SQ injury | Muscle Injury | PASS |
| 13 | No de Jong, Christensen or Bardghji | LU missingPlayers | all three listed | PASS |
| 14 | 4-3-3: Rodri, Fermín, Olmo; Adeyemi, Raphinha, Gordon | DET homeFormation; LU starters | 4-3-3; Adeyemi/Raphinha/Gordon F | PASS |
| 15 | Matarazzo, 4-4-2 | DET awayManager, awayFormation | yes | PASS |
| 16 | Won last five league games, top on 48 | SQ pregameForm | form WWWWW, value 48, position 1 | PASS |
| 17 | 11v11 for 37 minutes | red at 38 | yes | PASS |
| 18 | 28 of first 37 minutes to Barça | SIM momentum.graphPoints minute<=37, value>0 | 28/37 | PASS |
| 19 | Last 16, from 76', four to Barça | graphPoints minute>=76 (16 points incl. 90.5) | 4/16 | PASS |
| 20 | Alt 01: momentum low point -76 at 79' | graphPoints min | 79, -76 | PASS |
| 21 | Alt 01: second half split evenly | minutes 46-90.5 | 23 positive / 23 negative | PASS |
| 22 | Alt 01: goals at 1, 5, 51; red line 38 | incidents | yes | PASS |

## Act One

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 23 | Olmo → Cubarsí → Koundé → Adeyemi → Rodri → Raphinha | SIM incidents goal 1 footballPassingNetworkAction | same order | PASS |
| 24 | Olmo "turned back" to Cubarsí | coordinates x 60.8 → 46.3 | backwards | PASS |
| 25 | Adeyemi down the right | Adeyemi y 6.5 (low y = right) | right | PASS |
| 26 | Rodri inside the box near the byline on the right | Rodri x 92.4, y 27.3 | inside box, right | PASS |
| 27 | Raphinha almost on the goal line, ~3 m (alt) | goal x 97 / shotmap x 3 | about 3.2 m | PASS |
| 28 | xG 0.86 | SIM shotmap Raphinha 1' xg | 0.861 | PASS |
| 29 | Alt 05: after 34 seconds; xGOT 0.99 | shotmap timeSeconds, xgot | 34; 0.989 | PASS |
| 30 | Rodri assist | incidents assist1 | Rodri | PASS |
| 31 | Four minutes later, again | 1' → 5' | yes | PASS |
| 32 | Direct free kick, low, left foot, bottom-left | shotmap 5' situation/bodyPart/goalMouthLocation | free-kick, left-foot, low-left | PASS |
| 33 | xG 0.04, xGOT 0.02 | shotmap | 0.035, 0.024 | PASS |
| 34 | Alt 06: about 33 m | shotmap x 24.7, y 19.2 → 33.3 m | 33.3 | PASS |
| 35 | Remiro in goal | shotmap goalkeeper / LU away GK | Álex Remiro | PASS |
| 36 | Matarazzo "No estoy nada contento con los primeros minutos" | SW item 11 (Noticias de Gipuzkoa headline) | matches | PASS (SNIPPET) |
| 37 | Matarazzo called first goal "muy fácil" | SW item 11 (EFE via Infobae, not Gipuzkoa) | matches | PASS (prose names no outlet; the writer's src comment is wrong) |
| 38 | 2-0 in five minutes, 32 minutes left in act | 37-5 | 32 | PASS |
| 39 | Alt 03: 2.53 vs 0.53 at HT; 2.85 vs 0.90 final; red line 38 | shotmap sums by half | 2.5328/0.5273; 2.8548/0.9030 | PASS |
| 40 | Before 38': Barça 11 shots, 2.26 xG | shotmap home time<38 | 11, 2.2574 | PASS |
| 41 | Before 38': La Real 4 shots, 0.42 | shotmap away time<38 | 4, 0.4152 | PASS |
| 42 | First-half final-third entries 46 v 12 | SIM statistics 1ST finalThirdEntries | 46/12 | PASS |
| 43 | 12 of 15 first-half shots inside the box | statistics 1ST totalShotsInsideBox / totalShotsOnGoal; recomputed from coordinates too | 12/15 | PASS |
| 44 | Adeyemi 4 shots, 45 min, 1.12 xG | LU; shotmap sum | 4, 45, 1.1211 | PASS |
| 45 | Adeyemi 0.62 at 26', saved by Remiro | shotmap 26' save | 0.619 save | PASS |
| 46 | Adeyemi no goal | LU goals 0 | 0 | PASS |
| 47 | Raphinha 4 shots, 1.20 xG, 2 goals | LU; shotmap | 4, 1.1955, 2 | PASS |
| 48 | Alt 16 (same figures) | shotmap | as above | PASS |
| 49 | Adeyemi furthest forward of starters, on the right | averagePositions home averageX/Y | 68.6/32.7, highest X | PASS |
| 50 | Raphinha central | 63.1/50.2 | central | PASS |
| 51 | Gordon drifting in from the left | 58.5/57.2 | left of centre | PASS |

## Act Two

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 52 | 38th minute; Gerard Martín at left-back | incidents red 38; avg Y 85.7 | yes | PASS |
| 53 | Boot to Gorrotxategi's face, "inadvertently" (club) | SW item 8 | club wording | PASS (SNIPPET) |
| 54 | Shown yellow, referee to the screen, upgraded to red | SW item 8; SIM varDecision cardUpgrade 37 | yes | PASS |
| 55 | 52 minutes plus stoppage time with ten | 90-38 | 52 | PASS |
| 56 | Gorrotxategi did not come out for the second half | incidents sub 46 injury true | yes | PASS |
| 57 | Archivo VAR via Goal: "a clear, straight red card" | SW item 9 | matches | PASS |
| 58 | "the former referee Pedro Martín" on COPE | SW item 9 | SW names him as a COPE (Tiempo de Juego) analyst. It does not call him a former referee | **FAIL (E4)** |
| 59 | Pedro Martín: contact like this used to be treated as accidental | SW item 9 quote | consistent | PASS |
| 60 | No change until half-time, then Cancelo for Adeyemi | incidents first home sub 46 | yes | PASS |
| 61 | Cancelo went to the left | avg Y 83.0 | left | PASS |
| 62 | "Barça had used five substitutes, one of them forced" | SIM incidents substitution isHome true | **six**: Cancelo 46, Livaković 63 (injury), Pedri 72, Espart 72, Jesus 82, Gavi 90 | **FAIL (E1)** |
| 63 | Real Sociedad six | incidents isHome false | 6 (Herrera 46 injury, Óskarsson 56, Zakharyan 72, Díaz 79, Aguirre 90, Aramburu 90) | PASS |
| 64 | Alt 02: steps at 1, 5, 51; red 38; Livaković for García 63 and Herrera for Gorrotxategi 46 marked as injuries | incidents | yes | PASS |
| 65 | 38'-HT: Barça 4 shots, 0.28 xG (Olmo, Gordon, Fermín ×2) | shotmap 43, 44, 45, 45+4 | 4, 0.2754 | PASS |
| 66 | 38'-HT: La Real 2 shots, 0.11 | shotmap 42, 45+5 | 2, 0.1122 | PASS |
| 67 | Alt 08: Adeyemi furthest forward | avgX | 68.6 max | PASS |
| 68 | Alt 08: "Rodri level with his centre-backs" | avgX Rodri 43.8, Eric 42.1, Cubarsí 34.6 | about 9.7 m ahead of Cubarsí | **FAIL (E6)** |
| 69 | Alt 08: Eric García wide left of the back line | Y 74.2 | yes | PASS |
| 70 | Alt 08: Gerard Martín's dot covers 38 minutes | LU minutesPlayed 38 | 38 | PASS |
| 71 | Alt 08: RS 4-4-2, Sučić and Oyarzabal around halfway | DET; avgX 58.3, 53.3 | yes | PASS |
| 72 | Eric García wider/further left than Cubarsí | Y 74.2 vs 45.0 | yes | PASS |
| 73 | Rodri central, close to the centre-backs | 43.8/48.8 | yes | PASS |
| 74 | Sučić and Oyarzabal are the two strikers (F) | LU position F | F, F | PASS |

## Act Three

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 75 | Flick: "Defender así contra 11 ha sido increíble" | SW item 3 Flashscore headline | matches (SW contradiction 9: Infobae has different wording) | PASS (SNIPPET, flagged) |
| 76 | Alt 10: possession 65-35 / 59-41; xG 2.53-0.53 / 0.32-0.38; shots 15-6 / 5-5; F3 46-12 / 18-29; passes 364-196 / 372-256; tackles 3-7 / 3-11 | statistics 1ST/2ND | all match | PASS |
| 77 | 59% possession in the second half | 2ND ballPossession | 59 | PASS |
| 78 | Second-half accurate passes 343 v 232 | 2ND accuratePasses | 343/232 | PASS |
| 79 | Shots five each; xG 0.32 v 0.38 | 2ND | 5/5; 0.32/0.38 | PASS |
| 80 | RS final-third entries 12 → 29; Barça 46 → 18 | 1ST/2ND | yes | PASS |
| 81 | Barça 32 long balls after the break, 18 before | accurateLongBalls homeTotal 2ND 32, 1ST 18 | 32/18 | PASS |
| 82 | RS 11 tackles v Barça 3, second half | 2ND totalTackle | 3/11 | PASS |
| 83 | 51', Raphinha to Cancelo | incidents goal 51 assist1 | Raphinha | PASS |
| 84 | "six minutes into his evening" | shotmap timeSeconds 3025 = 50:25; came on at 45:00 | 5 min 25 s | **FAIL (E5)** |
| 85 | Outside the box, right foot, top-right | shotmap x 23.9 (25.1 m), right-foot, high-right | yes | PASS |
| 86 | xG 0.02 | 0.0211 | 0.02 | PASS |
| 87 | Two of three goals from chances of 0.04 or less | 0.035, 0.021 (third 0.861) | 2 of 3 | PASS |
| 88 | Alt 07: about 27 m; xGOT 0.07 | 26.6 m; 0.066 | PASS | PASS |
| 89 | Remiro -1.08 goals prevented | statistics ALL goalsPrevented away; LU Remiro | -1.084 | PASS |
| 90 | Barça xGOT 1.92, three went in | statistics ALL expectedGoalsOnTarget | 1.92; 1.92-3 = -1.08 | PASS |
| 91 | Alt 04: 20 shots, 15 inside; RS 11, 7 outside; Herrera post; three goals ringed | statistics ALL; shotmap | 20/15; 11/7; post 90+5 | PASS |
| 92 | 20 v 11 shots, inside the box 15 v 4 | statistics ALL | yes | PASS |
| 93 | RS's one big chance came in the second half | bigChanceCreated away 1ST 0, 2ND 1 | yes | PASS |
| 94 | Joan García off injured 63', replaced by Livaković | incidents sub 63 injury true | yes | PASS |
| 95 | Accidental knee to the face from Cubarsí | SW item 7 | yes | PASS (SNIPPET) |
| 96 | RS's best spell from 76' | momentum 76-86 all negative | yes | PASS |
| 97 | 78' Sučić 0.21, saved by Livaković | shotmap 78 save 0.213 | yes | PASS |
| 98 | Herrera hit the post in the fifth minute of stoppage time | shotmap 90+5 post | yes | PASS |
| 99 | Livaković 3 saves, 27 minutes, 0.43 GP | LU | 3, 27, 0.434 | PASS |
| 100 | Alt 11: xG 2.85-0.90, xGOT 1.92-0.47, big chances 3-1, shots 20-11, on target 7-4, goals 3-0, GP +0.47 / -1.08 | statistics ALL; DET | all match | PASS |
| 101 | 42 v 19 touches in the box; 2.53/0.53 and 0.32/0.38 | statistics | yes | PASS |

## Players

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 102 | Rodri 104/108, 120 touches (most on the pitch), lost possession 4 | LU (both teams) | 104/108, 120 (next highest Eric 101), 4 | PASS |
| 103 | Alt 13: set of 10 outfielders with 45+ min; 104, 96.3%, 120, 3 KP, 0.79 xA, 10 LB, 57 opp-half; "most at or near the top" | LU; chart-data 13 percentiles recomputed | values match; 7 of 10 metrics at ≥75th percentile | PASS |
| 104 | 10 of 11 long balls; 57 of 59 opposition-half passes | LU | 10/11; 57/59 | PASS |
| 105 | 3 key passes, 1 big chance created, assist, 0.79 xA highest in the match | LU (next highest: Óskarsson 0.29, Guedes 0.28) | yes | PASS |
| 106 | Rodri won all three duels | duelWon 3, duelLost 0 | yes | PASS |
| 107 | Alt 18: Rodri, Fermín, Olmo, Pedri, Eric figures | LU | all match | PASS |
| 108 | Fermín 63/66, duels 3 of 4; Olmo 68/72, duels 5 of 8, off for Pedri 72'; Pedri 18 min, 37/39 | LU; incidents | yes | PASS |
| 109 | Eric García second-most touches in the team, 101; created a big chance | LU | yes | PASS |
| 110 | Cubarsí 74/75, 6 clearances (most in the team); Koundé 4 interceptions | LU | yes | PASS |
| 111 | RS offside 5 times, 4 in the second half | statistics offsides | 5; 2ND 4 | PASS |
| 112 | Raphinha 4 key passes, most on the pitch; Rodri 3 | LU both teams (Guedes 3) | yes | PASS |
| 113 | Alt 14: Rodri 0.79 xA ≈ half of team's 1.60; Raphinha 4 KP; Gerard Martín 0.24 xA in 38'; big chances Rodri, Raphinha, Eric García | LU sum 1.604; share 49% | yes | PASS |
| 114 | Gerard Martín 2 key passes, 0.24 xA | LU | 2, 0.237 | PASS (note: Eric García and Adeyemi also had 2 key passes) |
| 115 | Creator/finisher paragraph: "Raphinha was both … the only Barça player with meaningful numbers on both axes … Adeyemi high on finishing, low on creation" | LU expectedAssists; chart 15 | Raphinha xA **0.050**, lower than Adeyemi 0.065, Olmo 0.069, Gordon 0.106, Fermín 0.116 and Gerard Martín 0.237. Chart 15 puts Raphinha in the "Finisher" corner, and its subtitle reads "Raphinha and Adeyemi the finishers" | **FAIL (E2)** |
| 116 | Alt 15: Raphinha 1.20 xG; Adeyemi 1.12 with little creation; Rodri 0.79 xA, no shots; Gerard Martín 0.24 | LU | yes | PASS |
| 117 | Alt 17 + prose: six pairs; Cancelo goal; Livaković 3 saves v García 1; Cancelo only shot on target, 45 min, duels 1-6; Espart 25/25 | LU; incidents | yes | PASS |
| 118 | Sučić 6 shots, 4 on target, 0.48 xG, 6.9 (visitors' best); Guedes created RS's big chance; Gorrotxategi injured at HT | shotmap; LU; bestPlayers away | 6, 4, 0.477, 6.9; Guedes 1 | PASS |
| 119 | Barça 6 tackles v 18. Alt 09: 61-39, 2.85-0.90, 20-11, 7-4, 3-1, 42-19, 683-403, 64-41, 6-18, 47-42 | statistics ALL | all match | PASS |
| 120 | Radar prose: La Real competed on "tackles, interceptions and aerial duels" | chart-data 12 / PNG axes | the radar has Possession, Shots on target, xG, Final-third entries, Tackles, Duel win %, Pass accuracy. It has **no interceptions or aerial duel axes**. (The raw values, interceptions 7-5 and aerials 5-3, are correct but are not on the chart.) | **FAIL (E3)** |
| 121 | Alt 12: Barça ahead on "possession, xG, shots, passing accuracy and big chances"; RS tackles 18-6, duels 51-49 | chart-data 12 | there is no "shots" axis (only shots on target) and no big chances axis. The final-third axis is left out | **FAIL (E3)** |

## Ending

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 122 | 2.26 v 0.42 before the red | shotmap | as above | PASS |
| 123 | Ten men kept 59% and scored a third | 2ND; goal 51 | yes | PASS |
| 124 | Gerard Martín expected to miss the derby; minimum one-match ban awaiting the Competition Committee | SW item 10 | yes | PASS (SNIPPET) |
| 125 | Joan García broken nose; "I think Joan Garcia will need a mask"; COPE says he is not ruled out | SW items 6, 7 | yes | PASS (SNIPPET) |
| 126 | Flick hoped before the game that Lamine would be available against Espanyol | SW item 13 | pre-match quote | PASS |
| 127 | 51 points, 18 games, 17 wins; Real Madrid 11 behind with a game in hand | ST | 51/18/17; RM 40 from 17 | PASS |
| 128 | At Espanyol 2 January; Sporting Gijón, Copa round of 16, four days later | NX | 2027-01-02; 2027-01-06 Round of 16 | PASS |

(The rows run past 119 because some claims were split into more than one row. The chart-data checks are in the section below.)

## Chart-data vs raw

| Chart | Check | Result |
|---|---|---|
| 01 | points_plotted == raw graphPoints (92); phase stats 28/37, 4/9, 23/46; peak -76 at 79 | PASS |
| 02 | 3 goals, red 38, 12 subs (6 per side), injury flags 46 RS and 63 Barça | PASS (the chart itself shows six Barça subs, which contradicts the prose) |
| 03 | 20 + 11 shots; sums 2.8548 / 0.903; goals at 1, 5, 51 | PASS |
| 04 | 31 shots (20/11), 3 goals, inside-box 15/4 | PASS |
| 05-07 | xG/xGOT/body/location/timeSeconds/distance match shotmap & incidents | PASS |
| 08 | all averageX/Y identical to raw | PASS |
| 09, 10, 11, 12 | every row equals statistics ALL/1ST/2ND; pass accuracy 92.8/89.2 recomputed | PASS |
| 13 | set values equal LU; percentiles recomputed (95, 75, 95, 85, 95, 95, 95, 75, 45, 25) | PASS |
| 14 | xA/KP/BCC equal LU; team xA 1.604; Rodri share 0.4909 | PASS |
| 15 | all 15 players' xA/xG equal LU | PASS (data correct; the prose contradicts it, E2) |
| 16 | shots/xg/outcomes equal shotmap | PASS |
| 17 | 6 pairs equal incidents + LU | PASS |
| 18 | values equal LU (incl. ballRecovery) | PASS |
| 19 | 3-0, HT 2-0, scorers, red 38 VAR, xG 2.85/0.90, 20 shots, 61% | PASS |

## Errors and exact fixes

1. **E1, substitutions (Act Two, paragraph 2).** Barça made six substitutions, not five: Cancelo 46, Livaković 63 (injury), Pedri 72, Espart 72, Jesus 82, Gavi 90 (SIM incidents). The bench-impact alt text and chart 02 already show six.
   Replace: "By the end Barça had used five substitutes, one of them forced, and Real Sociedad six."
   With: "By the end both sides had used six substitutes, one of them forced on each side."

2. **E2, creator/finisher paragraph.** Raphinha's xA is 0.05, lower than Adeyemi's 0.07, and chart 15 places him in the "Finisher" corner. He is not high on both axes.
   Replace: "Usually the creators and the finishers in a side are different people. Raphinha was both."
   With: "Usually the creators and the finishers in a side are different people, and on expected assists Barça's were."
   Replace: "He is the only Barça player with meaningful numbers on both axes: 1.20 xG from his shots and a goal assist on top. Adeyemi is high on the finishing axis and low on creation; Rodri is the reverse."
   With: "Raphinha and Adeyemi sit together in the finishers' corner, on 1.20 and 1.12 xG with almost no expected assists (0.05 and 0.07); Rodri is the reverse, on 0.79 xA with no shots. The chart undersells Raphinha's creative side: his four key passes were low-value on the model, but one of them was the pass for Cancelo's goal."
   Also change the lead-in "Raphinha made four key passes, more than anyone else on the pitch, as well as scoring twice." It is correct and can stay.

3. **E3, team radar (prose and alt).** The radar has no interceptions, aerial duel or big chances axes, and no plain "shots" axis.
   Replace: "show where La Real did compete: tackles, interceptions and aerial duels, the measures of a side without the ball."
   With: "show where La Real did compete: tackles and duels, the measures of a side without the ball."
   Replace alt: "Team radar, Barcelona against Real Sociedad: Barcelona ahead on possession, xG, shots, passing accuracy and big chances; Real Sociedad ahead on tackles, 18 to 6, and duels won, 51 to 49 percent"
   With: "Team radar, Barcelona against Real Sociedad: Barcelona ahead on possession, xG, shots on target, final-third entries and passing accuracy; Real Sociedad ahead on tackles, 18 to 6, and duels won, 51 to 49 percent"

4. **E4, Pedro Martín described as "former referee".** sweep.md does not support this. It names him only as a COPE (Tiempo de Juego) analyst.
   Replace: "while the former referee Pedro Martín argued on COPE that"
   With: "while Pedro Martín argued on COPE's Tiempo de Juego that"

5. **E5, Cancelo's minutes before the goal.** The goal came at 50:25 (timeSeconds 3025). He came on at the restart (45:00), so he had been on for 5 min 25 s.
   Replace: "Cancelo, six minutes into his evening,"
   With: "Cancelo, five minutes into his evening,"

6. **E6, chart 08 alt text.** Rodri's averageX of 43.8 is level with Eric García (42.1) and Koundé (43.3), but about 9.7 m ahead of Cubarsí (34.6).
   Replace (alt): "Rodri level with his centre-backs"
   With: "Rodri level with Eric García and about ten metres ahead of Cubarsí"

## Not verifiable / notes

- All press items are SNIPPET (sweep.md). Flick's "increíble" line has conflicting wording across outlets (sweep contradiction 9). The quote matches the Flashscore headline as worded.
- The writer's hidden comment credits "muy fácil" to Noticias de Gipuzkoa. In sweep.md it comes from EFE/Infobae. The prose names no outlet, so the article text is unaffected.
- "Natural right-back" (Cancelo) is not in the raw files or sweep.md: LU lists him only as "D". It is general knowledge and could not be verified from the files.
- "Won their last five league games": pregameForm WWWWW is taken as league form. The file does not label the competition.
- "The third name is the surprising one" (Gerard Martín, 2 key passes): Eric García and Adeyemi also had 2 key passes. On xA, Gerard Martín is second, not third. The line is ambiguous but not wrong as written.
- Opinions ("La Real's most dangerous player", "a 10 is not something any model hands out often") were not checked.
