# Apify runs and reads: FC Barcelona v Real Sociedad, LaLiga 26/27 round 17 (event 16462559)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE). Every run used callOptions.maxTotalChargeUsd = 1.00. Scraped 2026-12-19 23:35-23:40 UTC (20 Dec 10:35 Sydney), about 1h40 after the final whistle.
Storage: [W] small inline response written by hand from the returned text; [cp] response persisted by the harness and copied byte for byte; [T] hand transcription of selected fields (inline response too long to copy).

## Runs
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | GcrZmtzlxRdybSJY6 | SCdqWtZIBdiTBiRDS | matchIds ["16462559"], maxItems 1, matchSections [details,statistics,lineups,incidents,shotmap,managers,bestPlayers,momentum,averagePositions,heatmaps,playerDetails] | 1 |
| 2 | OiRidcIAetVAdTK9z | VtPyIh9ozfGFtQQV6 | teamIds ["2817"], teamSections [lastMatches,nextMatches,standings,seasonStatistics,squad], teamMatches "none", maxItems 5 | 1 (only squad/pregameForm/profile fields came back; no lastMatches/standings fields) |
| 3 | ee0uCGQCkNekgZxkD | BncxO1yRjZP9xGjLh | tournamentIds ["8"], tournamentSections [standings], maxItems 1 | 1 |

## Reads
| file | dataset | read | how |
|---|---|---|---|
| details.json | SCdqWtZIBdiTBiRDS | fields id,slug,date,startTime,homeTeam,awayTeam,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,statusType,statusDescription,tournament,roundName,round,season,seasonYear,homeFormation,awayFormation,homeManager,awayManager,referee,venue,attendance,playerOfTheMatch,playerOfTheMatchRating,hasXg,url,lineupsConfirmed | W |
| statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json | SCdqWtZIBdiTBiRDS | fields id,statistics,incidents,momentum,shotmap,averagePositions,bestPlayers | cp |
| lineups.json | SCdqWtZIBdiTBiRDS | fields id,lineups | cp |
| (none) | SCdqWtZIBdiTBiRDS | fields statistics; fields id,statistics,incidents,momentum (both inline, superseded by the cp file above) | - |
| (none) | SCdqWtZIBdiTBiRDS | fields id,heatmaps / id,teamHeatmaps: returned only id (no such field in the item) | gap |
| (none) | SCdqWtZIBdiTBiRDS | fields id,playerDetails,...: refused, over 262144 bytes for the single item | gap |
| team-2817-squad.json | VtPyIh9ozfGFtQQV6 | fields id,name,manager,pregameForm,squad | cp |
| standings-TRANSCRIBED.json | BncxO1yRjZP9xGjLh | fields seasonYear,seasonId,standings (inline) | T |

## Identity check (event-ID rule)
id 16462559; date 2026-12-19; start 2026-12-19T20:00:00Z (21:00 CET); home FC Barcelona, away Real Sociedad; LaLiga 26/27, round 17; status finished; 3-0 (HT 2-0); venue Spotify Camp Nou; referee Francisco Hernandez Maeso. URL https://www.sofascore.com/football/match/real-sociedad-fc-barcelona/rgbszgb#id:16462559 (slug lists Real Sociedad first; home/away fields are authoritative). Standings after the round: Barça 18 played, 17-0-1, 51 pts, Real Sociedad 18 played 25 pts, so this result is counted.
| 4 | xd9YNfZtROZqJErXc | e6g8xXWaBOCeQQSDL | teamIds ["2817"], teamSections [nearEvents], teamMatches "next", matchSections [details], maxItems 3 | 3 |

Read: team-2817-nearEvents-nextMatches.json <- e6g8xXWaBOCeQQSDL fields id,date,startTime,homeTeam,awayTeam,tournament,round,roundName,statusType,url,nearEvents.previousEvent.{id,homeScore,awayScore},nearEvents.nextEvent.{id,startTime,homeTeam,awayTeam,tournament} [W]. Confirms previousEvent = 16462559 (3-0) and next = Espanyol v Barça 16462582 (LaLiga R18, 2 Jan 2027 20:00 UTC), then Sporting Gijón v Barça 17625377 (Copa R16, 6 Jan 2027 11:00 UTC).
