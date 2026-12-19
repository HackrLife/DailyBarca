# Checker A (data): thread check, Barcelona 3-0 Real Sociedad (event 16462559)

Thread: `review/thread-posts.json` (7 posts). Raw paths are relative to `raw/`; `S` = `statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json` `items[0]`, `L` = `lineups.json` `items[0].lineups`, `D` = `details.json` `items[0]`, `T` = `standings-TRANSCRIBED.json`, `N` = `team-2817-nearEvents-nextMatches.json` `items`. All derived figures were recomputed in Python from the raw files.

## Items checked

| # | Post | Claim | Raw source | Raw value | Verdict |
|---|---|---|---|---|---|
| 1 | 1 | Barcelona 3-0 Real Sociedad | D.homeTeam/awayTeam/homeScore/awayScore | FC Barcelona (home) 3, Real Sociedad 0, finished | PASS |
| 2 | 1 | Two goals in the first five minutes | S.incidents goal; S.shotmap timeSeconds | goals at 1' (34 s) and 5' (286 s = 4:46) | PASS |
| 3 | 1 | Red card in the 38th | S.incidents card red | Gerard Martín, time 38, not rescinded | PASS |
| 4 | 1 | 52 minutes with ten men | 90 - 38 | 52 (regulation minutes only; with 5+5 added minutes the real span was longer) | PASS (note) |
| 5 | 1 | 59% of the ball after the break | S.statistics[2ND].ballPossession | 59% v 41% | PASS |
| 6 | 1 | Rodri 104 of 108 passes | L.home Rodri accuratePass/totalPass | 104/108 | PASS |
| 7 | 1 | Rodri 120 touches | L.home Rodri touches | 120 | PASS |
| 8 | 1 | Rodri perfect 10 match rating | L Rodri rating; D.playerOfTheMatchRating; S.bestPlayers | 10 (original rating; ratingVersions.alternative 8.4) | PASS |
| 9 | 2 | 1' Raphinha | S.incidents goal time 1 | Raphinha, assist1 Rodri | PASS |
| 10 | 2 | "from Rodri's cut-back" | S.incidents goal t1 .footballPassingNetworkAction | Rodri assist pass from x 92.4, y 27.3 to x 97, y 51 (receiver nearer the goal line than the passer: a square ball across the box, not pulled back) | **FAIL** |
| 11 | 2 | Opener 0.86 xG | S.shotmap t1 xg | 0.8613 | PASS |
| 12 | 2 | 5' Raphinha, direct free kick | S.shotmap t5 situation | situation free-kick, shotType goal, Raphinha, no assist | PASS |
| 13 | 2 | Free kick 0.04 xG | S.shotmap t5 xg | 0.0352 | PASS |
| 14 | 2 | Before the red card Barça 11 shots | S.shotmap isHome, time < 38 | 11 | PASS |
| 15 | 2 | ... worth 2.26 xG | same | 2.2574 | PASS |
| 16 | 2 | La Real had 4 | S.shotmap away, time < 38 | 4 | PASS |
| 17 | 2 | ... worth 0.42 | same | 0.4152 | PASS |
| 18 | 2 | Adeyemi 4 shots in the first half | S.shotmap Adeyemi; L Adeyemi totalShots, minutesPlayed | 4 shots (4', 26', 31', 34'), 45 min | PASS |
| 19 | 2 | Adeyemi 1.12 xG, did not score | S.shotmap sum; L expectedGoals, goals | 1.1211; goals 0 | PASS |
| 20 | 3 | 38': Gerard Martín sent off | S.incidents card red | time 38 | PASS |
| 21 | 3 | "after a VAR review upgraded the card" | S.incidents varDecision | time 37, incidentClass cardUpgrade, **confirmed: false**; no earlier yellow for Martín in incidents; red follows at 38 | PASS (flag: see risks) |
| 22 | 3 | Second half was ten v eleven | red at 38, no other red | Barça 10 for whole 2nd half | PASS |
| 23 | 3 | Possession 59% v 41% | S.statistics[2ND] | 59% / 41% | PASS |
| 24 | 3 | Passes 372 v 256 | S.statistics[2ND].passes | 372 / 256 | PASS |
| 25 | 3 | Shots 5 v 5 | S.statistics[2ND]; shotmap time > 45 | 5 / 5 (shotmap agrees) | PASS |
| 26 | 3 | xG 0.32 v 0.38 | S.statistics[2ND]; shotmap | 0.32 / 0.38 (shotmap 0.322 / 0.3757) | PASS |
| 27 | 3 | Did not retreat into a block; kept the ball, made La Real chase it | S.statistics 1ST v 2ND | Barça passes 364 -> 372, possession 65% -> 59%; La Real tackles 7 -> 11 (Barça 3). Counter-evidence not in the post: final-third entries 46 -> 18 (La Real 12 -> 29), Barça clearances 6 -> 11, shots on target 1 v 3, xGOT 0.07 v 0.43. Claim is about ball retention and holds. | PASS (note) |
| 28 | 4 | 51': João Cancelo made it 3-0 | S.incidents goal | time 51, João Cancelo, 3-0 | PASS |
| 29 | 4 | On at half-time for Adeyemi | S.incidents substitution | 46', in Cancelo, out Adeyemi | PASS |
| 30 | 4 | From Raphinha's pass | S.incidents goal t51 assist1 | Raphinha | PASS |
| 31 | 4 | Shot worth 0.02 xG | S.shotmap t51 | 0.0211 | PASS |
| 32 | 4 | Two of three goals from chances worth 0.04 xG or less | S.shotmap goals | 0.8613, 0.0352, 0.0211 | PASS |
| 33 | 4 | Remiro -1.08 goals prevented | L.away Álex Remiro goalsPrevented; S.statistics[ALL] | -1.084; team -1.08 | PASS |
| 34 | 4 | Three conceded from 1.92 xG on target | L Remiro goalsConceded; S.shotmap Barça goal+save xgot; S.statistics[ALL].expectedGoalsOnTarget | 3; 1.916; 1.92 (1.916 - 3 = -1.084 reconciles) | PASS |
| 35 | 5 | Rodri 104/108 passes | L | 104/108 | PASS |
| 36 | 5 | Rodri 10/11 long balls | L accurateLongBalls/totalLongBalls | 10/11 | PASS |
| 37 | 5 | Rodri 3 key passes | L keyPass | 3 | PASS |
| 38 | 5 | Rodri 0.79 xA | L expectedAssists | 0.78734 | PASS |
| 39 | 5 | Rodri the assist for the opener | L goalAssist; S.incidents | 1; goal 1' assist1 Rodri | PASS |
| 40 | 5 | Raphinha 2 goals, 1 assist | L goals, goalAssist | 2, 1 | PASS |
| 41 | 5 | Raphinha 8.7 in 72 minutes | L rating, minutesPlayed; incidents sub 72' | 8.7, 72 | PASS |
| 42 | 5 | Cubarsí 74/75 passes | L Pau Cubarsí | 74/75 | PASS |
| 43 | 5 | Cubarsí 6 clearances | L totalClearance | 6 | PASS |
| 44 | 5 | Cubarsí 7.8 | L rating | 7.8 | PASS |
| 45 | 5 | Livaković 3 saves in 27 minutes | L saves, minutesPlayed | 3, 27 | PASS |
| 46 | 5 | After Joan García went off injured | S.incidents sub 63' | in Livaković, out Joan García, injury: true | PASS |
| 47 | 6 | "The last quarter of an hour belonged to La Real" | S.momentum graphPoints 75-90.5; S.shotmap time >= 76 | Momentum 76'-90+: 12 points La Real, 4 Barça (87', 88', 89', 90' = +14, +22, +50, +25); 75' = +46 Barça; net -266 (75+: -220). Shots from 76': La Real 4 (0.36 xG) v Barça 1 (0.02). La Real had the better of it, but not all of it. | **FAIL** (overstated) |
| 48 | 6 | Sučić 78th-minute chance 0.21 xG | S.shotmap t78 | Luka Sučić, xg 0.2132 | PASS |
| 49 | 6 | Saved by Livaković | S.shotmap t78 shotType, goalkeeper | save, Dominik Livaković | PASS |
| 50 | 6 | Yangel Herrera hit the post in stoppage time | S.shotmap; L Herrera hitWoodwork | 90+5, shotType post; hitWoodwork 1 | PASS |
| 51 | 6 | Gerard Martín's red, Joan García's injury | S.incidents | red 38'; injury sub 63' | PASS |
| 52 | 6 | Lamine Yamal and Frenkie de Jong already out | L.home.missingPlayers | Lamine Yamal (Muscle Injury), Frenkie de Jong (Calf Injury) | PASS |
| 53 | 7 | Barça finish 2026 | N nextEvent | next match 2027-01-02, so this was the last of 2026 | PASS |
| 54 | 7 | 51 points from 18 league games | T.total Barça | points 51, matches 18 | PASS (source is hand transcription) |
| 55 | 7 | 17 of them wins | T.total wins | 17 (17-0-1) | PASS |
| 56 | 7 | 11 clear of Real Madrid | T.total | 51 - 40 = 11; Real Madrid 2nd | PASS |
| 57 | 7 | Real Madrid have a game in hand | T.total matches | 18 v 17 | PASS |
| 58 | 7 | Next: Espanyol v Barça on 2 January | N 16462582 | Espanyol (home) v FC Barcelona, LaLiga R18, 2027-01-02T20:00Z | PASS |
| 59 | 7 | Then Sporting Gijón away, Copa del Rey round of 16, 6 January | N 17625377 | Sporting Gijón (home) v FC Barcelona, Copa del Rey, Round of 16, 2027-01-06T11:00Z | PASS |
| 60 | all | Length <= 500 chars | len() in Python | 281, 281, 256, 266, 263, 281, 237 | PASS |
| 61 | all | No Sofascore mention | text search | none | PASS |
| 62 | all | No em-dashes | U+2014 count | 0 (also 0 en-dashes) | PASS |
| 63 | all | No exclamation marks | count | 0 | PASS |
| 64 | all | No we/us/our | regex | none | PASS |
| 65 | all | <= 2 emoji | emoji scan | 1 (🧵 in post 1; → arrows are not emoji) | PASS |
| 66 | all | <= 3 hashtags, only in last post | regex | 1 (#LaLiga, post 7) | PASS |
| 67 | all | Sample size / like-for-like | - | Post 3 compares one half, ten v eleven, labelled as such; nothing projected from it. Post 1 sets 59% (2nd half, 45+5 min) inside "52 minutes with ten men" but scopes it with "after the break", so it is not presented as the 52-minute figure. No 3-match claims. | PASS |

## Errors and exact fixes

1. **Post 2, "from Rodri's cut-back"**: the passing-network coordinates (S incidents, goal at 1', footballPassingNetworkAction) put Rodri at x 92.4 and the pass end / Raphinha's shot at x 97. The ball went across the box toward the goal line, not back, so it was not a cut-back.
   Fix: `→ 1' Raphinha, from Rodri's cut-back (0.86 xG)` -> `→ 1' Raphinha, from Rodri's pass (0.86 xG)` (post becomes 277 chars).

2. **Post 6, "the last quarter of an hour belonged to La Real"**: momentum was La Real's from 76' to 86' and in stoppage time, but Barça's at 75' (+46) and 87'-90' (+14, +22, +50, +25). La Real had the better of it on balance (net -220 from 75'; 4 shots for 0.36 xG v 1 for 0.02 from 76'), but "belonged to" is not true of the whole period.
   Fix: `The caveat: the last quarter of an hour belonged to La Real.` -> `The caveat: La Real had the better of the last quarter of an hour, with 4 shots to 1 from the 76th minute.` (post becomes 327 chars, under 500).

## Risks (not counted as errors)

- **Post 3, "after a VAR review upgraded the card"**: the raw VAR incident (37') is `incidentClass: cardUpgrade` but carries `confirmed: false`, and no yellow for Gerard Martín appears in incidents. The red at 38' stands (not rescinded), so the sending-off is certain, but the raw does not cleanly confirm the upgrade wording. Zero-risk version: `38': Gerard Martín sent off after a VAR review.`
- **Post 1, "52 minutes with ten men"**: regulation arithmetic (90 - 38). With 5 added minutes in each half the real time was about 62 minutes. Conventional, so it passes.
- **Post 7**: league table figures rest on `standings-TRANSCRIBED.json`, a hand transcription (the inline response was not persisted). The figures are consistent with each other (17-0-1 = 51 pts; Real Madrid 13-1-3 = 40 pts) but could not be checked against a byte-for-byte copy.
- **Post 1 / 5, Rodri "perfect 10"**: this is the original rating; the file's `ratingVersions.alternative` is 8.4. The rating quoted is the headline one, so it passes.
