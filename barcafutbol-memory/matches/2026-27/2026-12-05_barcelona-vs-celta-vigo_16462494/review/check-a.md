# Check A (data), round 2: Barcelona 4-1 Celta Vigo, event 16462494

I re-ran the full pass after review/fixes-r1.md. It covers the current draft.md, thread.md and notes.md, all 22 chart-data files (compared value by value with raw again) and all 26 PNGs (22 in charts/, 4 in charts-x/, every one reopened). Every value was recomputed in python from `raw/*.json` (items[0]); data.json was not used. I did not edit or commit anything.

**Round-1 status:** E1, E2, E3 and E5 are fixed and verified. **E4 is still open.** fixes-r1.md says it was fixed, but chart-data/08.json and the chart 08 PNG still read "a metre from the line", and so does build_charts.py line 245. Round 2 also adds **one new error, N1**, from the rewritten line 193.

Abbreviations: ST = raw/statistics.json; LU = raw/lineups.json; SM = raw/shotmap.json; INC = raw/incidents.json; AP = raw/averagePositions.json; MOM = raw/momentum.json; SEA = raw/team-2817-standings+seasonStatistics+squad.json; NXT = raw/team-2817-lastMatches+nextMatches+squad.json.

## Identity

| Claim | Raw | Value | Result |
|---|---|---|---|
| Event 16462494 | meta.json id | 16462494 | PASS |
| 5 Dec 2026, Saturday | meta.json date, startTimestamp | 2026-12-05 20:00Z (Sat) | PASS |
| Barcelona at home v Celta Vigo | meta.json; meta-extra ids 2817/2821 | FC Barcelona / Celta Vigo | PASS |
| LaLiga 26/27, round 15 | meta.json season, round | LaLiga 26/27, 15 | PASS |
| 4-1, HT 1-0 | meta.json; INC period HT/FT | 4-1, 1-0 | PASS |
| Spotify Camp Nou | meta.json venue | Spotify Camp Nou | PASS |
| Flick, Giráldez; 4-3-3 v 3-4-3 | managers.json; meta formations | match | PASS |

## draft.md

| # | Claim | Raw | Raw value | Result |
|---|---|---|---|---|
| 1 | Raphinha 34 min, 17 touches (title, standfirst, H2, body) | LU | 34, 17 | PASS |
| 2 | Rotated XI built 2-0 lead | INC goals 42, 57 | 1-0, 2-0, no sub in either move | PASS |
| 3 | Lamine injured | LU missingPlayers | Muscle Injury | PASS |
| 4 | City Tuesday, three days later | NXT 16938782 | 2026-12-08 UCL | PASS |
| 5 | Pedri, Raphinha on bench | LU substitute | true, true | PASS |
| 6 | Scorers Gavi, Gordon, Raphinha x2 | INC | 42, 57, 68, 81 (+ Swedberg 89) | PASS |
| 7 | Rodri 63/65, 72 min, 31/32 opp half, 7/8 long | LU | match | PASS |
| 8 | XI positions (Cancelo LB, Eric/Cubarsí CB, Koundé RB, Adeyemi R, Gordon L, Jesus central) | AP averageY (high = left) | 87.5, 75.6, 37.2, 17.9, 28.8, 80.2, 59.5 | PASS |
| 9 | Rueda high right, Moriba central | AP away | x63.5 y15.8; y52.1 | PASS |
| 10 | Adeyemi avg 64%, Gordon 69% | AP averageX | 63.79, 69.08 | PASS |
| 11 | Jesus 18 touches, 56 min | LU | 18, 56 | PASS |
| 12 | 4' VAR penalty decision, Adeyemi, not confirmed; no penalty kick | INC varDecision t4; SM situations | penaltyAwarded, confirmed false, Adeyemi; 29 shots, none penalty | PASS |
| 13 | 39 of 46 first-half momentum readings | MOM minute<=45.5 | 46 points, 39 >0 | PASS |
| 14 | 1st half 69%, 11 v 3 shots, 0.96 v 0.51 | ST 1ST | match | PASS |
| 15 | Moriba 37' 0.32 over; Rueda 24' saved | SM | 0.3165 miss close-high-left; save | PASS |
| 16 | Gordon 29' 0.39 wide (best 1st-half chance); Adeyemi 39' 0.16 high | SM | 0.393 close-left; 0.1571 high | PASS |
| 17 | Gavi 42': one action, no assist, ~22 m, 0.06 -> 0.49, open play | INC; SM | 1 action, no assist1, 22.2 m, 0.0588, 0.4943, regular | PASS |
| 18 | Núñez error to goal, only goal in his 45 min | LU | errorLeadToAGoal 1, 45 | PASS |
| 19 | Gavi 8.0, 56 min, 2/2 on target | LU | match | PASS |
| 20 | Celta 3 HT subs (named); 56' Pedri for Gavi, Raphinha for Jesus | INC subs | match | PASS |
| 21 | Goal 57': built by Cubarsí, Joan García, Rodri, Eric García, Cancelo; 43 m ball; 14 m carry; 0.03; 0.69; 1 min after subs | INC; SM | match; 43.5, 14.1, 0.0318, 0.6949 | PASS |
| 22 | 28 min after 29' miss; Gordon 7.9, 10 prog carries | SM; LU | 28; 7.9, 10 | PASS |
| 23 | Goal 68': pass to right channel, Fermín return, left foot ~15 m, 0.15, 12 min after on | INC; SM | y23.9, isAssist, left, 14.6 m, 0.1457, 12 | PASS |
| 24 | Goal 81': "tap-in from under two metres" (line 99), "under two metres from the line" (105), alt "from under two metres" | INC raphinha (98.4,50) | 1.68 m | PASS (E4 text fixed in draft) |
| 25 | Move Pedri, Fariñas, Cubarsí, Martín long pass to Adeyemi on left; Radu ~22 m out; Adeyemi beyond him; his miss = assist; 0.997 | INC goal 81 | match; gk x79 -> 22.1 m; 88.5>79; isAssist; 0.9971 | PASS |
| 26 | Raphinha 8/8, 3 shots, 2 goals, 1.19 xG, top rating 8.4 | LU; meta | match | PASS |
| 27 | 15 outfield players; Raphinha 1st goals/xG/xGOT, near bottom touches/key passes | LU, SM | n=15; 2, 1.185, 1.269 all 1st; touches 3rd-lowest; KP 0 | PASS |
| 28 | Raphinha 1.19 xG+xA v Jesus 0.10; every other sub less "in far fewer minutes" | LU | 1.187 v 0.100; Pedri .004<.216 (34 v 56), Olmo .011<.692 (18 v 72), Martín .001<.239 (18 v 72), Fariñas .00003<.016 (10 v 80) | PASS |
| 29 | Olmo 0.01 v Gordon 0.69, "18 minutes that began at 3-0" | LU; INC | 0.0111, 0.6925; on at 72, score 3-0 | PASS (E5 fixed) |
| 30 | From 57': 7 shots, 2.23 xG; Raphinha 3, 1.19 | SM | 7, 2.2254; 3, 1.1851 | PASS |
| 31 | Adeyemi 6 KP (double next), 2 BCC, 0.48 xA, 10 prog carries, 387 m, 4 shots, 1.13 xG, 0 on target, 0.58 in stoppage time over, 19 lost, 7.4 | LU; SM | all match (next KP Fermín 3) | PASS |
| 32 | Fermín 3 KP, assist goal 3, 0.26 xA, 151 m, 90, 7.6 | LU; INC | match | PASS |
| 33 | 5 big chances from 4 creators (Adeyemi 2, Fermín, Martín 18 min, Joan García) | ST; LU | 5; 2+1+1+1 | PASS |
| 34 | Adeyemi 0.48 xA + 1.13 xG; Raphinha 1.19 xG, ~0 xA | LU | 0.4825, 1.1257; 1.1851, 0.0023 | PASS |
| 35 | Rueda, Moriba ~0.36 xG; Rueda 7.3; Moriba 6 tackles, 10 duels won | LU | 0.3679, 0.3556; 7.3; 6; 10 | PASS |
| 36 | 64%, 21 v 8, 3.33 v 1.03; Celta 23 v 10 tackles, 56% duels, 41 of 70 ground duels | ST ALL | match | PASS |
| 37 | Final third 51 v 38, 2nd half 34 v 16; long balls 13/44; box touches 12, 39 | ST | match | PASS |
| 38 | Celta ball 31 -> 41, shots 3 -> 5, xG 0.51 / 0.52 | ST 1ST/2ND | match | PASS |
| 39 | Cancelo 98 touches, Eric 98; Cancelo 19 lost, 12 duels lost, 6.2 | LU | match | PASS |
| 40 | "Celta's heatmap points piled up high on their right"; alt "Team heatmaps" | teamHeatmaps playerPoints | max away bin x60-80, y0-25 | PASS (E1 fixed) |
| 41 | Barça heaviest zone deep left | teamHeatmaps | max home bin x20-40, y75-100 | PASS |
| 42 | 14 of 21 inside box | ST | 14 | PASS |
| 43 | Four of five best Barça chances Adeyemi/Gordon, none scored | SM | .997 R, .582 A, .393 G, .364 A, .157 A | PASS |
| 44 | Joan García 4 saves, +0.07; Radu 2, -1.26, 5.8 | LU | match | PASS |
| 45 | Line 193: +0.67 over xG; xGOT 2.74 < xG; 21 shots, 14 off target | ST shotsOffGoal home | 4-3.33; 2.74; 21, 14 | PASS |
| 46 | Line 193: Gavi 0.06 -> 0.49, Gordon 0.03 -> 0.69 | SM | match | PASS |
| 47 | Line 193: "the rest of the gap is Radu's minus 1.26" | ST/LU | goals - xG = 0.67 = (xGOT - xG = -0.59) + (goals - xGOT = 1.26). Radu's 1.26 is larger than the whole gap, not "the rest" of it once Gavi and Gordon are counted (they add +1.10 on their own) | **FAIL (N1)** |
| 48 | Big chances missed 3 each; Barça made two more; 2nd half 2.37 v 0.52 | ST | match | PASS |
| 49 | At 4-0 in 89th, Celta scored; move Javi Rodríguez, Moriba, Swedberg carry, Rueda saved, rebound; 0.10; none of 3 big chances scored | INC; SM; ST | 9 actions; 0.0954; bigChanceScored 0 | PASS |
| 50 | Swedberg 45 min, 2 BCC, best Celta rating 7.5 | LU | match | PASS |
| 51 | Last momentum reading Celta's strongest | MOM 90.5 | -72 (min) | PASS |
| 52 | Pedri 26/28, 6 recoveries, created nothing, avg 36 v Rodri 48, progression negative, 6.5, 34 min | LU; AP | match | PASS |
| 53 | Season avg xG 3.24, shots 20.5, goals 3.88, possession 68.6, shots against 7.3; alt adds goals against 1.13, big chances 5.9 | SEA /16 | 3.236, 20.5, 3.875, 68.625, 7.25, 1.125, 5.875 (half-up) | PASS (E2 fixed) |
| 54 | 16 matches incl. this one | SEA | 16 | PASS |
| 55 | 45 pts from 16, 15 wins, nine clear of Real Madrid on 36 with a game fewer | SEA standings | match | PASS |
| 56 | Málaga away Saturday; Rodri 72 | NXT 16462535; LU | 2026-12-12; 72 | PASS |
| 57 | All alt text and captions (22) | as rows above / charts | match | PASS |

## thread.md

| Post | Claims | Result |
|---|---|---|
| 1 | 4-1; Lamine out; Pedri, Raphinha bench; City Tuesday; 34 minutes | PASS |
| 2 | xG 3.33 v 1.03; 21 v 8 (14 in box); big chances 5 v 3, three missed each; 64%; box touches 39 v 12; tackles 23 v 10; 56% duels | PASS |
| 3 | 42' Gavi ~22 m 0.06; 57' Gordon (Cancelo) 0.03, no sub involved; 68' Raphinha (Fermín) 0.15; 81' Raphinha (Adeyemi) 0.997; 89' Swedberg rebound 0.10 | PASS |
| 4 | Subs at 56'; from 57' 7 shots 2.23 xG; Raphinha 3, 1.19; every other sub less xG+xA | PASS |
| 5 | Raphinha 34/17/2/8.4; Adeyemi 6/2/0.48/1.13/0 on target; Rodri 63/65 in 72; Swedberg 45 min, goal, 2 BCC, 7.5 | PASS |
| 6 (changed) | 51 v 38 (34 v 16); Pedri no KP, deeper than Rodri; last momentum Celta's strongest; G-xG +0.67, xGOT 2.74 below xG, Radu -1.26 GP | PASS (ST xGOT 2.74; LU Radu -1.2554) |
| 7 | 45 from 16, nine clear of RM (36, one game fewer); City Tue 8 Dec UCL; Málaga Sat 12 Dec LaLiga | PASS |
| meta | lengths 251/256/258/302/266/324/278 recomputed | PASS |

## notes.md

| Claim | Result |
|---|---|
| Round 15, 5 Dec 2026, event 16462494 | PASS |
| custom_excerpt 184 chars, equal to standfirst ("Flick's rotated XI") | PASS |
| meta_title 57, meta_description 162; "2-0 and 3.33 xG" | PASS |
| VAR 4'; Gavi goal / Núñez; Galán errorLeadToAGoal 1 (ST errorsLeadToGoal away 2) | PASS |
| Raphinha 81' Adeyemi miss isAssist, Radu gk x 79 | PASS |
| Big chances like-for-like (match bigChanceCreated = 2 scored + 3 missed; season bigChances) | PASS |
| Season matches 16 incl. this one; Celta official 1.03 v shot sum 1.0413 | PASS |
| Goal-mouth low/high split between z 19.6 and 21.5 | PASS |
| Attendance null | PASS |

## Chart data and PNGs (all regenerated 00:14; all reopened)

| Chart | Checked | Result |
|---|---|---|
| 01 average positions | 32 players x/y/points/starter/shirt v AP + LU (raw values kept; display nudge only); labels, formations | PASS |
| 02 momentum | 92 points = MOM; 39/46/7; goal markers | PASS |
| 03 + x-03 xG race | 29 shots; totals 3.3333/1.0413; HT 0.9631/0.505; labels 3.33/1.03; "sum to 1.04" note | PASS |
| 04 Gavi | 1 action, 22.2 m, 0.06/0.49, +0.44, 1-0 | PASS |
| 05 timeline | 5 goals, 10 subs | PASS |
| 06 Gordon | 7 actions, carry 14.1, shot 18.1 m, 0.03/0.69, +0.66, 2-0 | PASS |
| 07 Raphinha 68 | 3 actions, 14.6 m, 0.15/0.27, +0.13, 3-0 | PASS |
| 08 Raphinha 81 | numbers: 7 actions, carry 19.4, shot 1.68 m ("shot from 2 m"), 1.00/1.00, -0.002, 4-0 PASS; card text "found Raphinha a metre from the line" | **FAIL (E4 open)** |
| 09 pizza | 15 x 9 values; percentiles 97/97/97/93/97/93/17/20/27; legend now two used tiers | PASS |
| 10 + x-10 bench | 5 pairs; 0.22/0.00, 0.10/1.19, 0.69/0.01, 0.24/0.00, 0.02/0.00 | PASS |
| 11 Adeyemi | 10 metrics, next-best (outfield only, as footer says) | PASS |
| 12 creators | 10 players x 3; BCC sum 5 | PASS |
| 13 creator v finisher | 30 outfield players | PASS |
| 14 match stats | 8 rows | PASS |
| 15 radar | 7 axes, pass acc 92.2/77.2; title now caps | PASS |
| 16 heatmaps | 910/574; thirds 22.9/25.1/34.1/32.1 reproduce with the documented 200/3, 100/3; title "TEAM HEATMAPS" | PASS (E1 fixed) |
| 17 + x-17 shot map | 29 shots X/Y/xg/goal; 21 v 8; boxed labels point to the right markers (Gordon 57 Y 44.9, Raphinha 68 Y 36.6, Gavi 42 Y 27.0, Raphinha 81, Swedberg 89) | PASS |
| 18 xG card | 8 rows; 0.96/0.51, 2.37/0.52, +0.67/-0.03 | PASS |
| 19 Swedberg | 9 actions, carries 24.9/16.9/18.1, shot 15.8 m, 0.10/0.29, +0.20, 4-1 | PASS |
| 20 midfield | 45 raw + per-90 values; Rodri KP p90 1.25 -> "1.3", tackles 3.75 -> "3.8" | PASS (E3 fixed) |
| 21 season norm | season_raw = SEA; PNG 3.88, 3.24, 20.5, 5.9, 68.6, 90.8, 7.3, 2.4, 1.13 | PASS (E2 fixed) |
| 22 + x-22 score card | 4-1, HT 1-0, Spotify Camp Nou, 3.33/21/5/2 | PASS |
| All 26 PNGs | "Data: Sofascore" small, bottom left | PASS |

## Source name

There are 0 case-insensitive hits for "Sofascore" in draft.md, thread.md and notes.md, hidden comments included. It appears only on chart images, as "Data: Sofascore". PASS.

## Counts

- Items checked: 7 identity + 57 draft + 8 thread + 9 notes + 23 chart rows + 1 source-name = **105**. Behind the chart rows, every stored chart-data value (about 1,100) was compared with raw by script. The only mismatches are by design (the chart 11 outfield filter) or come from my own 66.7 threshold, which differs from the documented 200/3 (chart 16).
- Passed: **103**. Failed: **2**.
- Not verifiable from raw: none of the published claims.

## Open errors and fixes

**E4 (round 1, not applied to the chart).** The shot was 1.68 m out. The draft now says "under two metres", but the chart 08 card still says "a metre".
- chart-lib/build_charts.py line 245 and chart-data/08.json `fact`: `...his shot across goal found Raphinha a metre from the line.` -> `...his shot across goal found Raphinha under two metres from the line.` Then re-render chart 08.

**N1 (new, draft.md line 193).** The decomposition is wrong. Goals minus xG (+0.67) = finishing (xGOT minus xG = -0.59) + goalkeeping (goals minus xGOT = +1.26). Radu's -1.26 covers more than the whole over-performance, so it is not "the rest of the gap".
- old: `; the rest of the gap is Radu's minus 1.26<!-- src: raw/lineups.json:away.Ionuț Radu.goalsPrevented -->.`
- new: `. The over-performance belongs to the goalkeeper: Barça scored 4 from 2.74<!-- src: raw/statistics.json:statistics[ALL].expectedGoalsOnTarget.home --> xGOT, and Radu finished on minus 1.26<!-- src: raw/lineups.json:away.Ionuț Radu.goalsPrevented; 4 - 2.7446 = 1.2554 -->.`
