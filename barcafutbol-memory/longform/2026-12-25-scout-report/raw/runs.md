# Apify runs and reads: scout report, 25 Dec 2026 (need: left-footed centre-back)

Actor zen-studio/sofascore-scraper, every run capped at USD 1.00. Runs 2026-12-23 23:35-23:41 UTC (24 Dec Sydney). Every raw/*.json is the whole get-dataset-items response, saved unchanged.

## Runs
| runId | datasetId | input |
|---|---|---|
| 6gOMmfX20CzIVJM03 | KaVSufQ2DVoIwcPb4 | teamIds [2817] + teamSections lastMatches,nextMatches,standings,seasonStatistics,squad, teamMatches both, maxItems 30 (match check) |
| C11g0JBOK4pc12WfD | hkNmMevRzNB9Duaoq | teamIds [2817], squad,playerStatistics,standings,lastMatches,nextMatches |
| VqEQcgmoTd4a3xRcx | hvbJjWRZOpp6459CE | tournamentIds [35,34,23,17,18], teams |
| 7hQoWA1JTd0eLrZef | 92lUPodYqnpg59clJ | teamIds = 18 Bundesliga + 18 Ligue 1 clubs, playerStatistics |
| 95jp3X52yZNXu6NTx | Zwy3fDIkrhLD1WS0h | 89 feeder-league centre-backs, characteristics |
| 2Ck80ihQ9fynUa1Ek | SVBOTbD36ICCTQJ4e | 93 Bundesliga/Ligue 1 centre-backs, characteristics |
| L08UdgIhIv2scqeak | mT3QTgTHndHEgfvuu | playerIds 1000228,1012650,1567317,1132765,976421,1094827,1402913; attributes,characteristics,transfers,nationalTeam,careerStatistics,seasonStatistics,seasonRatings,lastMatches,seasonHeatmap |
| 4XxOsKYNJUrRUOwbK | I9LBlAiuz9WtF4Mo5 | teamIds = 18 Eredivisie clubs, playerStatistics |
| kqeDLJ8ntR9I1JqAf | t4F3iKUgvQNokhN1G | teamIds [2953] Ajax, seasonStatistics,standings,lastMatches,nextMatches |
| H3MgGbpEQeVuh63PY | A1gBYun1bbkBBe78i | matchIds 16312124,16316804,16316874 |
| ToLuVRFdTg8BTIOiM | 2ZHp9DRuwIIceKCIG | matchIds 16312144,16945614 |
| 4LvWiQ1XcIHIWyhsr | BkDJ7nVIbq2cHfbwq | 13 other Ajax league matches Baas played in; details,lineups,averagePositions |

## Reads
| file | dataset | fields returned | offset | limit |
|---|---|---|---|---|
| feeder-cb-profiles-89.json | Zwy3fDIkrhLD1WS0h | id,name,team,dateOfBirth,preferredFoot,height,positions,marketValue,contractUntil,strengths,weaknesses | 0 | 100 |
| ger-fra-cb-profiles-93.json | SVBOTbD36ICCTQJ4e | id,name,team,dateOfBirth,preferredFoot,height,positions,marketValue,contractUntil,strengths,weaknesses | 0 | 100 |
| ger-fra-team-managers.json | 92lUPodYqnpg59clJ | id,name,tournament,manager | 0 | 40 |
| ger-fra-teamstats-o0-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 0 | 2 |
| ger-fra-teamstats-o10-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 10 | 1 |
| ger-fra-teamstats-o11-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 11 | 1 |
| ger-fra-teamstats-o12-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 12 | 2 |
| ger-fra-teamstats-o14-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 14 | 2 |
| ger-fra-teamstats-o16-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 16 | 1 |
| ger-fra-teamstats-o17-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 17 | 1 |
| ger-fra-teamstats-o18-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 18 | 2 |
| ger-fra-teamstats-o2-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 2 | 2 |
| ger-fra-teamstats-o20-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 20 | 2 |
| ger-fra-teamstats-o22-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 22 | 1 |
| ger-fra-teamstats-o23-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 23 | 1 |
| ger-fra-teamstats-o24-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 24 | 1 |
| ger-fra-teamstats-o25-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 25 | 1 |
| ger-fra-teamstats-o26-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 26 | 1 |
| ger-fra-teamstats-o27-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 27 | 1 |
| ger-fra-teamstats-o28-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 28 | 2 |
| ger-fra-teamstats-o30-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 30 | 2 |
| ger-fra-teamstats-o32-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 32 | 1 |
| ger-fra-teamstats-o33-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 33 | 1 |
| ger-fra-teamstats-o34-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 34 | 1 |
| ger-fra-teamstats-o35-l1.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 35 | 1 |
| ger-fra-teamstats-o4-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 4 | 2 |
| ger-fra-teamstats-o6-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 6 | 2 |
| ger-fra-teamstats-o8-l2.json | 92lUPodYqnpg59clJ | id,name,playerStatistics | 8 | 2 |
| match-16312108-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 6 | 1 |
| match-16312114-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 7 | 1 |
| match-16312124-incidents-shotmap-averagePositions.json | A1gBYun1bbkBBe78i | id,slug,incidents,shotmap,averagePositions | 1 | 1 |
| match-16312124-statistics-lineups.json | A1gBYun1bbkBBe78i | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,statusType,homeFormation,awayFormation,homeManager,awayManager,statistics,lineups | 1 | 1 |
| match-16312128-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 4 | 1 |
| match-16312144-lineups.json | 2ZHp9DRuwIIceKCIG | id,slug,date,round,tournament,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups | 1 | 1 |
| match-16316775-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 12 | 1 |
| match-16316781-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 3 | 1 |
| match-16316782-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 11 | 1 |
| match-16316798-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 8 | 1 |
| match-16316804-incidents-shotmap-averagePositions.json | A1gBYun1bbkBBe78i | id,slug,incidents,shotmap,averagePositions | 2 | 1 |
| match-16316804-statistics-lineups.json | A1gBYun1bbkBBe78i | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,statusType,homeFormation,awayFormation,homeManager,awayManager,statistics,lineups | 2 | 1 |
| match-16316813-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 0 | 1 |
| match-16316821-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 5 | 1 |
| match-16316835-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 9 | 1 |
| match-16316853-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 1 | 1 |
| match-16316858-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 10 | 1 |
| match-16316872-lineups-averagePositions.json | BkDJ7nVIbq2cHfbwq | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups,averagePositions | 2 | 1 |
| match-16316874-preview.json | A1gBYun1bbkBBe78i | id,slug,date,round,homeTeam,awayTeam,homeScore,awayScore,statusType,homeFormation,awayFormation,homeManager,awayManager,statistics,lineups,incidents,shotmap,averagePositions | 0 | 1 |
| match-16945614-lineups.json | 2ZHp9DRuwIIceKCIG | id,slug,date,round,tournament,homeTeam,awayTeam,homeScore,awayScore,homeFormation,awayFormation,lineups | 0 | 1 |
| ned-teamstats-o0-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 0 | 1 |
| ned-teamstats-o1-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 1 | 1 |
| ned-teamstats-o10-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 10 | 1 |
| ned-teamstats-o11-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 11 | 1 |
| ned-teamstats-o12-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 12 | 1 |
| ned-teamstats-o13-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 13 | 1 |
| ned-teamstats-o14-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 14 | 1 |
| ned-teamstats-o15-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 15 | 1 |
| ned-teamstats-o16-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 16 | 1 |
| ned-teamstats-o17-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 17 | 1 |
| ned-teamstats-o2-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 2 | 1 |
| ned-teamstats-o3-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 3 | 1 |
| ned-teamstats-o4-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 4 | 1 |
| ned-teamstats-o5-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 5 | 1 |
| ned-teamstats-o6-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 6 | 1 |
| ned-teamstats-o7-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 7 | 1 |
| ned-teamstats-o8-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 8 | 1 |
| ned-teamstats-o9-l1.json | I9LBlAiuz9WtF4Mo5 | id,name,playerStatistics | 9 | 1 |
| player-1000228-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 6 | 1 |
| player-1000228-seasonHeatmap.json | mT3QTgTHndHEgfvuu | id,name,seasonHeatmap | 6 | 1 |
| player-1012650-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 3 | 1 |
| player-1094827-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 5 | 1 |
| player-1094827-seasonHeatmap.json | mT3QTgTHndHEgfvuu | id,name,seasonHeatmap | 5 | 1 |
| player-1132765-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 2 | 1 |
| player-1402913-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 4 | 1 |
| player-1402913-seasonHeatmap.json | mT3QTgTHndHEgfvuu | id,name,seasonHeatmap | 4 | 1 |
| player-1567317-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 1 | 1 |
| player-976421-career-ratings-lastMatches.json | mT3QTgTHndHEgfvuu | id,name,careerStatistics,seasonRatings,lastMatches | 0 | 1 |
| player-976421-seasonHeatmap.json | mT3QTgTHndHEgfvuu | id,name,seasonHeatmap | 0 | 1 |
| shortlist-profile-attributes-seasonStatistics.json | mT3QTgTHndHEgfvuu | id,name,team,age,dateOfBirth,height,preferredFoot,nationality,positions,marketValue,marketValueCurrency,contractUntil,strengths,weaknesses,characteristics,attributes,transfers,nationalTeamStatistics,seasonStatistics | 0 | 20 |
| team-2817-matchcheck.json | KaVSufQ2DVoIwcPb4 | id,type,tournament,manager | 0 | 30 |
| team-2817-playerStatistics-matches.json | hkNmMevRzNB9Duaoq | id,name,playerStatistics,standings,lastMatches,nextMatches | 0 | 20 |
| team-2817-squad.json | hkNmMevRzNB9Duaoq | id,name,manager,squad,squadDepth | 0 | 20 |
| team-2953-ajax.json | t4F3iKUgvQNokhN1G | id,name,manager,pregameForm,seasonStatistics,standings,lastMatches,nextMatches | 0 | 20 |
| top-leagues-teams.json | hvbJjWRZOpp6459CE | id,name,seasonId,seasonYear,teams | 0 | 20 |

Refused over 256 KB and re-read one item at a time: several two-item pages of 92lUPodYqnpg59clJ, BkDJ7nVIbq2cHfbwq, 2ZHp9DRuwIIceKCIG, A1gBYun1bbkBBe78i and the grouped heatmap reads.
Not read: heatmaps of Touré (1012650), Zabransky (1567317), Willemsen (1132765), in mT3QTgTHndHEgfvuu at offsets 3, 1 and 2.
Reused from 10 Dec: ../2026-12-11-scout-report/raw/*teamstats* for POR, BEL, AUT, SUI, DEN (NED was re-pulled).

## 25 Dec 2026 (Sydney) runs
| file | dataset | run |
|---|---|---|
| refresh-25dec-team-2817-lastMatches.json | QJtwcneU5L1QDE5SQ | osI0En1AAJYoSCO5Y |
| refresh-25dec-player-1000228-*.json | qgy0kfBbxqqh7EKJk | NEdFwadHa2c40IdXi |
| pool-cb-profiles-142.json (143 rows) | GgcDaFUdTnAM4W0jQ | xKauMIGTw7ye94i9V |
| player-1890313-profile-seasonStatistics.json | IuOkkRavUnmiT0K9N | tgZQOgeaAs9QLzZaA |
| Checker B re-pull (not saved) | 2pGwZdFpLp0kdlm3D, 6xzyf2VmEtWaSpxBE | BZRQLao7XCmYQtUOy, qgSB7HxqYtPK7707w |

Atlético line-up (16462558): ../../2026-12-06-weekly-compilation/raw/atleti_lineups.json. City line-up (16938782): ../../../matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json.
