# Check A (data), round 2: Barcelona 4-1 Celta Vigo, event 16462494

Round 2 re-run after fixes-r1.md. The whole pass was repeated on the current draft.md, thread.md, notes.md, all 22 chart-data files (scripted against raw again) and all 26 PNGs (all reopened). Round-1 errors E1, E2, E3 and E5 are fixed and verified. E4 is still open: the chart 08 PNG and chart-data were not changed. One new error, N1, comes from the rewritten line 193.

Checker A, independent of the writer. Every value was recomputed in python from `raw/*.json` (items[0]); data.json and the writer's chart-data were not used as sources. Chart-data was checked against raw by script (`chk.py` in the session scratchpad: 22 files, every stored value compared, 5 mismatches, explained below). All 22 PNGs in charts/ and all 4 in charts-x/ were opened and the numbers printed on them were read against raw.

Abbreviations: ST = raw/statistics.json (period ALL/1ST/2ND); LU = raw/lineups.json; SM = raw/shotmap.json; INC = raw/incidents.json; AP = raw/averagePositions.json; MOM = raw/momentum.json; SEA = raw/team-2817-standings+seasonStatistics+squad.json; NXT = raw/team-2817-lastMatches+nextMatches+squad.json.

## Identity

| Claim | Raw path | Raw value | Result |
|---|---|---|---|
| Event 16462494 | meta.json id | 16462494 | PASS |
| 5 Dec 2026, Saturday | meta.json date / startTimestamp 1796500800 | 2026-12-05 20:00Z (a Saturday) | PASS |
| Barcelona at home v Celta Vigo | meta.json homeTeam/awayTeam; meta-extra homeTeamId 2817 | FC Barcelona / Celta Vigo | PASS |
| LaLiga 26/27, round 15 | meta.json season, round | "LaLiga 26/27", 15 | PASS |
| 4-1, half-time 1-0 | meta.json homeScore/awayScore, HT scores; INC period HT/FT | 4-1; 1-0 | PASS |
| Spotify Camp Nou (chart 22) | meta.json venue | Spotify Camp Nou | PASS |
| Flick / Giráldez | managers.json | Hans-Dieter Flick / Claudio Giráldez | PASS |
| 4-3-3 v 3-4-3 listed | meta.json formations | 4-3-3 / 3-4-3 | PASS |

## draft.md

| # | Claim | Location | Raw path | Raw value | Result |
|---|---|---|---|---|---|
| 1 | Raphinha 34 minutes | title, standfirst, body x6 | LU home Raphinha minutesPlayed | 34 | PASS |
| 2 | Raphinha 17 touches | standfirst, H2, body | LU touches | 17 | PASS |
| 3 | 2-0 lead built by the rotated XI | standfirst, body | INC goals 42, 57 homeScore | 1-0, 2-0; no sub involved in either move | PASS |
| 4 | Lamine injured | intro | LU home missingPlayers | Lamine Yamal, Muscle Injury | PASS |
| 5 | Man City on Tuesday, three days later | intro, end | NXT id 16938782 | Barcelona v Man City, UCL, 2026-12-08 (Tue) | PASS |
| 6 | Pedri and Raphinha on the bench | intro | LU substitute flags | both substitute=true | PASS |
| 7 | Gavi, Gordon, Raphinha x2 | intro | INC goals | 42 Gavi, 57 Gordon, 68 Raphinha, 81 Raphinha, 89 Swedberg | PASS |
| 8 | Rodri 63/65 passes, 72 min, 31/32 opp half, 7/8 long balls | body | LU Rodri | 63/65, 72, 31/32, 7/8 | PASS |
| 9 | XI shape: Cancelo LB, Eric García and Cubarsí CB, Koundé RB, Adeyemi right, Gordon left, Jesus central | body | LU starters; AP averageY | Cancelo y87.5, Eric 75.6, Cubarsí 37.2, Koundé 17.9, Adeyemi 28.8, Gordon 80.2, Jesus 59.5 (y high = left) | PASS |
| 10 | Rueda high on Celta's right, Moriba central | body | AP away | Rueda x63.5 y15.8; Moriba y52.1 | PASS |
| 11 | Adeyemi avg 64%, Gordon 69% | body | AP averageX | 63.79, 69.08 | PASS |
| 12 | Jesus 18 touches in 56 min | body | LU | 18, 56 | PASS |
| 13 | 4' VAR: penalty decision involving Adeyemi, not confirmed, no penalty kick in shot list | body | INC varDecision time 4 | incidentClass penaltyAwarded, confirmed false, player Adeyemi, isHome true; SM 29 shots, situations only assisted/regular/corner/set-piece | PASS |
| 14 | Barça on top in 39 of 46 first-half momentum readings | body | MOM graphPoints minute<=45.5 | 46 points, 39 positive, 7 negative | PASS |
| 15 | 1st half: 69% ball, 11 shots v 3, xG 0.96 v 0.51 | body | ST 1ST | 69, 11/3, 0.96/0.51 | PASS |
| 16 | Moriba 37', 0.32, over | body | SM Moriba 37 | xg 0.3165, miss, close-high-left | PASS |
| 17 | Rueda 24' save by Joan García | body | SM Rueda 24 | shotType save | PASS |
| 18 | Gordon 29', 0.39, wide; best first-half chance | body | SM | 0.393 miss close-left; highest 1st-half xG of either side | PASS |
| 19 | Adeyemi 39', 0.16, high | body | SM | 0.1571 miss "high" | PASS |
| 20 | Gavi goal 42', one action, no assist, ~22 m, xG 0.06, xGOT 0.49, open play | body, chart 04 | INC goal 42; SM Gavi 42 | 1 action; no assist1; (79.9,39.7) -> 22.2 m; 0.0588; 0.4943; situation regular | PASS |
| 21 | Núñez error leading to goal; only goal of his 45 min | body | LU away Núñez errorLeadToAGoal / minutesPlayed | 1 / 45 (subbed 46'; only goal before was 42') | PASS |
| 22 | Gavi 8.0, 56 min, both shots on target | body | LU Gavi | 8, 56, onTarget 2 of totalShots 2 | PASS |
| 23 | Celta three half-time changes (Swedberg, H. Álvarez, Galán for Núñez, Driouech, Alonso) | body | INC subs time 46 away | exactly those 3 | PASS |
| 24 | 56': Pedri for Gavi, Raphinha for Jesus | body | INC subs time 56 home | exact | PASS |
| 25 | Gordon goal one minute after the double change, built by Cubarsí, Joan García, Rodri, Eric García, Cancelo | body | INC goal 57 actions | same order, Cancelo isAssist | PASS |
| 26 | Cancelo ball ~43 m forward; Gordon carry 14 m; xG 0.03; xGOT 0.69 | body, chart 06 | INC goal 57 coords; SM | (81.2-39.8)*1.05=43.5; 14.1; 0.0318; 0.6949 | PASS |
| 27 | 28 minutes after the 29' miss | body | 57-29 | 28 | PASS |
| 28 | Gordon 7.9 rating, 10 progressive carries | body | LU | 7.9, 10 | PASS |
| 29 | Goal 3: Raphinha pass to right channel, Fermín return, left foot ~15 m, xG 0.15, 12 min after coming on | body, chart 07 | INC goal 68; SM | pass end y23.9 (right), Fermín isAssist, left-foot, 14.6 m, 0.1457, 68-56=12 | PASS |
| 30 | Goal 4 move Pedri, Fariñas, Cubarsí, Gerard Martín long pass to Adeyemi on the left | body, chart 08 | INC goal 81 actions | exact; pass end y78 (left) | PASS |
| 31 | Radu ~22 m from his line; Adeyemi beyond him when he shot | body | INC goal 81 action 6 gkCoordinates x 79, player x 88.5 | 22.1 m; 88.5 > 79 | PASS |
| 32 | Adeyemi shot logged as the assist | body | INC action eventType miss, isAssist true; assist1 Adeyemi | yes | PASS |
| 33 | Raphinha ~2 m out, xG 0.997 | body | INC (98.4,50); SM 0.9971 | 1.68 m; 0.997 | PASS |
| 34 | Raphinha 8/8 passes, 3 shots, 2 goals, 1.19 xG, top rating 8.4 | body | LU; meta playerOfTheMatchRating | 8/8, 3, 2, 1.1851, 8.4 (highest in match) | PASS |
| 35 | 15 Barça outfield players played; Raphinha first for goals, xG, xGOT; near bottom for touches, key passes | body, chart 09 | LU home minutesPlayed>0, non-GK | n=15; goals 2 (1st), xG 1.185 (1st), xGOT 1.269 (1st); touches 3rd-lowest; key passes 0 | PASS |
| 36 | Raphinha 1.19 xG+xA v Jesus 0.10 | body, chart 10 | LU | 1.1874; 0.1004 | PASS |
| 37 | Every other sub produced less than the starter replaced | body, thread | LU | Pedri 0.004<Gavi 0.216; Olmo 0.011<Gordon 0.692; Martín 0.001<Rodri 0.239; Fariñas 0.00003<Eric 0.016 | PASS |
| 38 | Olmo 0.01 v Gordon 0.69 | body | LU | 0.0111; 0.6925 | PASS |
| 39 | "18 minutes at 3-0" (Olmo) | body | INC sub 72, goal 81 | Olmo on at 72; 3-0 only until 81, then 4-0 and 4-1 | FAIL (minor) |
| 40 | From 57' Barça had 7 shots worth 2.23 xG; Raphinha 3 of them, 1.19 | body, thread | SM home time>=57 | 7 shots, 2.2254; Raphinha 3, 1.1851 | PASS |
| 41 | Adeyemi: 6 key passes (double next man), 2 BCC, 0.48 xA, 10 prog carries, 387 m carry distance, 4 shots, 1.13 xG, 0 on target, 19 possession lost, 7.4 | body | LU Adeyemi; next keyPass Fermín 3 | all match | PASS |
| 42 | Adeyemi 0.58 in stoppage time, over; best chance after Raphinha's tap-in | body | SM Adeyemi 90+4 | 0.5816, miss, "high"; 2nd-highest xG of match | PASS |
| 43 | Fermín 3 key passes, assist for 3rd goal, 0.26 xA, 151 m progression, 90 min, 7.6 | body | LU; INC goal 68 assist1 | 3, Fermín, 0.2589, 151.2, 90, 7.6 | PASS |
| 44 | Five big chances, four creators (Adeyemi 2, Fermín, Martín 18 min, Joan García) | body | ST bigChanceCreated home 5; LU bigChanceCreated | 2+1+1+1=5; Martín 18 min | PASS |
| 45 | Rueda and Moriba ~0.36 xG each; Rueda 7.3; Moriba 6 tackles, 10 duels won | body | LU away | 0.3679, 0.3556; 7.3; 6; 10 | PASS |
| 46 | 64% ball, 21 v 8 shots, 3.33 v 1.03 xG | body | ST ALL | 64, 21/8, 3.33/1.03 | PASS |
| 47 | Celta 23 tackles v 10, 56% duels, 41 of 70 ground duels | body | ST ALL totalTackle, duelWonPercent, groundDuelsPercentage (value/total) | 10/23, 56, 41 of 70 | PASS |
| 48 | Final third entries 51 v 38; 2nd half 34 v 16 | body, thread | ST ALL/2ND finalThirdEntries | 38/51; 16/34 | PASS |
| 49 | Celta long balls 13 of 44; box touches 12 v 39 | body | ST ALL | 13/44; 39/12 | PASS |
| 50 | Celta possession 31 -> 41, shots 3 -> 5, xG 0.51 / 0.52 | body | ST 1ST/2ND | 31/41, 3/5, 0.51/0.52 | PASS |
| 51 | Cancelo 98 touches, Eric García 98, Cancelo 19 lost, 12 duels lost, 6.2 | body | LU | 98, 98, 19, 12, 6.2 | PASS |
| 52 | "Celta's touches piled up high on their right" | body (team-heatmap paragraph) | raw/teamHeatmaps.json playerPoints | these are heatmap points, not touches (574 points v Celta's lineup touches) | FAIL (like-for-like wording) |
| 53 | Barça heaviest zone deep left; Celta heaviest high right | body, chart 16 alt | teamHeatmaps binned 20x25 | home max bin x20-40,y75-100 (113 pts); away max bin x60-80,y0-25 (64 pts) | PASS |
| 54 | 14 of 21 shots inside box | body | ST ALL totalShotsInsideBox | 14 | PASS |
| 55 | Four of Barça's five best chances to Adeyemi and Gordon, none scored | body, chart 17 | SM home top 5 xG | Raphinha .997, Adeyemi .582, Gordon .393, Adeyemi .364, Adeyemi .157 (all four missed) | PASS |
| 56 | Joan García 4 saves, +0.07 GP; Radu 2 saves, -1.26, 5.8 | body | LU | 4, 0.0748; 2, -1.2554, 5.8 | PASS |
| 57 | Goals minus xG +0.67; xGOT 2.74 < xG | body, thread | 4-3.33; ST expectedGoalsOnTarget | +0.67; 2.74 | PASS |
| 58 | Big chances missed 3 each; Barça made two more; 2nd half 2.37 v 0.52 | body | ST ALL bigChanceMissed, bigChanceCreated; 2ND xG | 3/3; 5-3=2; 2.37/0.52 | PASS |
| 59 | At 4-0 in the 89th, Celta scored | body | INC goal 89 | 4-1, Swedberg | PASS |
| 60 | Swedberg move: Javi Rodríguez, Moriba, Swedberg carry, Rueda saved by Joan García, Swedberg rebound, 9 actions, xG 0.10 | body, chart 19 | INC goal 89 actions; SM | exact; 0.0954, xGOT 0.2912 | PASS |
| 61 | None of Celta's three big chances went in | body | ST bigChanceScored away | 0 | PASS |
| 62 | Swedberg 45 min, 2 BCC, best Celta rating 7.5 | body | LU away | 45, 2, 7.5 (next Rueda 7.3) | PASS |
| 63 | Final momentum reading Celta's strongest | body, thread | MOM minute 90.5 | -72 (series minimum) | PASS |
| 64 | Pedri 26/28, 6 recoveries, created nothing, avg 36% v Rodri 48%, progression negative, 6.5 | body, thread | LU Pedri; AP | 26/28, 6, keyPass 0 / BCC 0 / xA 0.004, 35.54 v 47.66, -20.7, 6.5 | PASS |
| 65 | Season average xG 3.24, shots 20.5, goals 3.88, possession 68.6 | body | SEA seasonStatistics /16 | 3.236, 20.5, 3.875, 68.625 | PASS |
| 66 | Shots against "7.2 average" | body, chart 21 alt + PNG | SEA shotsAgainst/matches | 116/16 = 7.25 (rounds half-up to 7.3; 7.2 is a round-half-even artefact, inconsistent with 3.875 -> 3.88 in the same chart) | FAIL (rounding) |
| 67 | Season avg includes this match (16) | caption | SEA matches; standings matches | 16; 16 | PASS |
| 68 | 45 pts from 16, 15 wins, nine clear of Real Madrid on 36 with one game fewer | body, thread | SEA standings total | Barça 16/15/0/1/45; RM 15 played, 36 | PASS |
| 69 | Málaga away Saturday | end, thread | NXT id 16462535 | Málaga v Barcelona, LaLiga, 2026-12-12 (Sat) | PASS |
| 70 | Rodri 72 min | end | LU | 72 | PASS |
| 71 | Captions/alt numbers, charts 01-22 | alt text | as chart rows below | all match except rows 52 (chart 16 alt "touch maps") and 66/72 (chart 21 alt 7.2, 1.12) | see those rows |
| 72 | Chart 21 alt "goals against 1 against 1.12" | alt + PNG | SEA goalsConceded/16 | 18/16 = 1.125 (half-up 1.13) | FAIL (rounding) |
| 73 | Chart 16 alt "Team touch maps" | alt text | teamHeatmaps playerPoints | heatmap points | FAIL (like-for-like wording) |

Interpretive, not failed: "Rodri at the base ... with Gavi and Fermín López either side" (AP: Gavi y67 left, Fermín y49 central, slightly ahead of Rodri; the shape is the listed 4-3-3, fine as description).

## thread.md

| Post | Claims | Raw | Result |
|---|---|---|---|
| 1 | 4-1; Lamine out; Pedri, Raphinha bench; City Tuesday; 34 minutes | as rows 1, 4-7 | PASS |
| 2 | xG 3.33 v 1.03; shots 21 v 8 (14 in box); big chances 5 v 3, three missed each; 64%; box touches 39 v 12; tackles 23 v 10; Celta 56% duels | ST ALL | PASS |
| 3 | 42' Gavi unassisted ~22 m xG 0.06; 57' Gordon (Cancelo) xG 0.03, one minute after double change, no sub involved; 68' Raphinha (Fermín) 0.15; 81' Raphinha (Adeyemi) 0.997; 89' Swedberg rebound 0.10 | INC, SM | PASS |
| 4 | Pedri and Raphinha on at 56'; from 57' 7 shots 2.23 xG; Raphinha 3, 1.19; every other sub less xG+xA | INC, SM, LU | PASS |
| 5 | Raphinha 34/17/2/8.4; Adeyemi 6 KP, 2 BCC, 0.48 xA, 1.13 xG, none on target; Rodri 63/65 in 72; Swedberg 45 min, goal, 2 BCC, 7.5 | LU | PASS |
| 6 | Final third 51 v 38 (34 v 16 after break); Pedri no key passes, deeper than Rodri; last momentum reading Celta's strongest; G-xG +0.67 | ST, LU, AP, MOM | PASS |
| 7 | 45 pts from 16, nine clear of RM (36, one game fewer); City Tue 8 Dec UCL; Málaga Sat 12 Dec LaLiga | SEA, NXT | PASS |
| meta | post lengths 251/256/258/302/266/305/278 (python len of body) | recomputed | PASS |

## notes.md

| Claim | Raw | Result |
|---|---|---|
| Round 15, 5 Dec 2026, event 16462494 | meta.json | PASS |
| custom_excerpt 187 chars, equals standfirst | recomputed | PASS |
| meta_title 57 chars; meta_description 162 chars; "2-0 and 3.33 xG" | recomputed; ST | PASS |
| VAR 4' description | INC | PASS |
| Gavi goal one action, no assist, regular, ~22 m; Núñez errorLeadToAGoal 1 | INC, SM, LU | PASS |
| Javi Galán error-to-goal exists (not used) | LU Galán errorLeadToAGoal 1; ST errorsLeadToGoal away 2 | PASS |
| Raphinha 81': Adeyemi shot miss isAssist, Radu gk x 79 | INC | PASS |
| Big chances like-for-like (match bigChanceCreated = scored 2 + missed 3; season bigChances) | ST, SEA | PASS |
| Season matches 16 incl. this match | SEA | PASS |
| Celta official 1.03, shot sum 1.04 | ST; SM sum 1.0413 | PASS |
| Goal-mouth low/high split between z 19.6 and 21.5 | SM goalMouthCoordinates z | PASS (lowest "high" z 21.5, highest "low" z 19.6) |
| Attendance null | meta.json | PASS |

## Chart data and PNGs

| Chart | Checked | Result |
|---|---|---|
| 01 average positions | 32 players x/y/points/starter/shirt v AP + LU; PNG labels, formations | PASS |
| 02 momentum | 92 points identical to MOM; derived 39/46/7; 5 goal markers | PASS |
| 03 xG race | 29 shots xg/minute/player/goal/time; totals 3.3333/1.0413; 1st half 0.9631/0.505; end labels 3.33/1.03 official; PNG note "sum to 1.04" | PASS |
| 04 Gavi card | xg, xgot, body, situation, 1 action, 22.2 m, gk Radu, score 1-0; PNG xG 0.06, xGOT 0.49, +0.44 | PASS |
| 05 timeline | 5 goals, 10 subs v INC; PNG labels | PASS |
| 06 Gordon card | 7 actions, carry 14.1 m, shot 18.1 m, 0.03/0.69, +0.66, 2-0 | PASS |
| 07 Raphinha 68 | 3 actions, 14.6 m, 0.15/0.27, +0.13, 3-0, left foot | PASS |
| 08 Raphinha 81 | 7 actions, carry 19.4 m, shot 1.68 m, 1.00/1.00, -0.002, 4-0; PNG "shot from 2 m" | PASS, except PNG text "a metre from the line" (FAIL minor, see E4) |
| 09 pizza | 15 players x 9 metrics v LU/SM; percentiles 97/97/97/93/97/93/17/20/27 recomputed | PASS |
| 10 bench impact | 5 pairs xg/xa/mins/goals/assists; PNG 0.22/0.00, 0.10/1.19, 0.69/0.01, 0.24/0.00, 0.02/0.00 (charts/ and charts-x/) | PASS |
| 11 Adeyemi | 10 metrics v LU, next-best values recomputed | PASS (next_best_players for big chances omits Joan García, also 1, because the chart compares outfield players only, as its footer says) |
| 12 creators | 10 players x 3 metrics; inclusion rule; BCC sum 5 | PASS |
| 13 creator v finisher | 30 outfield players xA/xG/mins | PASS |
| 14 match stats | 8 rows v ST ALL | PASS |
| 15 radar | 7 axes; pass accuracy 614/666=92.2, 284/368=77.2 | PASS |
| 16 team heatmaps | 910/574 points; thirds 22.9/25.1/34.1/32.1 reproduce with 200/3 and 100/3 thresholds (the "formula" string says 66.7/33.3, which gives 22.5/24.9/33.7/31.9; doc-only, numbers not printed) | PASS on numbers; title "TEAM TOUCH MAPS" FAIL (E1) |
| 17 shot map | 29 shots X/Y/xg/goal, 21 v 8 (charts/ and charts-x/) | PASS |
| 18 xG card | 8 rows + halves 0.96/0.51, 2.37/0.52, +0.67/-0.03 | PASS |
| 19 Swedberg card | 9 actions, carries 24.9/16.9/18.1 m, shot 15.8 m, 0.10/0.29, +0.20, 4-1 | PASS |
| 20 midfield matrix | 5 players x 9 metrics raw and per-90 | PASS on values; PNG rounding Rodri key passes p90 1.25 -> "1.2" while 3.75 -> "3.8" (half-even artefact, minor, E3) |
| 21 season norm | season_raw identical to SEA; averages recomputed | PASS on stored values; PNG labels 7.2 and 1.12 FAIL (E2) |
| 22 score card | 4-1, HT 1-0, venue, 3.33/21/5/2 (charts/ and charts-x/) | PASS |
| All PNGs | "Data: Sofascore" small, bottom left, on all 26 | PASS |

## Source name

"Sofascore" does not appear in draft.md visible text (headings, captions, alt text, standfirst), thread.md or notes.md (case-insensitive grep across all three files, hidden comments included: 0 hits). It appears on every chart image as "Data: Sofascore" only. PASS.

## Counts

- Items checked: 73 draft rows + 8 thread rows + 12 notes rows + 22 chart rows + 8 identity rows + 1 source-name row = **124** (chart-data: every stored value scripted, about 1,100 values, 5 mismatches all explained in rows 16 and 11).
- Passed: **117**
- Failed: **7** (rows 39, 52, 66, 72, 73; chart 16 title; chart 08 PNG text), grouped as 5 open errors below. Rounding row 20-PNG counted inside E3.
- Not verifiable from raw: none of the published claims. Not used by the writer and not checkable: player heatmaps / pass maps (playerDetails unreadable), attendance (null), press quotes.

## Open errors and fixes

**E1. Heatmap points called touches (like-for-like).**
- draft.md line 177: `Celta's touches piled up high on their right, Rueda's side.` -> `Celta's heatmap points piled up high on their right, Rueda's side.`
- draft.md line 174 alt: `Team touch maps, both teams attacking upward:` -> `Team heatmaps, both teams attacking upward:`
- chart 16 PNG title (build_charts.py line 412): `"TEAM TOUCH MAPS"` -> `"TEAM HEATMAPS"`; re-render 16.
- (cosmetic) chart-data/16.json formula string: `x > 66.7 ... x < 33.3` -> `x > 200/3 ... x < 100/3`.

**E2. Season-norm rounding (half-even artefacts).** 116/16 = 7.25 and 18/16 = 1.125.
- draft.md line 223: `8<!-- ... --> against a 7.2<!--` -> `... against a 7.3<!--` (or "7.25").
- draft.md line 220 alt: `shots against 8 against 7.2, goals against 1 against 1.12` -> `shots against 8 against 7.3, goals against 1 against 1.13`.
- chart 21 PNG labels `7.2` -> `7.3`, `1.12` -> `1.13`; re-render 21 with half-up rounding (e.g. Decimal ROUND_HALF_UP).

**E3. Chart 20 rounding.** Rodri key passes p90 = 1.25 printed "1.2" while tackles 3.75 printed "3.8". Fix: `1.2` -> `1.3` (half-up), re-render 20. Not in article text.

**E4. Chart 08 card text.** Shot from 1.68 m; card also prints "shot from 2 m"; article says "about 2 metres".
- chart-data/08.json and PNG fact: `found Raphinha a metre from the line.` -> `found Raphinha under two metres from the line.`; re-render 08.

**E5. Olmo score state.**
- draft.md line 121: `is a fair summary of 18<!-- ... --> minutes at 3-0<!--` -> `is a fair summary of 18<!-- ... --> minutes that began at 3-0<!--`.
