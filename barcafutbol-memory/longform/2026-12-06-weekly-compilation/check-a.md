# Check A (data): weekly compilation, 6 Dec 2026

Checker A, independent of the writer. Every figure was taken from raw/*.json with my own Python (`python3 -I`), not from notes.md or the src comments. Every article was opened with apify/web-fetch on 5 Dec 2026 at about 23:44 UTC. WebFetch could not reach any of the five hosts. draft.md was not edited.

## Event IDs

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 1 | Barça 2-1 Atlético = 16462558, LaLiga, 2 Dec 2026 | raw/atleti_details.json items[0] | id 16462558, LaLiga, 2026-12-02, FC Barcelona 2-1 Atlético Madrid, Spotify Camp Nou | PASS |
| 2 | Barça 4-1 Celta = 16462494, LaLiga, 5 Dec 2026 | raw/celta_details.json items[0] | id 16462494, LaLiga, 2026-12-05, FC Barcelona 4-1 Celta Vigo | PASS |
| 3 | The lineups and statistics files belong to the same Atlético run | raw/runs.md | vf3vRxgJW8xJHTHc7 / 8JNgXD9S315ZzRWPd for all three Atlético files | PASS |
| 4 | The Celta lineups file belongs to the Celta run | raw/runs.md | 1PEZMttQxugLbGPqj / m96txS3b2OTChyAlR | PASS |

## Headline, standfirst, intro

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 5 | Barça beat Atlético and Celta in one week | both details files | 2-1 (2 Dec), 4-1 (5 Dec) | PASS |
| 6 | Standfirst: "a hamstring" | The Athletic page | "minor right hamstring injury" | PASS |
| 7 | Standfirst: back four made of centre-backs | atleti_lineups home[1-4] | Koundé, Cubarsí, E. García, G. Martín all position D | PASS |
| 8 | Simeone in the Camp Nou press room, "a winter without him" | The Athletic page | post-match press conference; "out until after the Christmas break" | PASS |

## Section 1: The Athletic (16462558)

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 9 | Headline "Barcelona without Lamine Yamal? It doesn't bear thinking about" | page | exact (the page uses a curly apostrophe) | PASS |
| 10 | Author Pol Ballús, The Athletic | page | Pol Ballús | PASS |
| 11 | Date 3 December 2026 | page | datePublished 2026-12-03T05:12:45Z | PASS |
| 12 | Hancko croqueta, Grimaldo nutmeg, Koke challenge | page | all present | PASS |
| 13 | Grimaldo tackle, shout to the bench, Adeyemi on | page + atleti_lineups home[11] | Adeyemi sub, 28 min (62 + 28 = 90) | PASS |
| 14 | Raphinha, Pedri, Olmo as the alternatives; "normal" to shape a team around him | page | present | PASS |
| 15 | Quote: "We made the right decision by taking Lamine off." | page | word for word | PASS |
| 16 | Quote: "I'd like to have, just for a tiny bit, like 20 minutes, Lamine Yamal in my team." | page | word for word | PASS |
| 17 | Quote: "This is his team, and without him it would clearly be a worse place." | page | word for word | PASS |
| 18 | Lamine 62 minutes | atleti_lineups home[7].minutesPlayed | 62 | PASS |
| 19 | 14 take-ons | home[7].totalContest | 14 | PASS |
| 20 | won 7 | home[7].wonContest | 7 | PASS |
| 21 | Next highest are Gordon and Raphinha with 5 each | home[9], home[10].totalContest | 5, 5 (Olmo 3, Adeyemi 3, others 0-1) | PASS |
| 22 | Match's top rating 8.2 | atleti_details playerOfTheMatchRating; maximum over all players | 8.2 (next highest 7.5, Rodri and Oblak) | PASS |
| 23 | xG 0.23 | home[7].expectedGoals | 0.2326 | PASS |
| 24 | xG on target 0.64 | home[7].expectedGoalsOnTarget | 0.6372 | PASS |
| 25 | xG compared with xGOT for the same player and shots (like for like) | same object | 3 shots, 2 on target | PASS |
| 26 | "Half of those take-ons failed" | 7/14 | 50.0% (recomputed) | PASS |

## Section 2: SPORT (16462558)

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 27 | Headline | page | "El agujero negro del Barça de Flick ante el Atlético de Madrid" | PASS |
| 28 | Natan Cabana Berrocal, SPORT | page | author Natan Cabana Berrocal | PASS |
| 29 | Date 1 December 2026 | page | 2026-12-01T10:39+01:00 | PASS |
| 30 | The move used from the very first meeting, seen in nearly all meetings | page | "desde el primer partido"; missing in only 3 of 11 meetings | PASS |
| 31 | Most Atlético goals came down the same side | page | 11 of 18 from the move, 9 of them down Barça's left | PASS |
| 32 | Balde and Cancelo named; "talón de Aquiles" | page | both named; "Talón de Aquiles" in the pull-quote | PASS |
| 33 | Flick has the better head-to-head | page | 7 wins, 1 draw, 3 losses | PASS |
| 34 | Quote: "una especie de agujero negro" | page | "Una especie de agujero negro que el Atlético explota sistemáticamente cuando lo necesita para ganar." | PASS |
| 35 | "The next night" / "on Wednesday" | SPORT 1 Dec; match 2 Dec (Wednesday) | consistent | PASS |
| 36 | Atlético xG 0.57 | atleti_statistics ALL g0 i2 awayValue | 0.57 | PASS |
| 37 | Atlético 1 big chance | g0 i3 (key bigChanceCreated, team "Big chances") awayValue | 1 | PASS |
| 38 | 0 through balls completed | g2 i2 accurateThroughBall awayValue | 0 | PASS |
| 39 | 13 crosses | g3 i5 accurateCross awayTotal | 13 | PASS |
| 40 | 3 found a teammate | g3 i5 awayValue | 3 (23%) | PASS |

## Section 3: El Debate (16462558)

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 41 | Headline | page | exact | PASS |
| 42 | Juan Vallaure, El Debate, 5 December 2026 | page | 2026-12-05 04:30 CET | PASS |
| 43 | Flick cited Cruyff at the press conference; match "the next night" | page | "Un día después de estas palabras" | PASS |
| 44 | Koundé right, Martín left, E. García and Cubarsí centre, Cancelo on the bench | page + atleti_lineups | Cancelo home[14] is a substitute | PASS |
| 45 | Cancelo exposed at the Metropolitano "a few weeks ago" | page | "tres semanas atrás" | PASS |
| 46 | Lamine pressed and covered the right flank | page | present | PASS |
| 47 | Not the most gifted on the ball; left-footed centre-back talk for January | page | present | PASS |
| 48 | First-choice back four for the big nights, injuries permitting | page | present | PASS |
| 49 | Flick quote «Tiene una mentalidad increíble, ... orgulloso de él». | page | word for word, including the « » marks | PASS |
| 50 | Martín won 6 duels | home[4].duelWon | 6 | PASS |
| 51 | lost 4 | home[4].duelLost | 4 | PASS |
| 52 | won 2 of 2 tackles | wonTackle / totalTackle | 2 / 2 | PASS |
| 53 | 5 clearances | home[4].totalClearance | 5 | PASS |
| 54 | Team 31 clearances (same stat as Martín's) | statistics g5 i4 homeValue | 31 | PASS |
| 55 | 4 long balls, 0 completed | totalLongBalls / accurateLongBalls | 4 / 0 | PASS |
| 56 | Rating 6.7 | home[4].rating | 6.7 | PASS |

## Section 4: Ara (16462558)

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 57 | Headline | page og:title | exact | PASS |
| 58 | Xavi Hernández Navarro, Ara | page | author | PASS |
| 59 | Date 3 December 2026 | page | Displayed byline 03/12/2026 00:10 (the update time). datePublished is 2026-12-02 23:32 CET (22:32 UTC). | PASS (see advisory A2) |
| 60 | Four short parts | page | For the big days / The Lamine Yamal moment / The differential factor / A big hug, Julián | PASS |
| 61 | Cautious four kept for spring | page | "between March and April" | PASS |
| 62 | Barrios as the playmaker; "differential talent" | page | present | PASS |
| 63 | Lamine handed the penalty to Raphinha | page; atleti_lineups | Lamine penaltyWon 1; Raphinha goals 1 | PASS |
| 64 | Quote "Better to stop now than later." | page | word for word | PASS |
| 65 | Quote "the baton of Pedri and the broom of Rodri." | page | word for word | PASS |
| 66 | Ara labels the text an unverified translation | page | "Unverified translation" | PASS |
| 67 | Julián Álvarez applauded before kick-off | page | present | PASS |
| 68 | Rodri 76 of 80 passes | home[5].accuratePass / totalPass | 76 / 80 | PASS |
| 69 | 95% | recomputed 76/80 | 95.0% | PASS |
| 70 | 80 minutes | home[5].minutesPlayed | 80 | PASS |
| 71 | Highest-rated Barça starter bar Lamine, 7.5 | starters' ratings | Rodri 7.5; next are Olmo and Raphinha at 7.2 | PASS |
| 72 | Pedri 10 recoveries against Rodri's 5 | ballRecovery home[6] / home[5] | 10 / 5 | PASS |
| 73 | Pedri 12.24 km | home[6].kilometersCovered | 12.24 | PASS |
| 74 | Pedri 91 touches, the most of any Barça midfielder; Rodri 90 | touches | 91 / 90 (Olmo 58; Eric García, a defender, 98) | PASS |
| 75 | Pedri rating 6.8 | home[6].rating | 6.8 | PASS |

## Section 5: La Vanguardia (16462494)

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 76 | Headline | page | exact | PASS |
| 77 | Roberto Rodríguez, La Vanguardia, 5 December 2026 | page | 05/12/2026 23:08 | PASS |
| 78 | Match on 5 December | celta_details date | 2026-12-05 | PASS |
| 79 | Quote "Huérfano de Lamine Yamal" | page | word for word | PASS |
| 80 | Fermín short of space, Gabriel Jesus a gear short, answers found on the wings | page + celta_lineups | both started (home[5], home[9]) | PASS |
| 81 | Martín, Pedri, Olmo and Raphinha rested | page + celta_lineups | all four substitutes (home[11-14]) | PASS |
| 82 | Gavi scored a curler from the edge of the box | page + home[7].goals | 1 | PASS |
| 83 | Gordon scored | home[10].goals | 1 | PASS |
| 84 | Raphinha 2 goals off the bench | home[12].goals, substitute | 2, substitute = true | PASS |
| 85 | Adeyemi against Marcos Alonso; Rodríguez calls him the best player on the pitch | page | "el mejor del partido" | PASS |
| 86 | Adeyemi is German | home[8].player.country | Germany | PASS |
| 87 | First exam passed, City a different story | page | present | PASS |
| 88 | Adeyemi 6 key passes | home[8].keyPass | 6 | PASS |
| 89 | 2 big chances created (bigChanceCreated, not bigChanceMissed, which is also 2) | home[8].bigChanceCreated | 2 | PASS |
| 90 | 1 assist | home[8].goalAssist | 1 | PASS |
| 91 | Raphinha match award 8.4 | celta_details POTM | Raphinha 8.4 | PASS |
| 92 | Adeyemi rating 7.4 (compared rating with rating, like for like) | home[8].rating | 7.4 | PASS |
| 93 | 4 shots | home[8].totalShots | 4 | PASS |
| 94 | 1.13 xG | home[8].expectedGoals | 1.1257 | PASS |
| 95 | 0 goals | home[8].goals | 0 | PASS |

## Closing line, notes.md, compliance

| # | Claim | Source | Raw value | Result |
|---|---|---|---|---|
| 96 | City on Tuesday night in Barcelona, Wednesday morning in Sydney | calendar.json 16938782 | 2026-12-08T20:00Z = Tue 21:00 CET = Wed 9 Dec 07:00 AEDT | PASS |
| 97 | meta_description: Barça 2-1 Atlético, Barça 4-1 Celta; outlets listed | details files, pages | correct | PASS |
| 98 | custom_excerpt (baton, broom, four centre-backs, Simeone's route) | pages | supported | PASS |
| 99 | Rounds R23 (brought forward) and R15 | details files | round 23, round 15 | PASS |
| 100 | Sofascore not named in draft.md (body, headline, standfirst, comments) | grep | 0 hits (notes.md only, in the internal flags for Dev) | PASS |
| 101 | No @DKostanjsak, @NealGardner_ or @RobyPoto | grep draft.md and notes.md | 0 hits | PASS |

## Count

Checked: 101. Passed: 101. Failed: 0.

## Open errors

None on data, attribution or quotes.

## Advisories (not data errors; the editor decides)

- **A1, copy typo:** Section 1 reads "It it earned him the match's top rating". Fix: change it to "It earned him the match's top rating".
- **A2, Ara date:** the page byline shows 03/12/2026 00:10, which is the update time. Ara's datePublished is 2 Dec 2026 23:32 CET. "3 December 2026" matches what readers see on the page. If the house rule is the original publication time, change it to "2 December 2026".
- **A3, Lamine finishing:** "The finishing made the difference" is supported by the numbers (0.23 xG, 0.64 xGOT, 1 goal). Note that the penalty he won was scored by Raphinha, so the 0.23 xG covers only Lamine's own 3 shots, which is correct.
