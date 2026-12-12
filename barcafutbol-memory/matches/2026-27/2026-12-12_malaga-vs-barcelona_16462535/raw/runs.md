# Apify runs and reads: Málaga CF v FC Barcelona, LaLiga 26/27 R16 (event 16462535)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE). Every run used callOptions.maxTotalChargeUsd = 1.00. Scraped 2026-12-09 ~23:36-23:40 UTC.
Storage format: every raw/*.json is the whole get-dataset-items response object. Small inline responses were written by hand from the returned text ([W]); large responses were saved by the harness to disk and copied with `cp` ([cp]).

## Runs
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | KdlPkFoQNJsiZHr6Z | Akh1VvsaOv1GrMID9 | matchIds ["16462535"], maxItems 1, matchSections [details,headToHead,pregameForm,managers,lineups,teamStreaks] | 1 |
| 2 | vKHtaq9GWKynAzxmp | NZRZIQFXYsrImd9Ie | teamIds ["2830","2817"], teamSections [seasonStatistics,standings,lastMatches,squad,seasonTopPlayers], teamMatches "none" | 2 (item0 = Málaga 2830, item1 = Barça 2817) |
| 3 | ynPWfGYE5BeWIsl6a | Y8p35VdFgRJH4KlUu | matchIds ["16462511","16421128","16421117"], maxItems 3, matchSections [details,statistics,lineups,incidents,shotmap,averagePositions,momentum] | 3 (order: 16421128, 16421117, 16462511) |
| 4 | Oik33p83EPauAMc5S | fb3h8y2vKKPXj3Liw | playerIds [1402927,1913386,1002405,927066,857671,831005,1153270,1103693,827606,1402913,827212,997035,930267,940054,914902,794839,876214], playerSections [attributes,characteristics,seasonStatistics,seasonRatings,lastMatches], playerMatches "none" | 17 |

Optional tournament pull (tournamentIds ["8"]) not run: standings come from run 2; topPlayers/topTeams exceeded the page limit in the previous match folder.

## Reads (file <- dataset, fields / offset / limit)
| file | dataset | read | how |
|---|---|---|---|
| meta.json | Akh1VvsaOv1GrMID9 | fields id,slug,customId,date,startTimestamp,startTime,homeTeam,awayTeam,homeTeamId,awayTeamId,homeTeamSlug,awayTeamSlug,statusType,tournament,uniqueTournamentId,roundName,round,season,seasonId,seasonYear,homeManager,awayManager,homeManagerId,awayManagerId,referee,refereeId,refereeCountry,venue,venueCity,venueCapacity,homePregamePosition,awayPregamePosition,homePregameAverageRating,awayPregameAverageRating,homePregameValue,awayPregameValue,lineupsConfirmed,headToHeadHomeWins,headToHeadDraws,headToHeadAwayWins,managerHeadToHeadHomeWins,managerHeadToHeadDraws,managerHeadToHeadAwayWins,pregameFormLabel,url | W |
| headToHead-matches-matchContext.json | Akh1VvsaOv1GrMID9 | fields headToHead,headToHeadMatches,matchContext | cp |
| pregameForm-managers-teamStreaks.json | Akh1VvsaOv1GrMID9 | fields pregameForm,homePregameForm,awayPregameForm,managers,teamStreaks | W |
| (none) | Akh1VvsaOv1GrMID9 | fields lineups (inline, too long to hand-copy) | superseded by next row |
| lineups-headToHeadMatches.json | Akh1VvsaOv1GrMID9 | fields lineups,headToHeadMatches | cp |
| teams-standings-lastMatches.json | NZRZIQFXYsrImd9Ie | fields id,name,standings,lastMatches; limit 2 | cp |
| (none) | NZRZIQFXYsrImd9Ie | fields id,name,seasonStatistics,pregameForm,manager,venue; limit 2 (inline) | superseded by next two rows |
| (none) | NZRZIQFXYsrImd9Ie | same + squad; limit 2 | refused >256KB |
| team-2830-seasonStatistics-squad.json | NZRZIQFXYsrImd9Ie | fields id,name,seasonStatistics,pregameForm,manager,venue,squad; offset 0 limit 1 | cp |
| team-2817-seasonStatistics-squad.json | NZRZIQFXYsrImd9Ie | same fields; offset 1 limit 1 | cp |
| (none) | NZRZIQFXYsrImd9Ie | fields id,name,seasonTopPlayers; offset 0 limit 1 | refused >256KB; dot-path probe (seasonTopPlayers.goals/.rating/.expectedGoals) returned nothing |
| (none) | Y8p35VdFgRJH4KlUu | omit statistics,lineups,incidents,shotmap,averagePositions,momentum,raw; limit 3 (inline details) | superseded: details are in the per-match files below |
| malaga-match-16421128-details-statistics-incidents-shotmap-momentum.json | Y8p35VdFgRJH4KlUu | omit lineups,averagePositions,raw; offset 0 limit 1 | cp |
| malaga-match-16421117-details-statistics-incidents-shotmap-momentum.json | Y8p35VdFgRJH4KlUu | same; offset 1 limit 1 | cp |
| malaga-match-16462511-details-statistics-incidents-shotmap-momentum.json | Y8p35VdFgRJH4KlUu | same; offset 2 limit 1 | cp |
| (none) | Y8p35VdFgRJH4KlUu | fields id,lineups,averagePositions; limit 3 | refused >256KB |
| malaga-match-16421128-lineups-averagePositions.json | Y8p35VdFgRJH4KlUu | fields id,lineups,averagePositions; offset 0 limit 1 | cp |
| malaga-match-16421117-lineups-averagePositions.json | Y8p35VdFgRJH4KlUu | same; offset 1 limit 1 | cp |
| malaga-match-16462511-lineups-averagePositions.json | Y8p35VdFgRJH4KlUu | same; offset 2 limit 1 | cp |
| (none) | fb3h8y2vKKPXj3Liw | omit raw,lastMatches,seasonRatings; limit 17 | refused >256KB |
| players-profile-attributes-characteristics-seasonStatistics-offset0-9.json | fb3h8y2vKKPXj3Liw | omit raw,lastMatches,seasonRatings; offset 0 limit 9 | cp |
| players-profile-attributes-characteristics-seasonStatistics-offset9-8.json | fb3h8y2vKKPXj3Liw | same; offset 9 limit 8 | cp |
| (none) | fb3h8y2vKKPXj3Liw | fields id,name,seasonRatings,lastMatches (limit 17; 6/6/5) and id,name,seasonRatings (offset 0 limit 6) | refused >256KB |
| players-lastMatches-offset0-6.json | fb3h8y2vKKPXj3Liw | fields id,name,lastMatches; offset 0 limit 6 | cp |
| players-lastMatches-offset6-6.json | fb3h8y2vKKPXj3Liw | same; offset 6 limit 6 | cp |
| players-lastMatches-offset12-5.json | fb3h8y2vKKPXj3Liw | same; offset 12 limit 5 | cp |
| players-seasonRatings-offset0-3.json | fb3h8y2vKKPXj3Liw | fields id,name,seasonRatings; offset 0 limit 3 | cp |
| players-seasonRatings-offset3-3.json | fb3h8y2vKKPXj3Liw | same; offset 3 limit 3 | cp |
| (none) | fb3h8y2vKKPXj3Liw | same; offset 6 limit 3 and offset 15 limit 2 (inline) | superseded by overlapping persisted reads below |
| players-seasonRatings-offset5-4.json | fb3h8y2vKKPXj3Liw | same; offset 5 limit 4 | cp |
| players-seasonRatings-offset9-3.json | fb3h8y2vKKPXj3Liw | same; offset 9 limit 3 | cp |
| players-seasonRatings-offset12-3.json | fb3h8y2vKKPXj3Liw | same; offset 12 limit 3 | cp |
| players-seasonRatings-offset14-3.json | fb3h8y2vKKPXj3Liw | same; offset 14 limit 3 | cp |

Player item order in fb3h8y2vKKPXj3Liw: 827606 Rodri, 827212 Koundé, 1402913 Cubarsí, 940054 Adeyemi, 794839 Gabriel Jesus, 1913386 Chupete, 1103693 Gavi, 1153270 Fermín López, 997035 Balde, 1402927 Adrián Niño, 914902 Gordon, 927066 Pablo Martínez, 876214 Eric García, 1002405 Larrubia, 831005 Raphinha, 930267 Joan García, 857671 Cajuste.
Overlapping pages (seasonRatings offset 5-4 / 14-3) repeat a player already in a previous file; build_data.py takes the first occurrence.

## Refresh 2026-12-10 ~23:37 UTC (files named refresh-2026-12-11-*)
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 5 | 9zC965QQyiEWIr5So | 8AcUFX4YG2t2gJsSt | matchIds ["16462535"], maxItems 1, matchSections [details,managers,lineups], maxTotalChargeUsd 1.00 | 1 |

| file | dataset | read | how |
|---|---|---|---|
| refresh-2026-12-11-details.json | 8AcUFX4YG2t2gJsSt | fields id,slug,startTimestamp,homeTeam,awayTeam,statusType,tournament,season,referee,venue,homeManager,awayManager | W |
| refresh-2026-12-11-managers.json | 8AcUFX4YG2t2gJsSt | fields managers | W |
| refresh-2026-12-11-lineups.json | 8AcUFX4YG2t2gJsSt | fields lineups | W |

## Post-match (review) runs, 13 Dec 2026 run (Sydney 10:35), files in raw/review/
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| R1 | bYm9G31CNDFZwEn5J | 5QADQNf14ZkvBOaPG | matchIds ["16462535"], maxItems 1, matchSections [details,statistics,lineups,incidents,shotmap,managers,bestPlayers,momentum,averagePositions,heatmaps,playerDetails] | 1 |
| R2 | u50EkCuoTZDHHDCxc | xBNi6WeY5fOzx0Pzw | teamIds ["2817"], teamSections [lastMatches,nextMatches,standings,seasonStatistics,squad], teamMatches "none", maxItems 5 | 1 |

| file | dataset | read | how |
|---|---|---|---|
| review/meta.json | 5QADQNf14ZkvBOaPG | fields id,slug,date,startTimestamp,homeTeam,awayTeam,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,statusType,tournament,roundName,round,season,seasonId,homeFormation,awayFormation,homeManager,awayManager,referee,venue,attendance,playerOfTheMatch,playerOfTheMatchRating,url | W |
| review/statistics-incidents-lineups.json | 5QADQNf14ZkvBOaPG | fields statistics,incidents,lineups | cp |
| review/shotmap-momentum-averagePositions-bestPlayers.json | 5QADQNf14ZkvBOaPG | fields shotmap,momentum,averagePositions,bestPlayers | cp |
| review/heatmaps.json | 5QADQNf14ZkvBOaPG | fields heatmaps | W (empty object: section not returned) |
| (none) | 5QADQNf14ZkvBOaPG | fields playerDetails | refused >256KB (single item, cannot page) |
| review/team-2817-postmatch-noSquad.json | xBNi6WeY5fOzx0Pzw | omit squad | cp |
