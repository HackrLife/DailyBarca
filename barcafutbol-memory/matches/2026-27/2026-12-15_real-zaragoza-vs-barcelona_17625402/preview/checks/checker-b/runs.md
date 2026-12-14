# Checker B re-pull log (2026-12-13 ~23:56-23:58 UTC)

Actor: zen-studio/sofascore-scraper (actorId Ve99rZEWoDb7nbBBE). Input schema read first. callOptions.maxTotalChargeUsd 1.00 on both runs.

| # | runId | datasetId | input | items |
|---|---|---|---|---|
| B1 | GOJMwW1GVKCIHT5bA | adUahs8cwArPYlHwO | matchIds ["17625402"], maxItems 1, matchSections [details, headToHead, managers, lineups] | 1 |
| B2 | buabp9OLtQuOaElpG | QxtEuPGWfxEdBAfzn | teamIds ["2815","2817"], teamSections [standings, seasonStatistics], teamMatches "none" | 2 (0 = Zaragoza, 1 = Barça) |

Reads (all inline, each < 256 KB):
- adUahs8cwArPYlHwO: fields id,slug,date,startTimestamp,startTime,homeTeam,awayTeam,homeTeamId,awayTeamId,statusType,uniqueTournament,uniqueTournamentId,roundName,round,season,seasonId,homeManager,awayManager,homeManagerId,awayManagerId,referee,refereeId,refereeCountry,venue,venueId,venueCity,venueCapacity,lineupsConfirmed,homeFormation,awayFormation,headToHead*,managerHeadToHead*,headToHead,lineups,matchContext,url -> repull-match-17625402.json
- QxtEuPGWfxEdBAfzn: fields id,name,venue,venueCity,venueCapacity,manager,pregameForm,standings (limit 20); fields id,name,seasonStatistics offset 0 limit 1 and offset 1 limit 1 -> repull-teams-2815-2817.json

Files are hand transcriptions of the fields used for the diff (the inline responses were not persisted to disk by the harness). headToHeadMatches (87-item list) was not re-read; teamDuel totals were.
