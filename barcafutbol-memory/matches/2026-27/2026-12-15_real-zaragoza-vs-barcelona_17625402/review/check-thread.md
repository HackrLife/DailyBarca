# Thread check: Real Zaragoza 0-3 FC Barcelona (Copa del Rey R32, event 17625402)

Checker: independent data + visual check. All values recomputed in my own Python from raw/review/*.json (not chart-data, not data.json). Barcelona = away. Paths below are relative to raw/review/ unless stated.

## Event identity
| # | Item | Source | Computed | Result |
|---|---|---|---|---|
| 1 | Real Zaragoza (home) v FC Barcelona (away), Copa del Rey 26/27, Round of 32, 15 Dec 2026 20:00 UTC, 0-3 (HT 0-3), finished | details.json | homeTeam Real Zaragoza, awayTeam FC Barcelona, startTime 2026-12-15T20:00:00Z (Tuesday), 0-3, period1 0-3, "Ended" | PASS |

## Post 1
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 2 | Three goals by the 42nd minute | incidents.json goals | 7', 12', 42' | PASS |
| 3 | All headers | incidents.json footballPassingNetworkAction bodyPart; shotmap.json | head x3 | PASS |
| 4 | All from Cancelo's deliveries | incidents.json assist1 | João Cancelo x3 | PASS |
| 5 | Straight red for Cancelo in the 66th | incidents.json card | incidentClass "red" (not yellowRed), time 66 | PASS |
| 6 | Barça in the last 16 | details.json roundName | Round of 32 won | PASS |

## Post 2
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 7 | 66% possession | statistics.json ALL ballPossession | away 66 | PASS |
| 8 | 667 passes to 333 | statistics.json ALL passes | 667 / 333 | PASS |
| 9 | 87 final-third entries to 44 | statistics.json ALL finalThirdEntries | 87 / 44 | PASS |
| 10 | 3 big chances, all before HT, all scored | statistics.json bigChanceCreated / bigChanceScored | ALL 3, 1ST 3, 2ND 0; scored 3 | PASS |
| 11 | 6 on target from 9 shots | statistics.json ALL shotsOnGoal / totalShotsOnGoal | 6 / 9 | PASS |
| 12 | Zaragoza more shots, 14 to 9 | statistics.json ALL totalShotsOnGoal; shotmap.json | 14 / 9 (shotmap 14 home + 9 away = 23) | PASS |
| 13 | Eight from outside the box | statistics.json totalShotsOutsideBox; shotmap.json x > 15.7 | 8 (both methods) | PASS |
| 14 | Three hit the target | statistics.json shotsOnGoal home | 3 (shotmap saves 33', 64', 84') | PASS |

## Post 3
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 15 | 7' Gabriel Jesus, header (Cancelo cross) | incidents.json goal 373799544 | Jesus, head, Cancelo eventType cross isAssist | PASS |
| 16 | 12' Karim Adeyemi, header (Cancelo cross) | incidents.json goal 373800275 | Adeyemi, head, Cancelo cross isAssist | PASS |
| 17 | 42' Jesus, header (Cancelo, set piece from the right) | incidents.json goal 373804429 | situation set-piece; Cancelo cross from (26.1, 81.2). In this coordinate frame Fariñas (RB) passes sit at y 71-91 and Adeyemi (RW) at y 70-88, so high y = right | PASS |
| 18 | First two: worked on the right, switched to the left | incidents.json pass chains | 7': Fariñas y71->91, Adeyemi y88->64, Gavi ->34, Bernal ->5.8, Cancelo crosses from y16. 12': Olmo y96->72, Adeyemi ->60, Bernal ->38, Gavi ->17.5, Cancelo crosses from y19 | PASS |
| 19 | Crossed into the six-yard area or just beyond it | incidents.json cross end points | 7': x1.7 (~1.8 m), y56.9 inside six-yard area; 12': x6.5 (~6.8 m), 1.3 m beyond the six-yard line | PASS |

## Post 4
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 20 | Cancelo as a left winger | averagePositions.json away | Cancelo avgY 81.8, avgX 68.9 (advanced); Fariñas (RB) avgY 17.3; Balde (LB) avgY 86.8; Adeyemi avgY 12.5. Lower Y = right, so Cancelo = left, ahead of Balde. lineups.json position F | PASS |
| 21 | "a role Flick first gave him at Málaga" | sweep.md item 24 (SNIPPET); teams last match Málaga 0-6 on 12 Dec (team-2817-next-last-standings.json) | The content matches the reporting, but the post states it as fact. The brief requires reported claims to be worded as reported | FAIL (wording) |
| 22 | In 66 minutes | lineups.json Cancelo minutesPlayed | 66 | PASS |
| 23 | 3 assists, 3 big chances created | lineups.json goalAssist / bigChanceCreated | 3 / 3 | PASS |
| 24 | 4 key passes | lineups.json keyPass | 4 | PASS |
| 25 | 10 crosses, 5 accurate | lineups.json totalCross / accurateCross | 10 / 5 | PASS |
| 26 | Barça completed five crosses all night, all five his | statistics.json ALL accurateCross away; lineups sum | 5/18; only Cancelo has accurateCross > 0 | PASS |
| 27 | Every big chance Barça made came from him | lineups.json bigChanceCreated sum | team 3 = Cancelo 3 | PASS |

## Post 5
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 28 | Jesus rated 8.8 | lineups.json; details.json playerOfTheMatchRating | 8.8 | PASS |
| 29 | Three shots, three on target | lineups.json totalShots / onTargetScoringAttempt; shotmap | 3 / 3 (goal 7', save 40', goal 42') | PASS |
| 30 | Two headed goals | incidents.json bodyPart | 7' head, 42' head | PASS |
| 31 | Eric García 8.2 | lineups.json rating | 8.2 | PASS |
| 32 | Eight clearances | lineups.json totalClearance | 8 | PASS |
| 33 | 85 of 86 passes | lineups.json accuratePass/totalPass | 85/86 | PASS |
| 34 | Fariñas at right-back | lineups.json position D; averagePositions avgY 17.3 (right) | right-back | PASS |
| 35 | 92 of 94 passes | lineups.json | 92/94 | PASS |
| 36 | 113 touches, the most on the pitch | lineups.json touches, both sides | 113; next Eric García 99 | PASS |
| 37 | Joan García three saves, clean sheet | lineups.json saves / goalsConceded | 3 / 0 | PASS |

## Post 6
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 38 | Momentum Zaragoza's every minute 63rd to 87th | momentum.json graphPoints (positive = home) | min 62 = -11, 63..87 all > 0 (25 points), 88 = -32 | PASS |
| 39 | Starting just before the red | incidents.json red 66' | run starts 63' | PASS |
| 40 | Ten of their 14 shots after half-time | shotmap.json home; statistics 2ND | 4 first half, 10 second half | PASS |
| 41 | Eight of them from the 66th minute on | shotmap.json | 67, 68, 76, 78, 83, 84, 90+1, 90+3 = 8 (64' excluded) | PASS |
| 42 | Barça no big chance after the break | statistics.json 2ND bigChanceCreated away | 0 | PASS |
| 43 | Completed one cross after the break | statistics.json 2ND accurateCross away | 1/2 | PASS |
| 44 | At 0-3, ten men held it | incidents.json | 0-3 at 42', red 66', FT 0-3 | PASS |

## Post 7
| # | Claim | Source | Computed | Result |
|---|---|---|---|---|
| 45 | Next: Barça v Real Sociedad, LaLiga | team-2817-next-last-standings.json nextMatches[0] (earliest timestamp) | FC Barcelona (home) v Real Sociedad, LaLiga 26/27 round 17 | PASS |
| 46 | Saturday 19 Dec, 21:00 CET | startTime 2026-12-19T20:00:00Z | Saturday; 20:00 UTC + 1 = 21:00 CET | PASS |
| 47 | Copa last-16 draw is on Friday | sweep.md items 28-29 | RFEF: Friday 18 Dec 2026 (18 Dec 2026 is a Friday) | PASS |
| 48 | "Reports say" Copa red served in the Copa; should be available Saturday; ban length for the committee | sweep.md items 21-23 | Goal / FútbolFantasy / DAZN; hedged and attributed | PASS |

## Format rules
| # | Rule | Computed | Result |
|---|---|---|---|
| 49 | Each post at most 500 chars | 249, 258, 284, 268, 273, 302, 278 | PASS |
| 50 | Max 2 emoji | 1 (🧵, post 1) | PASS |
| 51 | No exclamation marks | none | PASS |
| 52 | No we/us | none | PASS |
| 53 | Max 3 hashtags, last post only | 2 (#CopaDelRey #LaLiga), post 7 only | PASS |
| 54 | No betting content | none | PASS |
| 55 | No "Sofascore" in posts | none | PASS |
| 56 | thread_posts.py matches thread-posts.json | identical | PASS |

## Charts (review/charts-x/, all 3600x2025)
| # | Chart | Check | Result |
|---|---|---|---|
| 57 | x-18-score-card.png (post 1) | 0-3, HT 0-3, Estadio Ibercaja, Copa del Rey 26/27 round of 32, 15 Dec 2026, Jesus 7' 42', Adeyemi 12', Cancelo sent off 66', 66% possession, 3 big chances, 9 Barça shots, 14 Zaragoza shots: all match the raw data. Nothing clipped. Advisory only: the "Big chances" tile has no team name, unlike the other three; "Barcelona big chances" would be clearer | PASS |
| 58 | x-18 credit / data line / no Sofascore in title | "Dev Das · BarcaFutbol · @HackrLife" bottom right; small low-contrast "Data: Sofascore" bottom left | PASS |
| 59 | x-14-shot-map.png (post 2) | 14 Zaragoza markers, 9 Barça, 3 gold-ringed goals all close in; subtitle "14 shots, eight from outside the box" matches; no-xG note is correct (hasXg null); credit and data line present; nothing clipped | PASS |
| 60 | x-02-creators.png (post 4) | WRONG DATA IN EVERY COLUMN. "Big chances created" shows player ratings (Jesus 8.8, Cancelo 8.5...). "Key passes" shows goal involvements (Jesus 2, Cancelo 3, Adeyemi 1; raw keyPass is Cancelo 4, Jesus 1). "Accurate crosses" shows touches (Fariñas 113, Eric García 99...). "Crosses attempted" is 0 for everyone (raw: Cancelo 10, Fariñas 4, Balde 2, Bernal 1, Adeyemi 1). Fermín López (7', 1 key pass) is missing. The subtitle is right, but the bars contradict it and the post. review/chart-data/02.json has the right values, so the PNG is a stale or wrongly mapped render | FAIL |
| 61 | x-02 credit / data line | both present; title has no Sofascore | PASS |
| 62 | x-13-momentum.png (post 6) | Bar signs and heights match momentum.json (positive = Zaragoza, drawn blue below the axis); blue run 63'-87', red bars at 88'-89'; goal markers 7', 12', 42'; HT line; red-card line 66'; legend has no Sofascore; credit and data line present; nothing clipped. Advisory only: "Barça's until the hour" is loose, because Zaragoza held 10 of minutes 1-62 (10, 14, 19, 29-34, 55) | PASS |

Items checked: 62. PASS 60, FAIL 2.

OPEN ERRORS: 2

1. Post 4, wording of a reported claim (item 21). The Málaga claim comes only from snippet-level reporting (sweep.md item 24), but the post states it as fact. Replace
   "The idea: Cancelo as a left winger, a role Flick first gave him at Málaga."
   with
   "The idea: Cancelo as a left winger, a role reports say Flick first tried him in at Málaga."
   The post grows from 268 to about 285 characters. Change it in both review/thread_posts.py and review/thread-posts.json.

2. Chart x-02-creators.png (post 4, item 60). Every data column is wrong (ratings, goal involvements and touches are plotted under the wrong labels; the crosses column is all zeros). Re-render it from raw/review/lineups.json (lineups.away.players[].statistics) with these Barça values:
   - Big chances created: Cancelo 3, all others 0.
   - Key passes: Cancelo 4, then 1 each for Gavi, Bernal, Adeyemi, Jesus and Fermín López.
   - Accurate crosses: Cancelo 5, all others 0.
   - Crosses attempted: Cancelo 10, Fariñas 4, Balde 2, Bernal 1, Adeyemi 1.

   Include Fermín López (7'), as chart-data/02.json does. Then open the PNG again and confirm that Cancelo's bar leads all four columns.

## Orchestrator follow-up (16 Dec, after this report)
- Error 1 fixed: post 4 now reads "a role reports say Flick first tried him in at Málaga" (thread_posts.py, thread-posts.json).
- Error 2 fixed: the x-02 render reused variables overwritten by chart 15; build_charts.py now keeps the creators panels in CREATORS. Re-rendered x-02-creators.png reopened: Cancelo 3 / 4 / 5 / 10; Bernal, Adeyemi, Gavi, Jesus, Fermín 1 key pass each; Fariñas 4 and Balde 2 crosses attempted. Matches chart-data/02.json and lineups.json.
- Optional tweaks applied: score-card tile "Barcelona big chances"; momentum subtitle "Mostly Barça's until the hour; Zaragoza's in every minute from the 63rd to the 87th".
- OPEN ERRORS: 0
