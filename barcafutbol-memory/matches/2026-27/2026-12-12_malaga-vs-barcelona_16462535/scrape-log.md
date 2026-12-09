# Scrape log: Málaga CF v FC Barcelona, LaLiga 26/27 round 16 (event 16462535)

Scraped 2026-12-09 ~23:36-23:40 UTC with Apify actor zen-studio/sofascore-scraper (runs/datasets in raw/runs.md). Budget cap $1.00 per run; 4 runs.

## Identity check (raw/meta.json; data.json identityCheck: all true)
- Event 16462535: home Málaga CF (teamId 2830), away FC Barcelona (teamId 2817). CONFIRMED.
- Competition: LaLiga (uniqueTournamentId 8), season "LaLiga 26/27", seasonId 97268, round 16 (roundName null). CONFIRMED.
- startTimestamp 1797096600 = 2026-12-12T17:30:00Z (date field 2026-12-12). CONFIRMED.
- statusType notstarted. CONFIRMED.
- Venue La Rosaleda, Malaga (capacity 30044). Managers Juan Funes (816256) v Hans-Dieter Flick (793676). Referee null (not appointed yet). Lineups not confirmed (predicted XIs: Málaga 3-5-2, Barça 4-3-3).
- Sofascore link: https://www.sofascore.com/football/match/malaga-cf-fc-barcelona/rgbsFgb#id:16462535

## What was pulled
1. Match 16462535: details, headToHead, pregameForm, managers, lineups (predicted + missingPlayers), teamStreaks.
2. Teams 2830 + 2817: seasonStatistics (LaLiga 26/27 with league ranks and goal-time distributions), standings (LaLiga total table), lastMatches, squad (injury flags). seasonTopPlayers unreadable (see gaps).
3. Málaga's last 3 LaLiga matches (from lastMatches): 16462511 Sevilla 6-1 Málaga (7 Dec, R15, Málaga 3-5-2), 16421128 Málaga 3-4 Athletic (28 Nov, R14, 4-2-3-1), 16421117 Osasuna 1-0 Málaga (22 Nov, R13, 4-4-2): details, statistics, lineups, incidents, shotmap, averagePositions, momentum.
4. 17 players (attributes, characteristics, LaLiga season stats, season ratings, lastMatches). Málaga: Adrián Niño, Chupete, David Larrubia, Pablo Martínez, Jens-Lys Cajuste. Barça: Raphinha, Fermín López, Gavi, Rodri, Cubarsí, Koundé, Balde, Joan García, Adeyemi, Gordon, Gabriel Jesus, Eric García.

## Key facts for the writer
- Standings: Barça 1st, 45 pts (16 played, 15-0-1, 62-18, xG 52.13 / xGA 16.66). Málaga 20th (last), 5 pts (15 played, 0-5-10, 13-34, xG 14.42 / xGA 27.84). No league win yet.
- Pregame form (Sofascore, LaLiga): Málaga L L L L L (avg rating 6.76); Barça W W W W W (7.51). Barça last 10 all comps include the 2-1 UCL win over Man City on 8 Dec.
- Málaga cup: won both Copa del Rey ties (3-0 at Sporting de Alcázar, 2-0 at CD Coria) - not LaLiga.
- Málaga last 3: xG 0.37 v 2.35 (Sevilla), 1.92 v 3.41 (Athletic), 0.64 v 1.23 (Osasuna). Conceded 4 in the first half v Athletic, 6 at Sevilla.
- Season ranks (LaLiga): Málaga 19th for goals, xG, big chances; 3rd for successful dribbles; 4 errors leading to goal.
- H2H: Sofascore teamDuel (last 10) Málaga 2 / draws 2 / Barça 6. Last meeting 10 Mar 2018, Málaga 0-2 Barça. Manager duel null (no meetings). Return fixture listed for 23 May 2027 (R37).
- Team streaks (all competitions, labelled as such in data.json): Barça 9 wins in a row, 7 without a clean sheet, 10/10 over 2.5 goals, first to score 5/5; Málaga 5/7 over 2.5 goals. H2H 7/8 under 2.5 goals.
- Player highlights (LaLiga): Raphinha 21 goals / 15 apps, xG 15.45, rating 8.17 (NOT in the Sofascore predicted XI, not listed missing). Fermín 8 G + 6 A. Adrián Niño 7 goals in 11 apps (xG 4.07), scored twice v Athletic. Chupete 1 goal from xG 4.21.
- Availability. Barça (match missingPlayers): Pesquer (national team, until 12 Dec 20:30), De Jong (calf), Abdelkarim (thigh), Lamine Yamal (muscle), Pedri (muscle, to ~20 Dec), Bardghji (cruciate ligament), Xavi Espart (ankle) out; Christensen doubtful (physical discomfort). Cancelo and Marc Bernal (missing/doubtful before City) are no longer listed. Málaga: Carlos Dotor (muscle), Julen Lobete (cruciate ligament), Rafa Garrido (hamstring) out; Adam Aznou and Álex Pastor doubtful (muscle). Squad injury flags agree; Pesquer has no squad flag (national team call-up, not injury).

## Gaps
1. Referee not appointed (null).
2. Team seasonTopPlayers: field >256KB per team; not saved. Málaga's dangerous players chosen from predicted-XI season rating breakdowns instead.
3. Optional tournament pull (topPlayers/topTeams) not run (previously unreadable size class); standings taken from team pull.
4. Managers' head-to-head null.
5. Several inline (hand-copy size) responses were superseded by persisted re-reads of the same data; listed as "(none)" rows in raw/runs.md.
