# Check A (data), round 3: weekly compilation 2026-12-20

Checker A, round 3, independent of the writer. I re-ran the full pass on `draft.md` (the round 2 version is kept as draft-r2.md; diffing them shows five wording edits, in lines 23, 36, 38, 86 and 94) against the raw files only. I did not use notes.md, datapoints.* or data.json. I recomputed every derived figure in Python. Sources:

- FR = `longform/2026-12-20-weekly-compilation/raw/` (standings-TRANSCRIBED.json, updatedAtTimestamp 1797803523 = 2026-12-20 21:52 UTC; team-last-next-TRANSCRIBED.json)
- RS = `matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/` (details.json, lineups.json, statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json, standings-TRANSCRIBED.json updatedAtTimestamp 1797717753 = 2026-12-19 22:02 UTC)
- ZR = `matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review/` (details.json, incidents.json, lineups.json, shotmap.json)
- Sweep = `longform/2026-12-20-weekly-compilation/sweep.md`

**Items checked: 116. PASS: 116. ERROR: 0. UNVERIFIABLE: 0.**

Round 3 edits: (1) "the lead is eight" (was "the lead we carry into 2027 is eight"); still PASS, FR 51-43. (2) Peyret translation "proving decisive in understanding"; faithful to "está siendo decisivo para entender" and marked as ours, PASS. (3) Section 1: "So the record is not luck, though the figure covers the whole season and not just Peyret's December back line"; this refers to the season figures 18 v 18.70 from FR rows[0], PASS (it also removes the round 2 repetition advisory). (4) "Lamine is still on the missing list"; this is the latest raw status (RS lineups missingPlayers[3], 19 Dec) and no newer data exists, PASS. (5) MD line "We kept it as the clearest tactical account"; the timing is unchanged, PASS. (6) Close: the Padilla clause is removed and "The one warning of the week is Batlle's"; no data in it, PASS. All raw figures were re-run: unchanged.

All raw figures were recomputed again. The number-bearing sentences are unchanged from round 1 and give the same results. Items that changed in round 2 are marked (r2).

## A. Event identity

| # | Item | Result | Source |
|---|---|---|---|
| 1 | Event 16462559: FC Barcelona (home) 3-0 Real Sociedad, LaLiga R17, 2026-12-19 20:00 UTC, finished | PASS | RS/details.json; FR/team-last-next lastMatches_tail[2] |
| 2 | Event 17625402: Real Zaragoza (home) 0-3 FC Barcelona, Copa del Rey Round of 32, 2026-12-15 20:00 UTC, finished | PASS | ZR/details.json; FR/team-last-next lastMatches_tail[1] |
| 3 | "Saturday night" for the 19 Dec game (2026-12-19 is a Saturday) | PASS | computed |
| 4 | "Four days later" (15 Dec to 19 Dec) | PASS | computed |
| 5 | "The week had two games" | PASS | FR/team-last-next (16462535 Málaga is 12 Dec, before the week) |

## B. Table and gap

| # | Item | Result | Source |
|---|---|---|---|
| 6 | Saturday table: Barça 51 | PASS | RS/standings total[0].points |
| 7 | Saturday table: Real Madrid 40, gap 11 | PASS | RS/standings total[1].points; 51-40=11 |
| 8 | Madrid "won their own game on Sunday": matches 17 to 18, wins 13 to 14, D/L unchanged, points 40 to 43 between 19 Dec 22:02 UTC and 20 Dec 21:52 UTC | PASS | RS vs FR standings (Sunday also matches the sweep's Deportivo headline) |
| 9 | Lead now 51 to 43, eight | PASS | FR rows[0].points, rows[1].points |
| 10 | Both sides on 18 games | PASS | FR rows[0].matches, rows[1].matches |
| 11 | (r2) Title and H1 "lead by eight after 18 games" | PASS | FR rows[0..1]: 51-43=8, both 18 games |
| 11a | (r2) Saturday: "Madrid holding a game in hand" (18 v 17) | PASS | RS/standings total[0].matches 18, total[1].matches 17 |
| 11b | (r2) "Madrid's Sunday win cut the margin to eight" (close) | PASS | RS vs FR standings |
| 12 | 18 league games | PASS | FR rows[0].matches |
| 13 | 71 scored | PASS | FR rows[0].scoresFor |
| 14 | 59.32 xG (FR value; RS Saturday file had 59.12, and the draft correctly uses the newer FR) | PASS | FR rows[0].expectedGoals |
| 15 | 11.68 over xG; "almost twelve" | PASS | 71-59.32=11.68 |
| 16 | 18 conceded | PASS | FR rows[0].scoresAgainst |
| 17 | 18.70 xGA | PASS | FR rows[0].expectedGoalsAgainst 18.7 |
| 18 | (r2) Section 1 restatement: season defence "conceded almost exactly what its chances were worth" (18 v 18.70) | PASS | FR rows[0] |

## C. Zaragoza 0-3 Barça (ZR)

| # | Item | Result | Source |
|---|---|---|---|
| 19 | Cancelo assisted all three goals (7', 12', 42') | PASS | ZR/incidents.json goals, assist1 João Cancelo |
| 20 | All three goals in the first half (HT 0-3) | PASS | ZR/incidents period 45 score 0-3; details period1 3 |
| 21 | Two for Gabriel Jesus (7', 42'), one for Adeyemi (12') | PASS | ZR/incidents.json |
| 22 | Cancelo sent off in the second half, 66th minute | PASS | ZR/incidents card red time 66 |
| 23 | Straight red (incidentClass "red", not yellowRed) | PASS | ZR/incidents.json |
| 24 | Red filed under "Argument" | PASS | ZR/incidents reason "Argument" |
| 25 | (r2) "Barça won 3-0" at Zaragoza (Barça's goals stated first; the away score is 3) | PASS | ZR/details.json home 0, away 3 |
| 26 | Cancelo 66 minutes | PASS | ZR/lineups away[10].minutesPlayed |
| 27 | Three assists | PASS | ZR/lineups away[10].goalAssist 3 |
| 28 | Three big chances created | PASS | ZR/lineups away[10].bigChanceCreated 3 |
| 29 | Five of ten crosses | PASS | accurateCross 5, totalCross 10 |
| 30 | Shots up to 66': Barça 7, Zaragoza 6 | PASS | ZR/shotmap.json recount (23 shots) |
| 31 | Shots after 66': Zaragoza 8, Barça 2 | PASS | ZR/shotmap.json recount |
| 32 | Eric García 90 min at Zaragoza; started in the Copa | PASS | ZR/lineups away[3], substitute false |
| 33 | Eric 85/86 passes at Zaragoza | PASS | ZR/lineups away[3] |
| 34 | Jesse Bisiwu on the bench, unused (consistent with the "debut" claim, which belongs to the article) | PASS | ZR/lineups away[21], no minutes |
| 35 | Clean sheet at Zaragoza | PASS | ZR/details homeScore 0 |

## D. Barça 3-0 Real Sociedad (RS)

| # | Item | Result | Source |
|---|---|---|---|
| 36 | Score 3-0 | PASS | RS/details.json |
| 37 | Raphinha scored twice in the first five minutes (1', 5') | PASS | RSstats.incidents |
| 38 | Opener after 34 seconds | PASS | shotmap[30] timeSeconds 34 |
| 39 | Opener xG 0.86 | PASS | shotmap[30].xg 0.8613 |
| 40 | Opener assisted by Rodri | PASS | incidents goal 1' assist1 Rodri |
| 41 | Second goal in the fifth minute, a free kick | PASS | incidents time 5; shotmap[28] situation free-kick, timeSeconds 286 |
| 42 | Free kick xG 0.04 | PASS | shotmap[28].xg 0.0352 |
| 43 | Raphinha 72 minutes | PASS | lineups home[9] |
| 44 | Raphinha 2 goals | PASS | lineups home[9].goals |
| 45 | Raphinha total xG 1.20 | PASS | sum of 4 Raphinha shots = 1.1955 |
| 46 | Raphinha assisted Cancelo's goal | PASS | incidents 51' assist1 Raphinha; home[9].goalAssist 1 |
| 47 | Gerard Martín sent off in the 38th | PASS | incidents card red time 38 |
| 48 | VAR card upgrade | PASS | incidents varDecision cardUpgrade 37', Gerard Martín |
| 49 | Red reason "Foul" | PASS | incidents card reason Foul |
| 50 | Martín 38 minutes | PASS | lineups home[4] |
| 51 | 52 minutes with ten men (90-38); "most of the night" | PASS | computed |
| 52 | Cancelo off the bench, scored the third | PASS | incidents sub 46'; goal 51', score 3-0 |
| 53 | Cancelo on for Adeyemi at half-time (46') | PASS | incidents substitution 46 |
| 54 | Cancelo 45 minutes, "whole second half" | PASS | lineups home[11] |
| 55 | Cancelo goal xG 0.02 | PASS | shotmap[9].xg 0.0211 |
| 56 | Cancelo lost 6 of 7 duels | PASS | duelLost 6, duelWon 1 |
| 57 | Cancelo week: 1 goal, 3 assists, 111 minutes | PASS | 66+45; 0+1; 3+0 |
| 58 | Pedri replaced Olmo | PASS | incidents sub 72' Pedri for Dani Olmo |
| 59 | Pedri 18 minutes | PASS | lineups home[14] |
| 60 | Pedri 37/39 passes | PASS | lineups home[14] |
| 61 | Lamine Yamal on the missing list | PASS | lineups home.missingPlayers[3] (Muscle Injury) |
| 62 | Pedri did not start (consistent with "neither in the starting eleven") | PASS | lineups home[14] substitute true |
| 63 | Eric 90 minutes vs Real Sociedad | PASS | lineups home[3] |
| 64 | Eric 80/90 passes vs RS | PASS | lineups home[3] |
| 65 | Eric week: 180 minutes | PASS | 90+90 |
| 66 | Eric week: 165/176 passes | PASS | 85+80, 86+90 |
| 67 | 94 per cent | PASS | 93.75% |
| 68 | Eric 101 touches | PASS | lineups home[3].touches |
| 69 | Second on the pitch only to Rodri (both teams) | PASS | recomputed: Rodri 120, Eric 101, Olmo 88 |
| 70 | Eric's average position on the left, wide of Cubarsí (Y 74.2 vs 45.0; LB Martín 85.7, RB Koundé 18.3) | PASS | RSstats.averagePositions.home |
| 71 | Clean sheet vs RS | PASS | RS/details awayScore 0 |
| 72 | Two clean sheets this week | PASS | ZR + RS |
| 73 | 2nd half possession 59% | PASS | RSstats.statistics 2ND |
| 74 | 2nd half passes 372 to 256 | PASS | RSstats.statistics 2ND |
| 75 | (r2) Rodri "finished the match with" 104/108 passes | PASS | lineups home[6] |
| 76 | Rodri 10/11 long balls | PASS | lineups home[6] |
| 77 | Rodri 120 touches, most on the pitch | PASS | lineups, both teams |
| 78 | 2nd half shots 5-5 | PASS | RSstats 2ND |
| 79 | 2nd half xG RS 0.38 to Barça 0.32 | PASS | RSstats 2ND |
| 80 | Final third entries 29 to 18 | PASS | RSstats 2ND |
| 81 | RS offside 4 times in the 2nd half | PASS | RSstats 2ND offsides 0/4 |
| 82 | Livaković on for the injured Joan García | PASS | incidents 63' incidentClass injury, injury true |
| 83 | Livaković 3 saves | PASS | lineups home[12].saves |
| 84 | Trace indices (RSlu 3/4/6/9/11/12/14, ZRlu 3/10, shotmap 9/28/30, missingPlayers[3]) | PASS | as listed |

## E. Next fixtures

| # | Item | Result | Source |
|---|---|---|---|
| 85 | Espanyol v Barça, LaLiga, 2027-01-02 20:00 UTC = Saturday 21:00 CET | PASS | FR nextMatches_head[0]; RS/team-2817-nearEvents |
| 86 | = Sunday 3 January, 07:00 Sydney (AEDT, UTC+11) | PASS | computed |
| 87 | Sporting Gijón v Barça, Copa del Rey Round of 16, Wednesday 6 January | PASS | FR nextMatches_head[1] 2027-01-06T11:00Z |

## F. Articles, quotes and attribution (against sweep.md)

| # | Item | Result | Note |
|---|---|---|---|
| 88 | #1 SPORT: title, outlet, Dídac Peyret, 20 Dec 2026, URL | PASS | sweep #1 |
| 89 | #1 quote "Nadie sospechaba..." exact; "Our translation" faithful and marked | PASS | |
| 90 | (r2) #1 quote "Definitivamente..." exact; our new translation "is proving decisive to understanding" is faithful to "está siendo decisivo para entender" and marked "Our translation" | PASS | |
| 91 | Five wins, 3.6 for / 0.6 against attributed to the article | PASS | "The article cites" plus comment |
| 92 | Five reasons (four centre-backs/City, Olmo, Adeyemi, Cancelo off the bench, Rodri as a whole midfield) | PASS | sweep #1 summary and quote 3 |
| 93 | #2 El País: title, Lorraine Delorenzo, 19 Dec 2026, URL | PASS | sweep #2 |
| 94 | #2 quotes "Sin un nuevo central..." and "La fórmula..." exact; translations marked | PASS | |
| 95 | Eight pairings in 24 games is kept inside the quote (article claim) | PASS | |
| 96 | Atlético game turning point; kept vs Celta, City, Málaga; Eric started in the Copa; "if nobody leaves" | PASS | sweep #2 summary; the Copa start is also confirmed in ZR |
| 96a | (r2) "Laporta ruling out a new centre-back in January, as she reports" | PASS | sweep #2 summary |
| 96b | (r2) Red card forced a rebuild "with Eric moved to left-back" | PASS | sweep #6 and #7 (Eric to left-back until half-time); consistent with Eric's left-sided average position in RSstats |
| 96c | (r2) Defensive evidence = this week's two clean sheets, flagged as a small sample | PASS | ZR/details home 0; RS/details away 0 |
| 97 | Filed on the morning of the RS game (05:30 CET) | PASS | sweep #2 date |
| 98 | #3 Barca Blaugranes: title (curly apostrophe matches), Nick Batlle, 16 Dec 2026 (02:00 UTC), URL | PASS | sweep #3 |
| 99 | #3 three quotes exact | PASS | |
| 100 | Mocking the referee, Bisiwu debut, Champions League red-card history | PASS | sweep #3 summary |
| 101 | (r2) "a role that hides his defensive weaknesses" | PASS | sweep #3 summary (the unsupported clause was removed) |
| 102 | #4 Ara: title, Toni Padilla, 19 Dec 2026 (22:58 CET), URL | PASS | sweep #4 |
| 103 | #4 three quotes exact, presented as Ara's published English, labelled an unverified translation | PASS | Advisory: "let the team tremble" is the glitch the sweep flags ("Let the enemy tremble" in the subheading). It is quoted accurately as published. |
| 104 | Four parts; presidential box and Maragall silence; Raphinha as in-house striker; red correct under the rules but unfair; "warning to their rivals" | PASS | sweep #4 summary (Ballon d'Or line cut in r2) |
| 104a | (r2) "the Catalan paper's English edition ... unverified translation" | PASS | sweep #4 status |
| 105 | #6 Mundo Deportivo: title, Javier Gascón, 20 Dec 2026, URL | PASS | sweep #6 |
| 106 | (r2) "The page shows an update at 14:56 CET on Sunday, about an hour after our week closed in Sydney" (13:56 UTC vs window close at 13:00 UTC) | PASS | sweep #6, line 5 |
| 108 | 52 minutes, not counting stoppage time, attributed to Gascón | PASS | sweep #6 quote 1 |
| 109 | First-half reshuffle (Rodri back, Eric to LB, change saved for the interval) | PASS | sweep #6 summary |
| 110 | #6 quote "El alemán sorprendió..." exact; translation marked | PASS | |
| 112 | Banned items: no "Sofascore" in the draft (body or comments), no em-dash or en-dash, no credit to @DKostanjsak, @NealGardner_ or @RobyPoto | PASS | grep |

## Summary

- **Open errors: 0. Unverifiable: 0.**
- Every quote is still an exact substring of sweep.md, apart from the marked "Our translation" of Peyret, which is faithful. All five URLs, outlets, authors and dates match the sweep.
- Article statistics remain attributed to their articles.
- Banned items: none found ("Sofascore" 0, em-dash 0, en-dash 0, and no credit to @DKostanjsak, @NealGardner_ or @RobyPoto).
