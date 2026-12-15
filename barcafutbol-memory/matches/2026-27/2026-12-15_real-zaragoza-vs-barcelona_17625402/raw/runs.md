# Apify runs and reads: Real Zaragoza v FC Barcelona, Copa del Rey 26/27 Round of 32 (event 17625402)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE). Every run used callOptions.maxTotalChargeUsd = 1.00. Scraped 2026-12-13 ~23:36-23:40 UTC.
Storage format: every raw/*.json is the whole get-dataset-items response object, except the one file marked [T]. Small inline responses were written by hand from the returned text ([W]); large responses were saved by the harness to disk and copied with `cp` ([cp]); [T] = hand transcription of selected fields only.

## Runs
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | bhLLSH7nLpbsLFm9d | P7kIkvhTilcFInTr2 | matchIds ["17625402"], maxItems 1, matchSections [details,headToHead,pregameForm,managers,lineups,teamStreaks] | 1 |
| 2 | 7GmgCaGbHwEwEnxI6 | BgvcwVZsblj90huvI | teamIds ["2815","2817"], teamSections [seasonStatistics,standings,lastMatches,squad,seasonTopPlayers], teamMatches "none" | 2 (item0 = Zaragoza 2815, item1 = Barça 2817) |
| 3 | XaWRr7bfBqaw7zYcx | v8SzBhovLUle0kj9D | matchIds ["16599841","16599873","17619885"], maxItems 3, matchSections [details,statistics,lineups,incidents,shotmap,averagePositions,momentum] | 3 (order: 17619885, 16599841, 16599873) |
| 4 | mGnCpK3XGLqi6bxiu | 5hGvnpVGUaempER3j | playerIds [1469468,2058724,904135,1134431,82474,1050825,50490,138892,876214,1094827,997035,1526618,1103693,789071,794839,914902,827606], playerSections [attributes,characteristics,seasonStatistics,seasonRatings,lastMatches], playerMatches "none" | 17 |
| 5 | glhjy8fV7p5h2AXnm | KFZC7JcaCtz2fX3H4 | playerIds [1384639,1164676,1010352,943253,2165565,966558], playerSections [seasonStatistics], playerMatches "none" (to find Zaragoza's scorers after seasonTopPlayers proved unreadable) | 6 |

No tournament pull: standings come from run 2; topPlayers is in the >256KB size class.

## Reads (file <- dataset, fields / offset / limit)
| file | dataset | read | how |
|---|---|---|---|
| meta.json | P7kIkvhTilcFInTr2 | fields id,slug,customId,date,startTimestamp,startTime,homeTeam,awayTeam,homeTeamId,awayTeamId,homeTeamSlug,awayTeamSlug,statusType,tournament,uniqueTournament,uniqueTournamentId,roundName,round,roundSlug,cupRoundType,season,seasonId,seasonYear,homeManager,awayManager,homeManagerId,awayManagerId,referee,refereeId,refereeCountry,venue,venueCity,venueCapacity,home/awayPregamePosition,home/awayPregameAverageRating,home/awayPregameValue,lineupsConfirmed,headToHeadHomeWins,headToHeadDraws,headToHeadAwayWins,managerHeadToHead*,pregameFormLabel,home/awayPregameForm,home/awayTeamRanking,matchContext,url | W |
| match-h2h-pregameForm-managers-teamStreaks-lineups.json | P7kIkvhTilcFInTr2 | fields headToHead,headToHeadMatches,matchContext,pregameForm,managers,teamStreaks,teamStreaksOdds,lineups | cp |
| teams-standings-lastMatches.json | BgvcwVZsblj90huvI | fields id,name,standings,lastMatches; limit 2 | cp |
| team-2815-seasonStatistics-squad.json | BgvcwVZsblj90huvI | fields id,name,seasonStatistics,pregameForm,manager,venue,venueCity,venueCapacity,squad; offset 0 limit 1 | cp |
| team-2817-seasonStatistics-squad.json | BgvcwVZsblj90huvI | same; offset 1 limit 1 | cp |
| (none) | BgvcwVZsblj90huvI | fields id,name,seasonTopPlayers; offset 0 limit 1 | refused >256KB |
| (none) | v8SzBhovLUle0kj9D | omit lineups,averagePositions,raw; offset 0 limit 1 (17619885, inline) | too long to hand-copy; superseded by the two 17619885 files below |
| zaragoza-match-16599841-details-statistics-incidents-shotmap-momentum.json | v8SzBhovLUle0kj9D | omit lineups,averagePositions,raw; offset 1 limit 1 | cp |
| zaragoza-match-16599873-details-statistics-incidents-shotmap-momentum.json | v8SzBhovLUle0kj9D | same; offset 2 limit 1 | cp |
| (none) | v8SzBhovLUle0kj9D | fields id,lineups,averagePositions; offset 0 limit 1 (17619885, inline) | too long to hand-copy; see [T] file |
| zaragoza-match-16599841-lineups-averagePositions.json | v8SzBhovLUle0kj9D | fields id,lineups,averagePositions; offset 1 limit 1 | cp |
| zaragoza-match-16599873-lineups-averagePositions.json | v8SzBhovLUle0kj9D | same; offset 2 limit 1 | cp |
| (none) | v8SzBhovLUle0kj9D | omit averagePositions; offset 0 limit 1 (re-read hoping for persistence; came back inline) | source of [T] file |
| zaragoza-match-17619885-core-details-statistics.json | v8SzBhovLUle0kj9D | fields id,date,startTime,uniqueTournament,season,round,roundName,homeTeam,awayTeam,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,venue,venueCapacity,referee,homeFormation,awayFormation,lineupsConfirmed,statistics,shotmap,momentum,averagePositions; offset 0 limit 1 | W |
| zaragoza-match-17619885-lineups-incidents-TRANSCRIBED.json | v8SzBhovLUle0kj9D | selected fields (Zaragoza XI, bench names, goals, cards, Zaragoza subs) from the inline reads above | T |
| players-profile-attributes-characteristics-seasonStatistics-offset0-9.json | 5hGvnpVGUaempER3j | omit raw,lastMatches,seasonRatings; offset 0 limit 9 | cp |
| players-profile-attributes-characteristics-seasonStatistics-offset9-8.json | 5hGvnpVGUaempER3j | same; offset 9 limit 8 | cp |
| players-lastMatches-offset0-6.json | 5hGvnpVGUaempER3j | fields id,name,lastMatches; offset 0 limit 6 | cp |
| players-lastMatches-offset6-6.json | 5hGvnpVGUaempER3j | same; offset 6 limit 6 | cp |
| players-lastMatches-offset12-5.json | 5hGvnpVGUaempER3j | same; offset 12 limit 5 | cp |
| players-seasonRatings-offset0-4.json | 5hGvnpVGUaempER3j | fields id,name,seasonRatings; offset 0 limit 4 | cp |
| players-seasonRatings-offset4-4.json | 5hGvnpVGUaempER3j | same; offset 4 limit 4 | cp |
| (none) | 5hGvnpVGUaempER3j | same; offset 8 limit 3 (inline) | superseded by overlapping persisted read below |
| players-seasonRatings-offset7-4.json | 5hGvnpVGUaempER3j | same; offset 7 limit 4 | cp |
| players-seasonRatings-offset11-3.json | 5hGvnpVGUaempER3j | same; offset 11 limit 3 | cp |
| players-seasonRatings-offset14-3.json | 5hGvnpVGUaempER3j | same; offset 14 limit 3 | cp |
| zaragoza-extra-players-seasonStatistics-subset.json | KFZC7JcaCtz2fX3H4 | fields id,name,team,position,age,seasonStatistics.season + seasonStatistics.statistics.{appearances,matchesStarted,minutesPlayed,goals,assists,expectedGoals,expectedAssists,rating,totalShots,keyPasses,bigChancesCreated,penaltyGoals,headedGoals}; limit 6 | W |

Player item order in 5hGvnpVGUaempER3j: 1134431 Oscar Ureña, 1469468 Pau Sans, 82474 Ander Herrera, 789071 Dani Olmo, 794839 Gabriel Jesus, 914902 Anthony Gordon, 827606 Rodri, 2058724 Yussif Saidu, 1050825 Sem Westerveld, 997035 Alejandro Balde, 50490 Wojciech Szczęsny, 1103693 Gavi, 904135 Rubén Díez, 1094827 Gerard Martín, 138892 João Cancelo, 876214 Eric García, 1526618 Marc Bernal.
Overlapping page (seasonRatings offset 7-4) repeats Yussif Saidu from offset 4-4; build_data.py takes the first occurrence.
Item order in KFZC7JcaCtz2fX3H4: Hugo Pinilla, Marcos Cuenca, Eduardo Espiau, Joaquin Delgado, Jaume Jardí, Diego González.

# Review scrape (2026-12-15 ~23:35 UTC, after the final whistle; final score Zaragoza 0-3 Barça)
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| R1 | rFCgUMlsKZ2i0mNHA | FKh7kUWvrZUKQdGXC | matchIds ["17625402"], maxItems 1, matchSections [details,statistics,lineups,incidents,shotmap,managers,bestPlayers,momentum,averagePositions,heatmaps,playerDetails] | 1 (returned details, statistics, incidents, lineups only; no shotmap/momentum/averagePositions/bestPlayers/heatmaps/playerDetails fields; hasXg null) |
| R2 | B3yDyfdWeeAjwSKRe | U7H8vKa4nBMHQmHzH | matchIds ["17625402"], maxItems 1, matchSections [shotmap,momentum,averagePositions,heatmaps,bestPlayers,playerDetails] | 1 (returned shotmap without xG, momentum, averagePositions, bestPlayers, team heatmaps; NO playerDetails) |

Reads (all in raw/review/, [cp] = harness-saved response copied untouched):
- run1-details-statistics-incidents-lineups.json <- FKh7kUWvrZUKQdGXC fields id,slug,date,...,url,statistics,incidents,lineups [cp]
- run2-averagePositions-shotmap-momentum-bestPlayers-teamHeatmaps.json <- U7H8vKa4nBMHQmHzH fields id,averagePositions,shotmap,momentum,bestPlayers,homeTeamHeatmap,awayTeamHeatmap [cp]
- details.json, statistics.json, incidents.json, lineups.json, averagePositions.json, shotmap.json, momentum.json, bestPlayers.json, heatmaps.json: the same two responses split per part in code (json.load / json.dump, values unchanged).
Gaps: no xG/xGOT anywhere for this match (hasXg null, shotmap has no xg field, player stats have no expectedGoals); no playerDetails (no player heatmaps, pass maps or action maps); attendance null.
- R3 L5moYmv7PH7Q1NI49 / zCwYbYc2hbyUAgqCY: teamIds [2817], teamSections [nextMatches,lastMatches,standings]; read fields id,name,manager,nextMatches,lastMatches,standings -> raw/review/team-2817-next-last-standings.json [cp]
