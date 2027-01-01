# Raw Sofascore pulls: Mikel Arteta coach profile (Arsenal, team 42)
Pulled 30 Dec 2026 23:37-23:41 UTC. Actor: zen-studio/sofascore-scraper through the Apify MCP, `callOptions.maxTotalChargeUsd: 1.00` on every call.

Each file is one complete `get-dataset-items` reply, unedited. "harness file (cp)" = copied from the file the harness saved. "inline reply" = the reply text copied by script from this session's own tool-result record, not retyped.

## Runs and inputs
| Run ID | Dataset ID | Input |
|---|---|---|
| vvvdwkCs7UWGk4Adu | 3kJaqDYq0ZJU5f2Pn | `{"searchQueries": ["Arsenal"], "searchTypes": ["teams"], "maxResultsPerQuery": 5, "teamSections": ["squad"], "teamMatches": "none"}` |
| ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings", "lastMatches", "nextMatches", "squad", "seasonTopPlayers", "playerStatistics", "competitions", "achievements", "performance"], "teamMatches": "none"}` |
| dcOYdHJeItWD4kJUr | AVrkmqudcGriJfod4 | `{"teamIds": ["42"], "teamSections": [], "matchSections": ["managers"], "teamMatches": "last", "maxItems": 36}` |
| 8sxnrpiLbhLq7tUkb | TmK1eUONmhcC9fX5C | `{"teamIds": ["42", "2817", "17"], "teamSections": ["seasonStatistics"], "season": "96518", "teamMatches": "none"}` |
| hoyGrI9mSsSPaEbnZ | oz46a0juPr6uUJ8nq | `{"teamIds": ["2817", "17"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none"}` |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | `{"matchIds": ["16363709", "16938807", "16363650", "16938805", "16938859", "16363664", "16363907", "16363749"], "matchSections": ["details", "statistics", "lineups", "incidents", "shotmap", "momentum", "averagePositions", "managers", "bestPlayers"]}` |
| cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | `{"playerIds": ["547410", "856714", "869792", "836705", "957602", "934235"], "playerSections": ["attributes", "characteristics", "seasonStatistics", "seasonRatings", "seasonHeatmap"], "playerMatches": "none", "season": "96668"}` |
| T6bR9vLB4frpSB7sd | eG1wBtchGYXc7octL | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "25/26"}` |
| e4JlIAHd6Iz3mfCaI | BwVd1GvgmJb9SVyq9 | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "24/25"}` |
| QxO8pMiv2T2of6Wjz | mBAQshkpe3DVllu7s | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "23/24"}` |
| Ag3o07qYaazJXUfOi | YdkqtOVsZcqJrnHK8 | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "22/23"}` |
| vBfy8eaJKI0CvO2eW | HpbQngo7MX5NebmYr | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "21/22"}` |
| cL2YxcBcLe1tG6sBF | PsFggPlsuIrvggavw | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "20/21"}` |
| SVKUvdEej2eNzV4qu | UZa99MhgASYMI2jTW | `{"teamIds": ["42"], "teamSections": ["seasonStatistics", "standings"], "teamMatches": "none", "season": "19/20"}` |
| ivPhhAvHIhQwpmY8S | ghEg8ugi6aZ4N5vdy | `{"teamIds": ["42"], "teamSections": ["standings"], "teamMatches": "none", "season": "96518"}` |
| etD4T3aTC3iPeDgPk | DW4xRwqlYvWHTTUYE | `{"teamIds": ["42"], "teamSections": ["seasonStatistics"], "teamMatches": "none", "season": "76953"}` |

## Files and reads
| File | Run ID | Dataset ID | Read | Saved from |
|---|---|---|---|---|
| search-arsenal.json | vvvdwkCs7UWGk4Adu | 3kJaqDYq0ZJU5f2Pn | id,name,gender,country,primaryUniqueTournament,manager,managerId,venue,slug,url; offset 0, limit 20 | inline reply |
| arsenal-matchlist.json | dcOYdHJeItWD4kJUr | AVrkmqudcGriJfod4 | id,name,slug,customId,url,date,startTimestamp,uniqueTournament,uniqueTournamentId,season,seasonId,roundName,round,homeTeam,homeTeamId,awayTeam,awayTeamId,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,homeScorePenalties,awayScorePenalties,winnerCode,statusType,statusDescription,homeManager,awayManager,venue,hasXg; offset 0, limit 40 | inline reply |
| arsenal-2627-seasonstats-standings.json | ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | omit=raw,playerStatistics,seasonTopPlayers,squad,squadDepth,performance,lastMatches,nextMatches,foreignPlayers,nationalPlayers; offset 0, limit 20 | inline reply |
| arsenal-2627-squad-performance.json | ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,squad,performance,lastMatches,nextMatches,squadDepth; offset 0, limit 20 | harness file (cp) |
| ucl2627-seasonstats-ars-fcb-mci.json | 8sxnrpiLbhLq7tUkb | TmK1eUONmhcC9fX5C | id,name,manager,seasonStatistics; offset 0, limit 20 | inline reply |
| league2627-seasonstats-fcb-mci.json | hoyGrI9mSsSPaEbnZ | oz46a0juPr6uUJ8nq | id,name,manager,seasonStatistics; offset 0, limit 20 | inline reply |
| arsenal-2627-playerStatistics.json | ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,playerStatistics; offset 0, limit 20 | harness file (cp) |
| arsenal-pl2526.json | T6bR9vLB4frpSB7sd | eG1wBtchGYXc7octL | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl2425.json | e4JlIAHd6Iz3mfCaI | BwVd1GvgmJb9SVyq9 | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl2324.json | QxO8pMiv2T2of6Wjz | mBAQshkpe3DVllu7s | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl2223.json | Ag3o07qYaazJXUfOi | YdkqtOVsZcqJrnHK8 | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl2122.json | vBfy8eaJKI0CvO2eW | HpbQngo7MX5NebmYr | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl2021.json | cL2YxcBcLe1tG6sBF | PsFggPlsuIrvggavw | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-pl1920.json | SVKUvdEej2eNzV4qu | UZa99MhgASYMI2jTW | id,name,manager,seasonStatistics,standings; offset 0, limit 20 | inline reply |
| arsenal-ucl2526.json | etD4T3aTC3iPeDgPk | DW4xRwqlYvWHTTUYE | id,name,manager,seasonStatistics; offset 0, limit 20 | inline reply |
| match-16363907-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 0, limit 1 | harness file (cp) |
| match-16363907-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 0, limit 1 | harness file (cp) |
| match-16938807-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 1, limit 1 | harness file (cp) |
| match-16938807-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 1, limit 1 | harness file (cp) |
| match-16363650-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 2, limit 1 | harness file (cp) |
| match-16363650-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 2, limit 1 | harness file (cp) |
| match-16363709-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 3, limit 1 | harness file (cp) |
| match-16363709-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 3, limit 1 | harness file (cp) |
| match-16938805-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 4, limit 1 | harness file (cp) |
| match-16938805-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 4, limit 1 | harness file (cp) |
| match-16938859-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 5, limit 1 | harness file (cp) |
| match-16938859-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 5, limit 1 | harness file (cp) |
| match-16363749-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 6, limit 1 | harness file (cp) |
| match-16363749-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 6, limit 1 | harness file (cp) |
| match-16363664-main.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw,lineups; offset 7, limit 1 | harness file (cp) |
| match-16363664-lineups.json | rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | id,name,lineups; offset 7, limit 1 | harness file (cp) |
| players-main-6.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | omit=raw,seasonHeatmap,seasonRatings; offset 0, limit 20 | harness file (cp) |
| players-heatmap-934235.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 0, limit 1 | inline reply |
| players-heatmap-869792.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 1, limit 1 | harness file (cp) |
| players-heatmap-856714.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 2, limit 1 | harness file (cp) |
| players-heatmap-957602.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 3, limit 1 | inline reply |
| players-heatmap-547410.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 4, limit 1 | harness file (cp) |
| players-heatmap-836705.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 5, limit 1 | inline reply |
| players-ratings-934235-869792.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonRatings; offset 0, limit 2 | harness file (cp) |
| players-ratings-856714-957602.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonRatings; offset 2, limit 2 | harness file (cp) |
| players-ratings-547410-836705.json | cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonRatings; offset 4, limit 2 | harness file (cp) |
| ucl2627-standings.json | ivPhhAvHIhQwpmY8S | ghEg8ugi6aZ4N5vdy | id,name,manager,standings; offset 0, limit 20 | inline reply |

## Refused or empty reads
| Run ID | Dataset ID | Read | Result |
|---|---|---|---|
| ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,playerStatistics,seasonTopPlayers; offset 0, limit 20 | over the 262144-byte limit, refused |
| ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,seasonTopPlayers; offset 0, limit 20 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 0, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 1, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 2, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 3, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 4, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 5, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 6, limit 1 | over the 262144-byte limit, refused |
| rYttAKbkDnxJMYk5i | VLwibEUOVnA6KhS2B | omit=raw; offset 7, limit 1 | over the 262144-byte limit, refused |
| ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,seasonTopPlayers.season,seasonTopPlayers.topPlayers.rating,seasonTopPlayers.topPlayers.goals,seasonTopPlayers.topPlayers.expectedGoals,seasonTopPlayers.topPlayers.assists,seasonTopPlayers.topPlayers.expectedAssists,seasonTopPlayers.topPlayers.keyPasses,seasonTopPlayers.topPlayers.tackles,seasonTopPlayers.topPlayers.interceptions; offset 0, limit 20 | returned no seasonTopPlayers fields |
| cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | omit=raw,seasonHeatmap; offset 0, limit 20 | over the 262144-byte limit, refused |
| cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 0, limit 3 | over the 262144-byte limit, refused |
| cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonHeatmap; offset 3, limit 3 | over the 262144-byte limit, refused |
| cb7xTEGDEdVSr9Tc8 | etdeujwnsE3CfMYbp | id,name,seasonRatings; offset 0, limit 20 | over the 262144-byte limit, refused |
| ChCE9pixwBGdDuKoe | bx5gRiaCDAQ6m3hmm | id,name,seasonTopPlayers.topPlayers; offset 0, limit 20 | returned no seasonTopPlayers fields |

## 2 Jan 2027 (Sydney) re-pull, files r0201-*
| Run | Dataset | Input | Files |
|---|---|---|---|
| Jka1Rs8PeelXEurbA | VL3BCBmHHUKtH0mfh | teams 2817, 42: matches, standings, seasonStatistics, squad | r0201-matchlists, r0201-standings-fcb-ars, r0201-arsenal-seasonstats, r0201-fcb-seasonstats |
| qCwBFqAUUmZ1XN0HJ | vqdOe3011vD11w6ST | 8 sampled matches: details, statistics, incidents, shotmap, averagePositions, managers | r0201-match-stats-1/2, r0201-match-shots-1/2, r0201-match-avgpos |
| b9XSKSkl2cQjVUVh0 | DVvPtvnQvmLGb4FBt | teams 42, 2817, season 96518 | r0201-ucl-seasonstats-ars-fcb |
| qIAKHknlhI4C4imuA | bSBl6i0p0f7jYSeGA | team 42 playerStatistics | r0201-arsenal-playerStatistics |
Changes since 30 Dec: Fulham v Arsenal xG 1.14 v 3.04 (was 1.17 v 2.88); league totals moved slightly. The other seven matches are unchanged.
