# Scrape log: Real Zaragoza v FC Barcelona, Copa del Rey 26/27 Round of 32 (event 17625402)

Scraped 2026-12-13 ~23:36-23:40 UTC with Apify actor zen-studio/sofascore-scraper (runs/datasets in raw/runs.md). Budget cap $1.00 per run; 5 runs.

## Identity check (raw/meta.json; data.json identityCheck: all 10 true)
- Event 17625402: home Real Zaragoza (teamId 2815), away FC Barcelona (teamId 2817). CONFIRMED. (Sofascore slug reads "fc-barcelona-real-zaragoza", Barça first, but homeTeam/awayTeam fields put Zaragoza at home.)
- Competition: Copa del Rey (uniqueTournamentId 329), season "Copa del Rey 26/27", seasonId 104108, roundName "Round of 32" (round 6, cupRoundType 16). CONFIRMED.
- startTimestamp 1797364800 = 2026-12-15T20:00:00Z = 21:00 CET, Tuesday 15 Dec in Spain. CONFIRMED; folder date correct.
- statusType notstarted. CONFIRMED.
- Venue: null in the match record. Zaragoza's team profile lists La Romareda, Zaragoza, capacity 33608 (raw/team-2815-seasonStatistics-squad.json); their Copa R2 home tie was at Ibercaja Estadio, capacity 2000 (raw/zaragoza-match-17619885-core-details-statistics.json). Do not state the venue as fact.
- Managers: Ibai Gómez (805297) v Hans-Dieter Flick (793676). Referee: null (not appointed). Lineups: none (no predicted XI either side, confirmed false).
- Sofascore link: https://www.sofascore.com/football/match/fc-barcelona-real-zaragoza/pgbsrgb#id:17625402

## What was pulled
1. Match 17625402: details, headToHead (87 listed meetings incl. this one), managers, lineups (empty, with Barça missingPlayers), teamStreaks. pregameForm null.
2. Teams 2815 + 2817: seasonStatistics (Zaragoza: Primera Federación 26/27, ranks out of 40 teams across both groups; Barça: LaLiga 26/27), standings, lastMatches (30 each), squad (injury flags). seasonTopPlayers unreadable.
3. Zaragoza's last 3 competitive matches: 16599841 Castilla 0-2 Zaragoza (12 Dec, 1RFEF R16), 16599873 Zaragoza 1-0 Águilas (7 Dec, R15), 17619885 Zaragoza 5-0 Burgos (3 Dec, Copa R2). Full details/stats/lineups/incidents/shotmap/averagePositions/momentum for the two league games; thin coverage for the cup game.
4. 17 players (attributes, characteristics, season stats, season ratings, lastMatches). Zaragoza: Pau Sans, Yussif Saidu, Rubén Díez, Oscar Ureña, Ander Herrera, Sem Westerveld. Barça cup-rotation candidates: Szczęsny, Cancelo, Eric García, Gerard Martín, Balde, Marc Bernal, Gavi, Dani Olmo, Rodri, Gordon, Gabriel Jesus. Plus a season-stats-only pull for 6 more Zaragoza players (Jardí, Espiau, Diego González, Delgado, Cuenca, Pinilla).

## Key facts for the writer (source file in brackets)
- Zaragoza play in Primera Federación (third tier), Group 2: 1st, 37 pts from 16 (11-4-1), 31-13, +18. Next: Cartagena 31, Alcorcón 29. [teams-standings-lastMatches.json]
- Barça: LaLiga 1st, 48 pts from 17 (16-0-1), 68-18, xG 56.26 / xGA 17.76. Real Madrid 2nd on 40. [teams-standings-lastMatches.json]
- Zaragoza league form (team pregameForm): W W W D W. Last 10 all comps: 8 W, 2 D, 0 L. The only league defeat (standings: 1 L) was R1, Gimnàstic 2-0 Zaragoza (Westerveld's seasonRatings, raw/players-seasonRatings-offset7-4.json). [team-2815-seasonStatistics-squad.json, teams-standings-lastMatches.json]
- Barça last 10 all comps: 10 W (incl. Málaga 0-6 on 12 Dec, Man City 2-1 on 8 Dec). teamStreaks: Barça 10 wins in a row, 10/10 over 2.5 goals, first to score 6/6, first-half winner 6/6; Zaragoza 3 wins in a row, 17 unbeaten, 3 without conceding, under 2.5 goals 4/5. [match-h2h-...-lineups.json teamStreaks]
- Zaragoza season ranks (of 40 1RFEF teams): 1st possession (62.6%), shots (127), shots on target (49), key passes (87), clean sheets (10), hit woodwork (7), yellow cards (23); 2nd fewest conceded (13); 3rd goals (31). Home: 13 scored, 3 conceded. [team-2815-seasonStatistics-squad.json]
- Zaragoza shape: 4-2-3-1 in all three recent games. xG: 1.07 v 0.91 at Castilla (won 0-2, 15 shots v 10, 46% possession), 2.21 v 1.07 v Águilas (won 1-0, 71% possession, 18 shots v 9), 3.15 v 0.77 v Burgos (Copa, 5-0). [zaragoza-match-*.json]
- Zaragoza cup run: R1 CD Tudelano 0-4 Zaragoza (27 Oct), R2 Zaragoza 5-0 Burgos (3 Dec). Barça: no previous Copa 26/27 round; this is their first tie. [teams-standings-lastMatches.json]
- Zaragoza scorers known (1RFEF only): Jaume Jardí 6 G + 5 A (16 apps, 2 pens); Oscar Ureña 4; Pau Sans 4 (+2 in the Copa v Burgos, captain that night); Eduardo Espiau 4; Diego González (CB) 3, incl. the winner v Águilas; Yussif Saidu 2 (+2 v Burgos, scored at Castilla). Rubén Díez 5 assists, 28 key passes (team-high among those pulled). Ander Herrera (37) 7 apps, rating 7.19. Westerveld GK 15 starts. These 12 players account for 25 of 31 league goals. [players-profile-*.json, zaragoza-extra-players-seasonStatistics-subset.json]
- Barça rotation candidates (LaLiga 26/27): Gabriel Jesus 5 G in 340 min (10 apps); Gordon 3 G 5 A (16 apps); Olmo 2 G 4 A, 23 key passes; Rodri rating 7.66; Gerard Martín 16 apps 13 starts; Eric García 1 G, xG 1.95; Cancelo 1 G 3 A; Marc Bernal 12 apps; Gavi 1 G in 277 min; Balde 4 apps (132 min); Szczęsny 1 app (45 min, rating 5.8). [players-profile-*.json]
- Availability, Barça (match missingPlayers, all "missing"): Christensen (physical discomfort, to 31 Dec), De Jong (calf), Abdelkarim (thigh), Lamine Yamal (muscle), Xavi Espart (ankle) all to ~10 Jan; Pedri (muscle, to 20 Dec); Bardghji (cruciate, to 28 Feb). Squad injury flags agree exactly. Pesquer (national team before Málaga) no longer listed. Zaragoza: no missing players and no injury flags. [match-h2h-...-lineups.json, team-*-squad.json]
- H2H: Sofascore teamDuel (last 10) Zaragoza 0 / draws 0 / Barça 10. All 86 listed finished meetings: Barça 54 W, 19 D, 13 L. Last meeting 14 Apr 2013, Zaragoza 0-3 Barça (LaLiga). Copa meetings listed: 2005/06 QF (Zaragoza 4-2, Barça 2-1; Zaragoza through on aggregate) and 2006/07 QF (Barça 0-1, Zaragoza 1-2; Barça through on away goals). Manager duel null. H2H streaks: Barça first to score 9/10, first-half winner 10/10. [match-h2h-...-lineups.json]

## Gaps
1. Referee not appointed (null). Venue null in match record (see identity check).
2. No lineups at all (no predicted XI for either side). Barça "likely starters" in data.json are my rotation picks, not Sofascore's. Re-scrape on matchday.
3. Match pregameForm null (cross-league cup tie); league form taken from team records.
4. Team seasonTopPlayers >256KB per team; not saved. Zaragoza scorers reconstructed from 12 individual player pulls (25 of 31 goals accounted for).
5. Zaragoza xG conflict: seasonStatistics expectedGoals 14.77 vs standings row 29.48 for the same 16 games. Also penaltyGoals 4 > penaltiesTaken 2, avgRating null. Treat Zaragoza season xG with caution; per-match xG (above) is fine.
6. Copa R2 v Burgos (17619885): only xG, distance, sprints and cards; no shotmap/momentum/average positions/player stats. Its lineups and incidents are a hand transcription ([T] file), because the inline response was too long to copy verbatim.
7. Referee and venue null in the two Zaragoza league match records.
8. Zaragoza injury data empty: may reflect thin lower-league coverage, not a full squad.
9. Manager head-to-head null. H2H list has no meetings after 2013 (Zaragoza out of LaLiga since).
10. Rubén Díez listed twice in Zaragoza squad (904135 M, 1620354 F); 904135 is the one who plays.
11. Inline reads too long to hand-copy are listed as "(none)" rows in raw/runs.md.
