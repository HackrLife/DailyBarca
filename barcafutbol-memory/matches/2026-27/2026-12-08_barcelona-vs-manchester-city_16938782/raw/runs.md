# Apify runs and reads: FC Barcelona v Manchester City, UCL 26/27 MD6 (event 16938782)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE). Every run used callOptions.maxTotalChargeUsd = 1.00 (run p9jSbWobVnbUwgBtY was started by the caller).
Storage format: every raw/*.json is the whole get-dataset-items response object. Small inline responses were written by hand from the returned text (listed as [W]); large responses were saved by the harness to disk and copied with `cp` ([cp]).

## Runs
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | p9jSbWobVnbUwgBtY | FwQXzI8RDsiCxFE4M | matchIds ["16938782"], matchSections [details,headToHead,pregameForm,managers,lineups,teamStreaks] | 1 |
| 2 | tNSfbmHkOLL0KpQOs | iTsdGphcA5JRgtA8q | teamIds ["2817","17"], teamSections [seasonStatistics,standings,lastMatches,nextMatches,squad,seasonTopPlayers], teamMatches "none" | 2 (item0 = City 17, item1 = Barça 2817) |
| 3 | BhrvMsw78KccZAjq4 | l4Essl80S4nnfAoaa | tournamentIds ["7"], tournamentSections [standings,topPlayers,topTeams], season "26/27" | 1 |
| 4 | gbm2IiqBnic5vaxWu | NUCVBbqeIdjJLWAwO | matchIds ["16363700","16363689","16363664"], matchSections [details,statistics,lineups,incidents,shotmap,averagePositions,momentum], maxItems 3 | 3 (order: 16363689, 16363664, 16363700) |
| 5 | 6oHLXPQ5TaHnLjRGB | XexqhL5CaZrJzBQmP | teamIds ["2817","17"], teamSections [seasonStatistics,standings], teamMatches "none", season "96518" | 2 (both sections null) |
| 6 | SGuVZzjkm2STtcaOi | od7EhZgpB1mx2hz9Y | playerIds [839956,974505,934386,934354,914309,831005,1153270,827606,1402913,914902], playerSections [attributes,characteristics,seasonStatistics,seasonRatings,lastMatches], playerMatches "none" | 10 |
| 7 | hLlI2EOi96R03hLcU | BFS0ketDLbOMXFbVq | playerIds [839956,974505,934386,914309,831005,1153270,827606,1402913,914902], playerSections [seasonStatistics], playerMatches "none", season "96518" | 9 |
| 8 | ZjqrW2jltRbcfSTvN | mQvLaugH0c1vEEG90 | tournamentIds ["17"], tournamentSections [playerStatistics], season "26/27" | 1 (~928KB, unreadable) |

## Reads (file <- dataset, fields / offset / limit)
| file | dataset | read | how |
|---|---|---|---|
| meta.json | FwQXzI8RDsiCxFE4M | fields id,slug,date,startTimestamp,homeTeam,awayTeam,homeTeamId,awayTeamId,statusType,tournament,roundName,round,season,seasonId,homeManager,awayManager,referee,venue,venueCity,homePregamePosition,awayPregamePosition,lineupsConfirmed,headToHeadHomeWins,headToHeadDraws,headToHeadAwayWins,managerHeadToHeadHomeWins,managerHeadToHeadDraws,managerHeadToHeadAwayWins,url | W |
| headToHeadMatches.json | FwQXzI8RDsiCxFE4M | fields headToHeadMatches | W |
| headToHead.json | FwQXzI8RDsiCxFE4M | fields headToHead | W |
| pregameForm.json | FwQXzI8RDsiCxFE4M | fields pregameForm | W |
| homeAwayPregameForm.json | FwQXzI8RDsiCxFE4M | fields homePregameForm,awayPregameForm | W |
| managers.json | FwQXzI8RDsiCxFE4M | fields managers | W |
| lineups.json | FwQXzI8RDsiCxFE4M | fields lineups | W |
| teamStreaks.json | FwQXzI8RDsiCxFE4M | fields teamStreaks | W |
| matchContext.json | FwQXzI8RDsiCxFE4M | fields matchContext | W |
| team-17-seasonStatistics.json | iTsdGphcA5JRgtA8q | fields id,name,seasonStatistics; offset 0 limit 1 | W |
| team-2817-seasonStatistics.json | iTsdGphcA5JRgtA8q | fields id,name,seasonStatistics; offset 1 limit 1 | W |
| teams-lastMatches-nextMatches.json | iTsdGphcA5JRgtA8q | fields id,name,lastMatches,nextMatches; limit 2 | cp (superseded by next file, kept) |
| teams-standings-lastMatches-nextMatches.json | iTsdGphcA5JRgtA8q | fields id,name,standings,lastMatches,nextMatches; limit 2 | cp |
| teams-squad.json | iTsdGphcA5JRgtA8q | fields id,name,squad; limit 2 | cp |
| (none) | iTsdGphcA5JRgtA8q | fields id,name,seasonTopPlayers (limit 1/2) | refused >256KB; dot-path probes returned nothing |
| tournament-7-standings.json | l4Essl80S4nnfAoaa | fields id,name,season,seasonId,seasonYear,standings | cp |
| (none) | l4Essl80S4nnfAoaa | fields id,seasonId,topTeams | refused >256KB; topPlayers not attempted separately (same size class) |
| teams-ucl-season-96518-attempt.json | XexqhL5CaZrJzBQmP | fields id,name,seasonStatistics,standings; limit 2 | W |
| city-matches-details.json | NUCVBbqeIdjJLWAwO | omit statistics,lineups,incidents,shotmap,averagePositions,momentum,raw; limit 3 | W |
| city-match-16363689-statistics-incidents-shotmap-momentum.json | NUCVBbqeIdjJLWAwO | fields id,statistics,incidents,shotmap,momentum; offset 0 limit 1 | cp |
| city-match-16363689-lineups-averagePositions.json | NUCVBbqeIdjJLWAwO | fields id,lineups,averagePositions; offset 0 limit 1 | cp |
| city-match-16363664-statistics-incidents-shotmap-momentum.json | NUCVBbqeIdjJLWAwO | same fields; offset 1 limit 1 | cp |
| city-match-16363664-lineups-averagePositions.json | NUCVBbqeIdjJLWAwO | same fields; offset 1 limit 1 | cp |
| city-match-16363700-statistics-incidents-shotmap-momentum.json | NUCVBbqeIdjJLWAwO | same fields; offset 2 limit 1 | cp |
| city-match-16363700-lineups-averagePositions.json | NUCVBbqeIdjJLWAwO | same fields; offset 2 limit 1 | cp |
| players-profile-attributes-characteristics-seasonStatistics.json | od7EhZgpB1mx2hz9Y | omit raw,lastMatches,seasonRatings; limit 10 | cp |
| players-seasonRatings-offset0-3.json | od7EhZgpB1mx2hz9Y | fields id,name,seasonRatings; offset 0 limit 3 | cp |
| players-seasonRatings-offset3-4.json | od7EhZgpB1mx2hz9Y | fields id,name,seasonRatings; offset 3 limit 4 | cp |
| players-seasonRatings-offset7-3.json | od7EhZgpB1mx2hz9Y | fields id,name,seasonRatings; offset 7 limit 3 | cp |
| players-lastMatches-offset0-5.json | od7EhZgpB1mx2hz9Y | fields id,name,lastMatches; offset 0 limit 5 | cp |
| players-lastMatches-offset5-5.json | od7EhZgpB1mx2hz9Y | fields id,name,lastMatches; offset 5 limit 5 | cp |
| players-seasonStatistics-ucl-96518.json | BFS0ketDLbOMXFbVq | fields id,name,seasonStatistics; limit 9 | cp |
| (none) | mQvLaugH0c1vEEG90 | probe fields playerStatistics.page/pages/total/... | returned nothing; field is a ~928KB array |

Player item order in od7EhZgpB1mx2hz9Y: 974505, 1402913, 914902, 1153270, 839956, 914309, 827606, 934386, 831005, 934354.
Per-player data is grouped in multi-player files (one tool response each) rather than player-<id>-* files, because each read returned several players; data.json cites items[id=...].

## Fresh pull by Checker B (7 Dec 2026), copied unchanged from preview/checkb/ with a 'fresh-' prefix
| # | runId | datasetId | input | file |
|---|---|---|---|---|
| 9 | Pu6ijH5ZWQERaYtS5 | ZKTNrVYMCvVsVHNYI | matchIds [16938782], matchSections [details,headToHead,pregameForm,managers,lineups] | raw/fresh-fresh-pull-summary.json (Checker B's summary of the read: match_identity.referee = "Clement Turpin"; missingPlayers_home incl. Marc Bernal "doubtful") |
| 10 | 8vanv8RHUFriF4wE6 | PcQXCOKItHy59mcow | teamIds [2817,17], teamSections [standings,lastMatches,squad,seasonStatistics] | raw/fresh-team-2817-squad.json, raw/fresh-team-17-squad.json |
| - | CjHwAECaQmzgXfgwH | PVgN7Y7o9WjFuDrSb | redundant retry, not read | - |
Note: fresh-fresh-pull-summary.json is a checker-written summary of the dataset read, not a verbatim get-dataset-items response.

## Orchestrator reads of checker B's fresh match pull (2026-12-07, ~00:15Z)
Run Pu6ijH5ZWQERaYtS5, dataset ZKTNrVYMCvVsVHNYI (matchIds [16938782], sections details,headToHead,pregameForm,managers,lineups; run by checker B).
| File | fields= |
|---|---|
| fresh-match-meta-referee.json | id,slug,date,startTimestamp,homeTeam,awayTeam,statusType,referee,refereeId,refereeCountry,lineupsConfirmed |
| fresh-match-lineups.json | lineups (missingPlayers: Bernal and Christensen type "doubtful") |
Both written with the Write tool from the returned text, verbatim. These replace fresh-fresh-pull-summary.json (a checker-made summary, NOT a dataset response) as the trace for the referee and Bernal; that file stays for reference only.

## Note (9 Dec 2026 review run)
The post-match review pull reuses the names meta.json, lineups.json and managers.json. The preview's versions of those three files (listed above) were moved, unchanged, to preview-meta.json, preview-lineups.json and preview-managers.json. Post-match reads are logged in runs-review.md.

## Post-match review pull (8 Dec 2026, ~23:36-23:39Z)
Runs 2vciIF8Kiyj80Oaut / U0dG5YaiNxhp2Z6zf / 7g1uoKroMnhHpTdxC and every read are logged in runs-review.md.
