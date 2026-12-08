# Apify runs and reads: Barcelona 2-1 Manchester City, post-match review (event 16938782)

Actor: `zen-studio/sofascore-scraper` (actorId Ve99rZEWoDb7nbBBE).
Storage format: every `raw/*.json` file below (except playerDetails.json) is the **whole get-dataset-items response** (`{"datasetId", "items":[...], "itemCount", ...}`), byte for byte as the tool returned it.
- Small responses (meta, meta-extra, managers, heatmaps, momentum) were written with the Write tool from the returned text. meta, meta-extra, managers and momentum were checked with python against the independent harness-saved read in `raw/verification/` (deep JSON equality: all match). heatmaps.json (an empty item) has no independent copy.
- Large parts were read **paired with `lineups`** (fields=X,lineups) so the response exceeded the inline limit and the harness saved the exact text to disk; those files were copied with `cp` (no hand transcription). So statistics.json, incidents.json, shotmap.json, averagePositions.json and bestPlayers.json each carry an extra `lineups` key (the same precedent as teamHeatmaps.json in the Celta run). Each was checked against a second, independent read in `raw/verification/` (deep equality of the part: all match), and every file's `lineups` equals lineups.json.
- A plain `fields=statistics` read was also made (returned inline, 58%/42% possession, xG 1.34/0.82, consistent with statistics.json); not saved separately.

## Runs

| Run ID | Dataset | Started (UTC) | Finished (UTC) | Input |
|---|---|---|---|---|
| 2vciIF8Kiyj80Oaut (MATCH) | Nwk3vvRhQk81RzQJY (1 item, ~492 KB) | 2026-12-08T23:35:36Z | - | matchIds ["16938782"], matchSections details,statistics,lineups,incidents,shotmap,managers,bestPlayers,momentum,averagePositions,heatmaps,playerDetails (run by orchestrator) |
| U0dG5YaiNxhp2Z6zf (TEAM) | gBaEyhjR2156LMaTk (1 item) | 2026-12-08T23:36:08Z | - | teamIds ["2817"], teamSections lastMatches,nextMatches,standings,seasonStatistics,squad (run by orchestrator) |
| 7g1uoKroMnhHpTdxC (playerDetails retry) | 5u7gvjsaZzOE4hmSk (1 item) | 2026-12-08T23:38:29Z | 2026-12-08T23:38:39Z | {"matchIds":["16938782"],"maxItems":1,"matchSections":["playerDetails"]}, maxTotalChargeUsd 1.00 (run by scraper); key-value store 17HCd8wclAvEJfutb (not read) |

## Reads (all on 2026-12-08, between 23:36Z and 23:39Z)

| File | Dataset | fields= |
|---|---|---|
| meta.json | Nwk3vvRhQk81RzQJY | id,slug,date,startTimestamp,homeTeam,awayTeam,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,statusType,tournament,roundName,round,season,seasonId,homeFormation,awayFormation,homeManager,awayManager,referee,venue,attendance,playerOfTheMatch,playerOfTheMatchId,playerOfTheMatchRating,url |
| meta-extra.json | Nwk3vvRhQk81RzQJY | customId,startTime,omittedSections,hasXg,lineupsConfirmed,uniqueTournament,uniqueTournamentId,seasonYear,venueCity,refereeCountry,homeTeamId,awayTeamId,statusDescription,winner (omittedSections absent in result) |
| lineups.json | Nwk3vvRhQk81RzQJY | lineups (harness-saved, cp) |
| statistics.json | Nwk3vvRhQk81RzQJY | statistics,lineups (harness-saved, cp) |
| incidents.json | Nwk3vvRhQk81RzQJY | incidents,lineups (harness-saved, cp) |
| shotmap.json | Nwk3vvRhQk81RzQJY | shotmap,lineups (harness-saved, cp) |
| averagePositions.json | Nwk3vvRhQk81RzQJY | averagePositions,lineups (harness-saved, cp) |
| bestPlayers.json | Nwk3vvRhQk81RzQJY | bestPlayers,lineups (harness-saved, cp) |
| momentum.json | Nwk3vvRhQk81RzQJY | momentum |
| managers.json | Nwk3vvRhQk81RzQJY | managers (replaces the preview's managers.json, which is kept unchanged as preview-managers.json) |
| heatmaps.json | Nwk3vvRhQk81RzQJY | heatmaps (returned an empty item `{}`) |
| teamHeatmaps.json | Nwk3vvRhQk81RzQJY | homeTeamHeatmap,awayTeamHeatmap,lineups (harness-saved, cp) |
| (not saved) | Nwk3vvRhQk81RzQJY | statistics (inline; spot-checked) |
| playerDetails.json (error record, NOT a dataset response) | Nwk3vvRhQk81RzQJY | playerDetails -> refused, page over 262144 bytes |
| playerDetails.json (error record) | 5u7gvjsaZzOE4hmSk | playerDetails -> refused, page over 262144 bytes |
| verification/fields_statistics,lineups.json | Nwk3vvRhQk81RzQJY | statistics,lineups |
| verification/fields_incidents,shotmap,lineups.json | Nwk3vvRhQk81RzQJY | incidents,shotmap,lineups |
| verification/fields_meta+momentum,bestPlayers,averagePositions,managers,heatmaps,lineups.json | Nwk3vvRhQk81RzQJY | the meta.json + meta-extra.json field lists + momentum,bestPlayers,averagePositions,managers,heatmaps,lineups (omittedSections and heatmaps absent) |
| verification/fields_homeTeamHeatmap,awayTeamHeatmap,lineups.json | Nwk3vvRhQk81RzQJY | homeTeamHeatmap,awayTeamHeatmap,lineups (same as teamHeatmaps.json) |
| team-2817-postmatch-meta+squad.json | gBaEyhjR2156LMaTk | id,name,fullName,slug,manager,managerId,primaryUniqueTournament,tournament,uniqueTournament,venue,url,pregameForm,source,squad |
| team-2817-postmatch-squad.json | gBaEyhjR2156LMaTk | squad |
| team-2817-postmatch-lastMatches+nextMatches+squad.json | gBaEyhjR2156LMaTk | lastMatches,nextMatches,squad |
| team-2817-postmatch-standings+seasonStatistics+squad.json | gBaEyhjR2156LMaTk | standings,seasonStatistics,squad |

The `squad` array is identical in all four team files (checked, 32 players). The team standings/seasonStatistics are LaLiga 26/27 (team's primary tournament), not the UCL league phase.

data.json (folder root) is generated by `../build_data.py` (python, reads only raw/*.json listed above). The preview's data.json was moved to preview/data-preview.json.
