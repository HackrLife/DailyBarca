# Raw Sofascore pulls: Pedri vs Vitinha (prep, Mon 28 Dec 2026 Sydney)
Actor: zen-studio/sofascore-scraper via the Apify MCP (`call-actor`, `callOptions.maxTotalChargeUsd: 1.00`). Every file is a `get-dataset-items` response persisted by the harness and copied here with `cp`. Nothing was re-typed. 8 new runs, about 57 dataset reads in this session.

IDs: Pedri **992587** (team 2817), Vitinha **902029** (team 1644). Seasons: LaLiga 26/27 97268, Ligue 1 26/27 96127, UCL 26/27 96518, UCL 25/26 76953.

## Runs already made by the orchestrator (datasets reused)
| File | Run ID | Dataset ID | Input / read |
|---|---|---|---|
| profile-season-laliga2627.json | n0fGaNG9PVT24UPXZ | vUPDvH8PnTmVyWE37 | De Jong (offset 0) + Pedri (offset 1), LaLiga 26/27, all sections; everything except career, lastMatches, heatmap. Moved from the De Jong folder |
| careerStatistics-offset1.json | same | same | offset 1, Pedri careerStatistics. Moved |
| pedri-lastmatches-heatmap.json | same | same | offset 1, limit 1, fields=id,name,lastMatches,seasonHeatmap |
| ucl2627-full.json | GRn2sgVQshXrX3Yaw | Awnrf7MbRiYOjsNaL | UCL 26/27, De Jong + Pedri. Moved |
| pedri-laliga2526-season-ratings-lastmatches.json | WIbGiVP96zwPPktOa | DlDES2ufrce2QH5UY | **offset 0 = Pedri**, resolved to LaLiga 25/26 (77559); fields=id,name,seasonStatistics,seasonRatings,lastMatches. Offset 1 = De Jong (read, not saved) |
| laliga-teams-standings.json | k0FSS5LmNH5cRDpUY | F3p6dtjcqCI6z0kml | LaLiga teams + standings. Moved |
| team-2817-squad.json | V50ADe25CX1bAEOgz | AeDaWxPfxQzt6Htws | Barça squad. Moved |
| vitinha-ligue1-2627-full.json | q0EE8Y2cOexe2E4I6 | HM0FchExXrgYx5nlW | Vitinha Ligue 1 26/27; omit=raw (no heatmap section in this run) |

## New runs
| File | Run ID | Dataset ID | Input / read |
|---|---|---|---|
| vitinha-ucl2627-full.json | Udag1633rsViPRxRD | 4jbYMsEbbkPe6rGlA | playerIds [902029], playerSections [seasonStatistics, seasonRatings, lastMatches, seasonHeatmap, careerStatistics, attributes, characteristics], season "96518"; omit=raw,careerStatistics |
| vitinha-careerStatistics.json | same | same | fields=id,name,careerStatistics |
| match-16938793/details-statistics-incidents-momentum.json | lMGiKmnke1wsI74A5 | CSvcZCmH2Ne2ctohc | matchIds [16938793], matchSections [statistics, lineups, incidents, shotmap, averagePositions, heatmaps, playerDetails, momentum]; match details fields + statistics, incidents, momentum |
| match-16938793/lineups.json | same | same | fields=id,name,lineups |
| match-16938793/shotmap-averagePositions.json | same | same | fields=id,name,shotmap,averagePositions |
| ligue1-teams-standings.json | xsVWmFR2pnzFBOYKP | Xa4O8FIKqn8xYJnvr | tournamentIds [34], tournamentSections [teams, standings]; full item. Confirms Ligue 1 26/27, season 96127, 18 clubs |
| teamstats/laliga-* (20) | 20oGoGsLR6LNcth6Z | 8WSzAUKPuB3ovAf38 | teamIds = 20 LaLiga clubs, teamSections [playerStatistics], teamMatches none; one club per read, fields=id,name,playerStatistics |
| teamstats/ligue1-* (18) | 6OlN76l6drqcCrShO | LCaldgPh24yTwTorM | teamIds = 18 Ligue 1 clubs, same input and read |
| vitinha-ligue1-2627-heatmap-full.json | 7ElMidEyquK9hvasO | b6o4FaYyHksDKjLOe | playerIds [902029], [seasonStatistics, seasonRatings, seasonHeatmap, lastMatches], season "96127"; omit=raw |
| ucl2526-season-ratings-both.json | iRwSjKAmjUcR4PNa0 | UAY3VFFW1TIaFp0R8 | playerIds [992587, 902029], [seasonStatistics, seasonRatings, lastMatches], season "76953"; used to find the 25/26 meeting (event 14566650) |
| match-14566650-psg-2526.json | 93sm5TmY9YZ77j5Zp | 9vqGO3LZaP4IF4vz2 | matchIds [14566650], matchSections [details, statistics, lineups, incidents, averagePositions]; omit=raw |

## Team statistics files (offset = position in the dataset, which is not the input order)
| File | Offset | Club |
|---|---|---|
| teamstats/laliga-o00-team-2825.json | 0 | Athletic Club |
| teamstats/laliga-o01-team-2859.json | 1 | Getafe |
| teamstats/laliga-o02-team-2814.json | 2 | Espanyol |
| teamstats/laliga-o03-team-2835.json | 3 | Real Racing Club |
| teamstats/laliga-o04-team-2817.json | 4 | FC Barcelona |
| teamstats/laliga-o05-team-2829.json | 5 | Real Madrid |
| teamstats/laliga-o06-team-2830.json | 6 | Málaga CF |
| teamstats/laliga-o07-team-2828.json | 7 | Valencia |
| teamstats/laliga-o08-team-2824.json | 8 | Real Sociedad |
| teamstats/laliga-o09-team-2846.json | 9 | Elche |
| teamstats/laliga-o10-team-2821.json | 10 | Celta Vigo |
| teamstats/laliga-o11-team-2818.json | 11 | Rayo Vallecano |
| teamstats/laliga-o12-team-2849.json | 12 | Levante UD |
| teamstats/laliga-o13-team-2819.json | 13 | Villarreal |
| teamstats/laliga-o14-team-2832.json | 14 | Deportivo de A Coruña |
| teamstats/laliga-o15-team-2816.json | 15 | Real Betis |
| teamstats/laliga-o16-team-2820.json | 16 | Osasuna |
| teamstats/laliga-o17-team-2885.json | 17 | Deportivo Alavés |
| teamstats/laliga-o18-team-2836.json | 18 | Atlético Madrid |
| teamstats/laliga-o19-team-2833.json | 19 | Sevilla |
| teamstats/ligue1-o00-team-1648.json | 0 | RC Lens |
| teamstats/ligue1-o01-team-1658.json | 1 | Stade Rennais |
| teamstats/ligue1-o02-team-1644.json | 2 | Paris Saint-Germain |
| teamstats/ligue1-o03-team-1681.json | 3 | Toulouse |
| teamstats/ligue1-o04-team-1653.json | 4 | AS Monaco |
| teamstats/ligue1-o05-team-1684.json | 5 | Angers |
| teamstats/ligue1-o06-team-1656.json | 6 | Lorient |
| teamstats/ligue1-o07-team-1715.json | 7 | Stade Brestois |
| teamstats/ligue1-o08-team-1643.json | 8 | LOSC Lille |
| teamstats/ligue1-o09-team-1649.json | 9 | Olympique Lyonnais |
| teamstats/ligue1-o10-team-1672.json | 10 | Le Mans |
| teamstats/ligue1-o11-team-1662.json | 11 | Le Havre |
| teamstats/ligue1-o12-team-1659.json | 12 | RC Strasbourg |
| teamstats/ligue1-o13-team-1646.json | 13 | AJ Auxerre |
| teamstats/ligue1-o14-team-1641.json | 14 | Olympique de Marseille |
| teamstats/ligue1-o15-team-6070.json | 15 | Paris FC |
| teamstats/ligue1-o16-team-1652.json | 16 | Troyes |
| teamstats/ligue1-o17-team-1661.json | 17 | OGC Nice |

## Refused or empty reads
- CSvcZCmH2Ne2ctohc `playerDetails`: over 256 KB, refused. `heatmaps`: empty. `playerDetails.<playerId>`: empty.
- CSvcZCmH2Ne2ctohc everything except lineups, heatmaps, playerDetails in one read: over 256 KB; re-read in parts.
- DlDES2ufrce2QH5UY offset 1 with heatmap: over 256 KB, refused twice.

## Used from elsewhere in the repo (not copied)
- Pedri lineups: longform/2026-12-16-rodri-vs-marc-bernal/raw/lineups/ (23 files) and matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/lineups.json + details.json.
- Pedri substitutions: longform/2026-12-23-raphinha-profile/raw/incidents/, the Real Sociedad statistics-incidents file and matches/2026-27/2026-12-05_barcelona-vs-celta-vigo_16462494/raw/incidents.json.
