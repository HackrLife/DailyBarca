# Apify runs and reads: scout report, 11 Dec 2026 (need: No.9)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE). Every run used callOptions.maxTotalChargeUsd = 1.00. Runs started 2026-12-09 ~23:37-23:46 UTC (10 Dec Sydney).
Storage format: every raw/*.json is the whole get-dataset-items response object. [cp] = response saved to disk by the harness and copied unchanged; [W] = small inline response written by hand from the returned text.

## Runs
| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | jXPr0J92b2117sTEa | 92ICcNCZxGvjIz442 | teamIds [2817], teamSections [squad,transfers], teamMatches none | 1 (transfers field not present in output) |
| 2 | 6HNJiRruso8OpOPao | B0j936FrjYzHJQ1jG | tournamentIds [238,37,38,8,17,23,35,34], tournamentSections [seasonInfo,topPlayers] | 8 (~6.6MB; topPlayers ~0.8MB/item, unreadable) |
| 3 | BMn4vk3SqXDBjyzvE | Sv7FbMDCTBbfg0Bbx | tournamentIds [325,155,45,215,39,40,20], tournamentSections [seasonInfo,topPlayers] | 7 (~5.8MB; not read) |
| 4 | e2yeOWgYJWFuWIOtN | Nhcslv7ttRlZUTW6u | tournamentIds [238,37,38,45,215,39], tournamentSections [teams] | 6 |
| 5 | GWb1mdf92DTfldhYM | yFWFBc8pmiTupoPd8 | teamIds = 18 Eredivisie clubs, teamSections [playerStatistics] | 18 |
| 6 | QJyyW7vuBVkLLrduY | VePBoYl5dbbOvy64h | tournamentIds [325,155], tournamentSections [teams] | 2 (not read) |
| 7 | afiYUaGzWEfZINjZc | tPUgefgLQy7a8Vzhb | teamIds = 18 Liga Portugal clubs, teamSections [playerStatistics] | 18 |
| 8 | 5wCO7QrfF3S1CwG6O | aBlofkCqllSAYAesZ | teamIds = 18 Pro League clubs, teamSections [playerStatistics] | 18 |
| 9 | ielKhDO7h4BUSff5X | uA9JC1ThqbbzQhQpe | teamIds = 12 Austria + 12 Switzerland + 12 Denmark clubs, teamSections [playerStatistics] | 36 |
| 10 | LFgV0qUal0sm1xcd8 | 889owAi8eA2qvqcta | playerIds (26 strikers), playerSections [characteristics], playerMatches none | 26 |
| 11 | XQ10CIK1sRfBTxcXZ | TElrhF8dSlzoNbsa2 | playerIds [1188191,1394411,1489193,1413536,1177167,794839], playerSections [attributes,characteristics,careerStatistics,seasonStatistics,seasonRatings,lastMatches,seasonHeatmap], playerMatches none | 6 (order: 1177167,1489193,1188191,1413536,1394411,794839) |
| 12 | tfD0ieEwvxULPEOiW | KabEADRjOhqBC1eg7 | teamIds [2817], teamSections [playerStatistics] | 1 |
| 13 | 62MGeYR0yd8sFPhtV | eMZhtX7YCx9iVf9Pi | playerIds (51 strikers, 600+ min, xG/90>=0.40 or npG/90>=0.50, not in run 10), playerSections [characteristics] | 51 |

## Reads (file <- dataset, fields / offset / limit)
| file | dataset (run) | fields | offset | limit | how |
|---|---|---|---|---|---|
| team-2817-squad.json | 92ICcNCZxGvjIz442 (1) | id,name,manager,squad,squadDepth | 0 | 1 | cp |
| top8-leagues-seasonInfo.json | B0j936FrjYzHJQ1jG (2) | id,name,seasonId,seasonYear,startDate,endDate,seasonInfo.goals,seasonInfo.numberOfCompetitors | 0 | 8 | W |
| feeder-leagues-teams.json | Nhcslv7ttRlZUTW6u (4) | id,name,seasonId,seasonYear,teams | 0 | 6 | cp |
| candidates-profile-26.json | 889owAi8eA2qvqcta (10) | id,name,team,teamId,dateOfBirth,age,position,positions,height,preferredFoot,nationality,marketValue,marketValueCurrency,contractUntil,strengths,weaknesses | 0 | 26 | W |
| agecheck-51-o0-l25.json | eMZhtX7YCx9iVf9Pi (13) | id,name,team,dateOfBirth,age,marketValue,contractUntil | 0 | 25 | W |
| agecheck-51-o25-l26.json | eMZhtX7YCx9iVf9Pi (13) | id,name,team,dateOfBirth,age,marketValue,contractUntil | 25 | 26 | W |
| ned-teamstats-o0-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 0 | 1 | cp |
| ned-teamstats-o1-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 1 | 1 | cp |
| ned-teamstats-o13-l2.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 13 | 2 | cp |
| ned-teamstats-o2-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 2 | 1 | cp |
| ned-teamstats-o3-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 3 | 1 | cp |
| ned-teamstats-o4-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 4 | 1 | cp |
| ned-teamstats-o5-l2.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 5 | 2 | cp |
| ned-teamstats-o7-l2.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 7 | 2 | cp |
| ned-teamstats-o9-l2.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 9 | 2 | cp |
| ned-teamstats-o11-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 11 | 1 | cp |
| ned-teamstats-o12-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 12 | 1 | cp |
| ned-teamstats-o15-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 15 | 1 | cp |
| ned-teamstats-o16-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 16 | 1 | cp |
| ned-teamstats-o17-l1.json | yFWFBc8pmiTupoPd8 (5) | id,name,playerStatistics | 17 | 1 | cp |
| por-teamstats-o0-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 0 | 1 | cp |
| por-teamstats-o1-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 1 | 1 | cp |
| por-teamstats-o2-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 2 | 1 | cp |
| por-teamstats-o3-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 3 | 1 | cp |
| por-teamstats-o4-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 4 | 1 | cp |
| por-teamstats-o5-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 5 | 1 | cp |
| por-teamstats-o6-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 6 | 1 | cp |
| por-teamstats-o7-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 7 | 1 | cp |
| por-teamstats-o8-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 8 | 1 | cp |
| por-teamstats-o9-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 9 | 1 | cp |
| por-teamstats-o10-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 10 | 1 | cp |
| por-teamstats-o11-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 11 | 1 | cp |
| por-teamstats-o12-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 12 | 1 | cp |
| por-teamstats-o13-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 13 | 1 | cp |
| por-teamstats-o14-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 14 | 1 | cp |
| por-teamstats-o15-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 15 | 1 | cp |
| por-teamstats-o16-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 16 | 1 | cp |
| por-teamstats-o17-l1.json | tPUgefgLQy7a8Vzhb (7) | id,name,playerStatistics | 17 | 1 | cp |
| bel-teamstats-o0-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 0 | 1 | cp |
| bel-teamstats-o1-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 1 | 1 | cp |
| bel-teamstats-o2-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 2 | 1 | cp |
| bel-teamstats-o3-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 3 | 1 | cp |
| bel-teamstats-o4-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 4 | 1 | cp |
| bel-teamstats-o5-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 5 | 1 | cp |
| bel-teamstats-o6-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 6 | 1 | cp |
| bel-teamstats-o7-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 7 | 1 | cp |
| bel-teamstats-o8-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 8 | 1 | cp |
| bel-teamstats-o9-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 9 | 1 | cp |
| bel-teamstats-o10-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 10 | 1 | cp |
| bel-teamstats-o11-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 11 | 1 | cp |
| bel-teamstats-o12-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 12 | 1 | cp |
| bel-teamstats-o13-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 13 | 1 | cp |
| bel-teamstats-o14-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 14 | 1 | cp |
| bel-teamstats-o15-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 15 | 1 | cp |
| bel-teamstats-o16-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 16 | 1 | cp |
| bel-teamstats-o17-l1.json | aBlofkCqllSAYAesZ (8) | id,name,playerStatistics | 17 | 1 | cp |
| aut-sui-den-teamstats-o0-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 0 | 1 | cp |
| aut-sui-den-teamstats-o1-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 1 | 1 | cp |
| aut-sui-den-teamstats-o2-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 2 | 1 | cp |
| aut-sui-den-teamstats-o3-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 3 | 1 | cp |
| aut-sui-den-teamstats-o4-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 4 | 1 | cp |
| aut-sui-den-teamstats-o5-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 5 | 1 | cp |
| aut-sui-den-teamstats-o6-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 6 | 1 | cp |
| aut-sui-den-teamstats-o7-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 7 | 1 | cp |
| aut-sui-den-teamstats-o8-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 8 | 1 | cp |
| aut-sui-den-teamstats-o9-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 9 | 1 | cp |
| aut-sui-den-teamstats-o10-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 10 | 1 | cp |
| aut-sui-den-teamstats-o11-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 11 | 1 | cp |
| aut-sui-den-teamstats-o12-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 12 | 1 | cp |
| aut-sui-den-teamstats-o13-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 13 | 1 | cp |
| aut-sui-den-teamstats-o14-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 14 | 1 | cp |
| aut-sui-den-teamstats-o15-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 15 | 1 | cp |
| aut-sui-den-teamstats-o16-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 16 | 1 | cp |
| aut-sui-den-teamstats-o17-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 17 | 1 | cp |
| aut-sui-den-teamstats-o18-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 18 | 1 | cp |
| aut-sui-den-teamstats-o19-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 19 | 1 | cp |
| aut-sui-den-teamstats-o20-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 20 | 1 | cp |
| aut-sui-den-teamstats-o21-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 21 | 1 | cp |
| aut-sui-den-teamstats-o22-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 22 | 1 | cp |
| aut-sui-den-teamstats-o23-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 23 | 1 | cp |
| aut-sui-den-teamstats-o24-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 24 | 1 | cp |
| aut-sui-den-teamstats-o25-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 25 | 1 | cp |
| aut-sui-den-teamstats-o26-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 26 | 1 | cp |
| aut-sui-den-teamstats-o27-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 27 | 1 | cp |
| aut-sui-den-teamstats-o28-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 28 | 1 | cp |
| aut-sui-den-teamstats-o29-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 29 | 1 | cp |
| aut-sui-den-teamstats-o30-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 30 | 1 | cp |
| aut-sui-den-teamstats-o31-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 31 | 1 | cp |
| aut-sui-den-teamstats-o32-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 32 | 1 | cp |
| aut-sui-den-teamstats-o33-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 33 | 1 | cp |
| aut-sui-den-teamstats-o34-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 34 | 1 | cp |
| aut-sui-den-teamstats-o35-l1.json | uA9JC1ThqbbzQhQpe (9) | id,name,playerStatistics | 35 | 1 | cp |
| shortlist-profile-attributes-seasonStatistics.json | TElrhF8dSlzoNbsa2 (11) | id,name,team,age,dateOfBirth,height,preferredFoot,positions,marketValue,contractUntil,strengths,weaknesses,characteristics,attributes,seasonStatistics | 0 | 6 | cp |
| player-1177167-career-ratings-lastMatches.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics,seasonRatings,lastMatches | 0 | 1 | cp |
| player-1489193-career-ratings-lastMatches.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics,seasonRatings,lastMatches | 1 | 1 | cp |
| player-1188191-career-ratings-lastMatches.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics,seasonRatings,lastMatches | 2 | 1 | cp |
| player-1413536-career-ratings-lastMatches.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics,seasonRatings,lastMatches | 3 | 1 | cp |
| player-1394411-career-ratings-lastMatches.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics,seasonRatings,lastMatches | 4 | 1 | cp |
| player-794839-careerStatistics.json | TElrhF8dSlzoNbsa2 (11) | id,name,careerStatistics | 5 | 1 | cp |
| shortlist-heatmap-o0-l3.json | TElrhF8dSlzoNbsa2 (11) | id,name,seasonHeatmap | 0 | 3 | cp |
| shortlist-heatmap-o3-l3.json | TElrhF8dSlzoNbsa2 (11) | id,name,seasonHeatmap | 3 | 3 | cp |
| team-2817-playerStatistics-laliga.json | KabEADRjOhqBC1eg7 (12) | id,name,playerStatistics | 0 | 1 | cp |

## Refused / not persisted reads
- B0j936FrjYzHJQ1jG fields id,name,seasonId,topPlayers limit 1: refused >256KB. fields id,topPlayers.goals offset 3 limit 1: returned only id (array dot-path).
- yFWFBc8pmiTupoPd8 offset 1 limit 2, offset 3 limit 2, offset 11 limit 2, offset 15 limit 3, offset 16 limit 2: refused >256KB; re-read with limit 1.
- TElrhF8dSlzoNbsa2 fields id,name,careerStatistics limit 6 and id,name,seasonRatings,lastMatches limit 6: refused >256KB; offset 5 limit 1 with careerStatistics,seasonRatings,lastMatches refused; split.
- TElrhF8dSlzoNbsa2 fields id,name,seasonRatings,lastMatches offset 5 limit 1 (Gabriel Jesus): returned inline (~30KB), NOT written to raw; not used.
- Sv7FbMDCTBbfg0Bbx, VePBoYl5dbbOvy64h: never read.

## Other Sofascore raw used (already in repo, not re-pulled)
- /home/user/DailyBarca/barcafutbol-memory/matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/lineups-headToHeadMatches.json (lineups.away.missingPlayers = Barça injury/doubt flags with expectedEndDate)
