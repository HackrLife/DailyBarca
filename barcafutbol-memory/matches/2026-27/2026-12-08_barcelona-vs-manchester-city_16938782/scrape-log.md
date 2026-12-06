# Scrape log: FC Barcelona v Manchester City, UCL 26/27 league phase MD6 (event 16938782)

Scraped 2026-12-06 ~23:37-23:45 UTC with Apify actor zen-studio/sofascore-scraper (runs/datasets in raw/runs.md). Budget cap $1.00 per run; 7 new runs.

## Identity check (raw/meta.json, raw/headToHeadMatches.json [0])
- Event 16938782: home FC Barcelona (teamId 2817), away Manchester City (teamId 17). CONFIRMED.
- Competition: UEFA Champions League, season "UEFA Champions League 26/27", seasonId 96518, uniqueTournamentId 7, round 6. CONFIRMED.
- startTimestamp 1796760000 = startTime 2026-12-08T20:00:00Z. CONFIRMED.
- statusType notstarted. CONFIRMED. Venue Spotify Camp Nou, Barcelona. Managers Hans-Dieter Flick (793676) v Enzo Maresca (794873). Referee null (not yet appointed). Lineups not confirmed.
- Team IDs confirmed from team datasets: 2817 = FC Barcelona, 17 = Manchester City.

## Recent-match event IDs (from raw/teams-standings-lastMatches-nextMatches.json)

**barcelona last 10 (finished)**

- 16462494 | 2026-12-05 | LaLiga | FC Barcelona 4-1 Celta Vigo | W
- 16462558 | 2026-12-02 | LaLiga | FC Barcelona 2-1 Atlético Madrid | W
- 16421123 | 2026-11-29 | LaLiga | Deportivo de A Coruña 1-5 FC Barcelona | W
- 16939014 | 2026-11-25 | UEFA Champions League | Sabah FK 1-4 FC Barcelona | W
- 16421113 | 2026-11-22 | LaLiga | FC Barcelona 3-2 Villarreal | W
- 16421101 | 2026-11-08 | LaLiga | Atlético Madrid 1-2 FC Barcelona | W
- 16938783 | 2026-11-03 | UEFA Champions League | FC Barcelona 3-0 Aston Villa | W
- 16421091 | 2026-10-31 | LaLiga | FC Barcelona 6-1 Deportivo Alavés | W
- 16421080 | 2026-10-25 | LaLiga | FC Barcelona 1-2 Real Madrid | L
- 16938793 | 2026-10-20 | UEFA Champions League | Paris Saint-Germain 4-2 FC Barcelona | L

**man_city last 10 (finished)**

- 16363700 | 2026-12-05 | Premier League | Brentford 1-1 Manchester City | D
- 16363689 | 2026-12-02 | Premier League | Manchester City 2-0 Leeds United | W
- 16363664 | 2026-11-29 | Premier League | Arsenal 2-2 Manchester City | D
- 16938774 | 2026-11-24 | UEFA Champions League | Manchester City 2-2 SSC Napoli | D
- 16363661 | 2026-11-21 | Premier League | Manchester City 1-1 Fulham | D
- 16363919 | 2026-11-07 | Premier League | Nottingham Forest 3-1 Manchester City | L
- 16938938 | 2026-11-04 | UEFA Champions League | RB Leipzig 2-3 Manchester City | W
- 16363908 | 2026-10-31 | Premier League | Manchester City 0-1 Brighton & Hove Albion | L
- 17124624 | 2026-10-28 | EFL Cup | Manchester City 6-5 Brighton & Hove Albion | W (homeScore/awayScore include shoot-out; display 2-2, pens 4-3)
- 16363892 | 2026-10-24 | Premier League | Aston Villa 2-1 Manchester City | L

**City last-3 match pulls cross-checked against lastMatches (date/opponent/competition/score all match):**

- 16363700 | 2026-12-05 | Premier League R14 | Brentford 1-1 Manchester City | formations City 4-2-3-1 v 4-2-3-1
- 16363689 | 2026-12-02 | Premier League R13 | Manchester City 2-0 Leeds United | formations City 4-2-3-1 v 3-4-2-1
- 16363664 | 2026-11-29 | Premier League R12 | Arsenal 2-2 Manchester City | formations City 4-2-3-1 v 4-2-3-1

## Notes for the writer
- Standings: LaLiga Barça 1st, 45 pts (16 played, 15W 0D 1L, 62-18). PL City 2nd, 27 pts (14 played, 8W 3D 3L, 27-17), 4 behind Arsenal. UCL table before MD6: Barça 4th 12 pts (4-0-1, 18-7), City 8th 10 pts (3-1-1, 14-9).
- Pregame form (UCL, last 5): Barça W W L W W (avg rating 7.99), City W L W W D (7.80).
- H2H teamDuel 6 Barça wins / 1 draw / 1 City win counts 2 friendlies (2022 3-3; 2024 friendly 2-2 decided 4-1 on pens). Competitive UCL only: 6 meetings, Barça 5 W, City 1 W (3-1, 1 Nov 2016). Flick v Maresca managerDuel: Maresca 1-0-0.
- City EFL Cup 6-5 v Brighton (17124624): Sofascore score includes shoot-out; 2-2, City won 4-3 on pens.
- Availability: Barça missing per match lineups: Pesquer (national team), De Jong (calf), Abdelkarim (thigh), Cancelo (muscle), Lamine Yamal (muscle), Marc Bernal (physical discomfort), Pedri (muscle), Xavi Espart (ankle); Christensen doubtful. Squad flags also: Roony Bardghji (cruciate ligament, out). City: no missing players and no injury flags in Sofascore as of scrape.
- League season stats are domestic only (LaLiga 26/27 / PL 26/27). Team-level UCL stats not available (see gaps). Player UCL stats ARE available (season=96518 works for players).
- Player selection. City: Haaland 839956, Enzo Fernández 974505, Doku 934386, Ndiaye 914309 (Semenyo 934354 also scraped, league only). Barça: Raphinha 831005, Fermín López 1153270, Rodri 827606, Cubarsí 1402913, Anthony Gordon 914902 (from Celta XI 5 Dec in the Celta folder's raw/lineups.json; none flagged injured).

## Gaps
1. Team UCL 26/27 season statistics: teams run with season "96518" returned seasonStatistics/standings = null (raw/teams-ucl-season-96518-attempt.json). No team xG/shots/possession for the UCL.
2. Team seasonTopPlayers (run 2): array field >256KB per team, cannot be projected; not saved.
3. UCL topPlayers / topTeams (run 3): each >256KB within one item; not saved.
4. Percentiles: PL playerStatistics (run 8) is one ~928KB array field; unreadable. LaLiga playerStatistics not attempted (same structure). No position-group percentile base.
5. Raw-file naming: player data sits in multi-player files (one tool response each), not player-<id>-*; data.json cites items[id=...].
6. Write-transcribed files (hand-copied small responses): see raw/runs.md; all validated as JSON and spot-checked against the tool output.
