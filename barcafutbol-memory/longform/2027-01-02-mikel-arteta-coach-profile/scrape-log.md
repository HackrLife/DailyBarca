# Scrape log: Mikel Arteta coach profile (Arsenal), due Sat 2 Jan 2027

Pulled 30 Dec 2026, 23:37 to 23:41 UTC. Actor zen-studio/sofascore-scraper only, every call capped at maxTotalChargeUsd 1.00. Runs, datasets, inputs and reads: raw/runs.md. Numbers and formulas: data.json, built by `python3 build_data.py` from raw/ only. The tables here are printed from data.json.

**Manager check:** Sofascore names Mikel Arteta (manager ID 794075) as manager of Arsenal (team 42, men, Premier League), on both the search result and the team page. Confirmed.

**Data cut-off:** Fulham 1-2 Arsenal, 30 Dec 2026. All 20 league clubs have played 18.
**Going stale:** Arsenal v Ipswich Town (Premier League), 2027-01-02 15:00 UTC; Arsenal v Brentford (Premier League), 2027-01-05 19:30 UTC; Bradford City v Arsenal (FA Cup), 2027-01-08 19:45 UTC. The Ipswich match is on publication day, so write "after 18 matches" and give the date.

## Where Arsenal stand
| Competition | Pos | P | W | D | L | GF | GA | Pts | xG | xGA |
|---|---|---|---|---|---|---|---|---|---|---|
| Premier League | 1 | 18 | 12 | 5 | 1 | 31 | 16 | 41 | 32.54 | 19.55 |
| Champions League league phase | 9 | 6 | 3 | 2 | 1 | 11 | 8 | 11 | 13.08 | 8.21 |

Lead over Manchester City: 6 points. Table ranks counted in code: xG 5th, fewest xGA 1st, xG difference 1st (12.99). Out of the EFL Cup on penalties at Fleetwood Town (1-1, 5-3), 27 Oct. Community Shield won 3-0 against City.

## Matches picked and why
| Event | Match | Date (UTC) | Competition | Why | Arsenal shape | Ball % | Match xG | Shots |
|---|---|---|---|---|---|---|---|---|
| 16363709 | Arsenal 4-1 Bournemouth | 2026-12-13 | Premier League | Biggest win: joint-largest margin (3) and most goals scored, league | 4-2-3-1 | 54 / 46 | 3.71 / 1.72 | 13 / 18 |
| 16938807 | Arsenal 3-0 LOSC Lille | 2026-10-13 | UEFA Champions League | Biggest win: joint-largest margin (3), Champions League | 4-2-3-1 | 58 / 42 | 1.7 / 0.3 | 16 / 4 |
| 16363650 | Brighton & Hove Albion 3-0 Arsenal | 2026-09-19 | Premier League | Worst defeat: largest losing margin (3) and only league loss | 4-2-3-1 | 60 / 40 | 1.63 / 1.31 | 11 / 17 |
| 16938805 | Arsenal 2-4 Real Madrid | 2026-12-09 | UEFA Champions League | Worst defeat: most goals conceded (4), home, elite opponent | 4-2-3-1 | 50 / 50 | 1.32 / 2.1 | 17 / 11 |
| 16938859 | FC Bayern München 2-2 Arsenal | 2026-10-21 | UEFA Champions League | Elite opponent away: Bayern | 4-3-3 | 54 / 46 | 1.69 / 2.33 | 14 / 13 |
| 16363664 | Arsenal 2-2 Manchester City | 2026-11-29 | Premier League | Elite opponent: second-placed Manchester City, the comparison side | 4-2-3-1 | 56 / 44 | 1.95 / 1.04 | 13 / 15 |
| 16363907 | Liverpool FC 0-1 Arsenal | 2026-11-01 | Premier League | Elite opponent away: Liverpool, a 1-0 win | 4-2-3-1 | 44 / 56 | 0.98 / 1.05 | 10 / 17 |
| 16363749 | Fulham 1-2 Arsenal | 2026-12-30 | Premier League | Most recent match before the pull | 4-2-3-1 | 55 / 45 | 2.88 / 1.17 | 15 / 8 |

Pairs are Arsenal / opponent. Not picked: Coventry 3-0 and the Community Shield 3-0 share the biggest margin of three; Bournemouth has the most goals, Lille covers Europe, and the Shield has no xG. The Fleetwood exit also has no xG.

## Main tables
### Progress by league season
| Season | Pos | Pts | Pts/match | GF | GA | xG/match | xGA/match | Ball % | Shots/match | Shots against/match | Clean sheets | Headed goals |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19/20 | 8 | 56 | 1.47 | 56 | 48 | n/a | n/a | 53.9 | 10.68 | 14.55 | 10 | 5 |
| 20/21 | 8 | 61 | 1.61 | 55 | 39 | n/a | n/a | 53.7 | 12.08 | 10.92 | 12 | 6 |
| 21/22 | 5 | 69 | 1.82 | 61 | 48 | n/a | n/a | 53.0 | 15.5 | 11.18 | 13 | 7 |
| 22/23 | 2 | 84 | 2.21 | 88 | 43 | 1.94 | 1.12 | 59.8 | 15.61 | 9.0 | 14 | 12 |
| 23/24 | 2 | 89 | 2.34 | 91 | 29 | 2.04 | 0.75 | 58.4 | 17.29 | 8.5 | 18 | 17 |
| 24/25 | 2 | 74 | 1.95 | 69 | 34 | 1.62 | 0.92 | 57.0 | 14.37 | 9.53 | 13 | 13 |
| 25/26 | 1 | 85 | 2.24 | 71 | 27 | 1.71 | 0.74 | 56.1 | 14.55 | 8.16 | 19 | 16 |
| 26/27 (18 matches) | 1 | 41 | 2.28 | 31 | 16 | 1.81 | 1.09 | 58.6 | 13.28 | 11.72 | 7 | 4 |

### Before and after 21 November, all competitions
| Period | P | W | D | L | GF | GA | Clean sheets |
|---|---|---|---|---|---|---|---|
| 16 Aug to 7 Nov | 17 | 14 | 2 | 1 | 31 | 11 | 10 |
| 21 Nov to 30 Dec | 10 | 3 | 6 | 1 | 19 | 16 | 0 |

Shoot-outs count as draws. The split date was chosen after seeing the results, so it describes a run of form and explains nothing. Fixture difficulty differs between the two periods.

### Goals by period, league
|  | 1-15 | 16-30 | 31-45 | 46-60 | 61-75 | 76-90 |
|---|---|---|---|---|---|---|
| Scored | 4 | 5 | 4 | 7 | 7 | 4 |
| Conceded | 2 | 0 | 6 | 5 | 1 | 2 |

### Shots by situation, 8 sampled matches only
| Situation | Arsenal shots | Goals | xG | Opponent shots | Goals | xG |
|---|---|---|---|---|---|---|
| open_play | 79 | 11 | 11.23 | 73 | 8 | 6.63 |
| set_piece | 28 | 3 | 3.03 | 29 | 4 | 3.62 |
| penalty | 2 | 2 | 1.58 | 1 | 1 | 0.79 |
| total | 109 | 16 | 15.84 | 103 | 13 | 11.04 |
| of which corner | 16 | 2 | 1.45 | 19 | 3 | 2.86 |
| of which fast-break | 6 | 1 | 2.0 | 18 | 3 | 1.91 |

Set piece = corner, set-piece, free-kick and throw-in-set-piece in the shot map. Penalties are kept apart.

### Comparison, per match unless stated
|  | Arsenal PL | City PL | Barça LaLiga | Arsenal UCL | City UCL | Barça UCL |
|---|---|---|---|---|---|---|
| Goals | 1.72 | 1.89 | 3.94 | 1.83 | 2.5 | 3.33 |
| xG | 1.81 | 1.91 | 3.3 | 2.18 | 2.04 | 2.4 |
| Conceded | 0.89 | 1.22 | 1.0 | 1.33 | 1.83 | 1.33 |
| Shots | 13.28 | 14.94 | 20.5 | 19.17 | 17.0 | 20.17 |
| Shots against | 11.72 | 10.17 | 7.44 | 10.67 | 11.67 | 9.33 |
| Big chances | 3.17 | 3.11 | 5.89 | 4.33 | 4.17 | 6.0 |
| Big chances against | 1.67 | 2.33 | 2.39 | 2.83 | 2.0 | 2.67 |
| Ball % | 58.6 | 61.6 | 68.8 | 56.5 | 58.8 | 64.8 |
| Passes | 511.61 | 597.28 | 707.22 | 532.33 | 593.17 | 644.33 |
| Dribbles completed | 6.72 | 11.28 | 13.11 | 8.33 | 9.33 | 11.67 |
| Share of shots % | 53.1 | 59.5 | 73.4 | 64.2 | 59.3 | 68.4 |
| Shot conversion % | 13.0 | 12.6 | 19.2 | 9.6 | 14.7 | 16.5 |

### Players, Premier League (450+ minutes)
| Player | Min | Starts | Rating | G | A | xG/90 | xA/90 | Key passes/90 | Tackles/90 | Recoveries/90 | Dribbles/90 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Gabriel Magalhães | 1620 | 18 | 7.17 | 2 | 1 | 0.12 | 0.02 | 0.22 | 1.0 | 3.11 | 0.06 |
| David Raya | 1600 | 18 | 7.11 | 0 | 0 | n/a | 0.0 | 0.06 | 0.06 | 10.07 | 0.0 |
| Martin Ødegaard | 1480 | 18 | 7.5 | 5 | 2 | 0.23 | 0.27 | 2.37 | 0.91 | 2.98 | 0.61 |
| Declan Rice | 1390 | 16 | 7.45 | 0 | 6 | 0.04 | 0.22 | 1.68 | 1.29 | 4.34 | 1.04 |
| Kai Havertz | 1321 | 16 | 6.91 | 7 | 2 | 0.36 | 0.1 | 0.61 | 0.34 | 1.29 | 0.34 |
| Riccardo Calafiori | 1094 | 14 | 6.84 | 1 | 2 | 0.1 | 0.1 | 0.9 | 1.32 | 3.13 | 0.08 |
| Ezri Konsa | 1092 | 12 | 7.15 | 1 | 0 | 0.05 | 0.01 | 0.16 | 1.81 | 4.2 | 0.16 |
| Noni Madueke | 1004 | 11 | 7.01 | 2 | 1 | 0.2 | 0.25 | 2.24 | 1.25 | 3.05 | 2.51 |
| Bruno Guimarães | 954 | 11 | 7.2 | 3 | 0 | 0.18 | 0.1 | 1.04 | 1.79 | 5.47 | 0.94 |
| Christos Tzolis | 933 | 12 | 7.13 | 2 | 2 | 0.21 | 0.18 | 1.83 | 0.77 | 3.28 | 0.29 |
| Ben White | 816 | 11 | 7.32 | 0 | 5 | 0.02 | 0.21 | 1.21 | 1.88 | 3.2 | 0.33 |
| Jurriën Timber | 774 | 7 | 6.63 | 1 | 0 | 0.08 | 0.09 | 0.81 | 1.4 | 5.93 | 0.7 |
| Bukayo Saka | 598 | 7 | 7.41 | 3 | 0 | 0.54 | 0.18 | 1.51 | 1.66 | 3.46 | 1.2 |
| Eberechi Eze | 566 | 5 | 6.8 | 2 | 0 | 0.26 | 0.11 | 1.27 | 0.8 | 4.45 | 1.59 |
| Myles Lewis-Skelly | 505 | 6 | 6.88 | 0 | 0 | 0.04 | 0.12 | 0.71 | 1.6 | 3.21 | 0.18 |
| Mikel Merino | 487 | 4 | 6.81 | 0 | 1 | 0.28 | 0.16 | 0.37 | 1.85 | 4.99 | 1.48 |
| Piero Hincapié | 471 | 3 | 6.76 | 2 | 0 | 0.25 | 0.1 | 0.96 | 3.44 | 3.06 | 0.0 |

23 players used in the league; the 11 most used hold 74.7% of the minutes.

**Six system players pulled:** Ødegaard (creator, captain), Rice (midfield, most assists), Gabriel (every league minute, left centre-back), Havertz (striker, top scorer), Calafiori (left-back), Saka (right wing). Saka has only 7 league matches and 598 minutes.

## Warnings for the writer
1. **The 8-match sample is made of extremes.** Quote its totals as "in the eight matches sampled", never as season habits. It mixes 5 league and 3 Champions League matches.
2. **No season set-piece figure exists here.** The sample gives 3 Arsenal goals from 28 set-piece shots. Headed goals (4 in 18 matches, 16 in 38 last season) are the only season-long clue, and a header is not always a set piece.
3. **2019/20 is the whole club season.** The pull does not split it by manager, so it is not Arteta's record.
4. **Brentford 1-1 Arsenal (2 Dec, event 16363679) lists Albert Stuivenberg as Arsenal manager.** The source gives no reason. Check it before writing that Arteta was in the dugout for all 18.
5. **Do not compare distance or sprints between seasons.** The source moves from 104.6 to 120.7 km a match in one year, which looks like a change of definition. Ranks inside 2026/27 are fine: Arsenal are 1st of 20 for distance.
6. **Match xG is revised after match night.** The Fulham match ended about two hours before the pull, so 2.88 v 1.17 may move. Never subtract one source's xG from another's.
7. **Arsenal have played 8 home and 10 away league matches**, so home and away totals are uneven.
8. **Ranks are by value, high to low**, apart from goals conceded. Tackles 19th and interceptions 20th mean few of them, which also follows from having the ball. They are not a quality rank.
9. **Average positions and heatmaps come from ball events**, not tracking. Low y is the right side.
10. **Barça play in LaLiga.** The Champions League columns are the fairer comparison, at 6 matches each.
11. **Sofascore ratings:** the rating version changed for 2026/27, so do not compare ratings with earlier seasons.

## Checks
28 of 28 pass. They cover the manager, the table against the match list, shot maps against team shots and scores, player goals against team goals, and six player pages against the squad rows.

## Gaps
1. seasonTopPlayers (Arsenal, run ChCE9pixwBGdDuKoe): over the 256 KB read limit as one field, and nested reads came back empty. playerStatistics covers the same players.
2. Shot maps were pulled for the 8 sampled matches only. There is no season-long set-piece figure here; do not turn the sample into one.
3. No season xG in the seasonStatistics section for 2019/20 to 2023/24 and 2025/26. League-table xG is used for 2022/23 onwards; none exists for 2019/20 to 2021/22.
4. 2022/23 goals by period cover 16 matches only (40 of 88 goals), so that season is flagged incomplete.
5. Player table is Premier League only. No Champions League player pull was made.
6. No xG for the EFL Cup ties and the Community Shield (hasXg empty in the match list).
7. Heatmaps for Gabriel and Rice both hold exactly 1,499 points, so Sofascore appears to cap them near 1,500. Use the zone shares as shares, never as touch counts.
8. Headed, left-foot and right-foot goals sum to 30 of 31 for 2026/27 in the source; one goal has no body part.
9. Attendance for Fulham v Arsenal (16363749) is empty in the source.
10. Sofascore gives no season PPDA or own final-third pass count in these pulls, so pressing height and field tilt cannot be stated as season figures.

Inline replies were too small for the harness to save as files, so a script copied their exact text from this session's tool-result record into raw/. Nothing was retyped.
