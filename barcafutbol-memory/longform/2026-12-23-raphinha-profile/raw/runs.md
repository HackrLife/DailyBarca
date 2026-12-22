# Apify runs — Raphinha profile (due Wed 23 Dec 2026, Sydney)

- **Actor:** zen-studio/sofascore-scraper
- **Run ID:** P4WFrhsPFgCfeWRs1 (already finished; not re-run)
- **Dataset ID:** Of20BW63txhvdn86K (1 item, ~227 KB)
- **Input:** playerIds ["831005"]; playerSections: attributes, characteristics, careerStatistics, seasonStatistics, seasonRatings, lastMatches
- **Read via:** mcp__apify__get-dataset-items (shell cannot reach api.apify.com), split with `fields=` / `omit=`
- **Read time:** 2026-12-20 ~23:35–23:39 UTC (Mon 21 Dec 2026 ~10:35–10:39 AEDT)

| File | Contents (items array as returned by the tool) | How saved |
|---|---|---|
| identity-attributes.json | fields=id,name,slug,team,teamId,position,positions,positionNames,dateOfBirth,age,height,preferredFoot,nationality,marketValue,marketValueCurrency,contractUntil,shirtNumber,strengths,weaknesses,characteristics,attributes | Pasted verbatim from inline tool result |
| seasonStatistics.json | fields=seasonStatistics (LaLiga 26/27 only, season 97268; overall + home/away splits) | Pasted verbatim from inline tool result |
| careerStatistics.json | fields=careerStatistics (45 entries, club + national team, 15/16 → 26/27) | Items array sliced byte-for-byte from the tool's persisted output file (result was 149k chars) |
| remaining-fields.json | omit= all of the above → type, shortName, sofascoreId, country, timestamps, team/tournament meta, photo, url, **seasonRatings** (17 LaLiga 26/27 match ratings), **lastMatches** (30 Barça/Brazil fixtures, team-level, no player minutes), source, raw | Items array sliced byte-for-byte from the tool's persisted output file |

No file is transcribed; no numbers altered.

## Second pull, 22 Dec 2026 (Sydney)
- **Run ID:** RovazsPKOuFFa9fID, **Dataset ID:** 9po7vj5BGWjtsTNmo (1 item). Input: playerIds ["831005"], playerSections seasonHeatmap, seasonRatings, seasonStatistics.
- **File:** heatmap-seasonStatistics-ratings.json, the whole tool response copied byte for byte (seasonHeatmap: LaLiga 26/27, 17 matches, 625 points).
- Season statistics identical to the 21 Dec pull.
- match-log.json is derived, not raw: it is built in code from the lineups in ../2026-12-16-rodri-vs-marc-bernal/raw/lineups/ (23 matches) and matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw/lineups.json.

## Third pull, 23 Dec 2026 (Sydney), build run
| Run | Dataset | Input | Saved as |
|---|---|---|---|
| QYc7QCxNTTrGMr3nH | H1TBbYIUaNj8RoJwj | teamIds 2817: lastMatches, nextMatches, standings, squad | barca-fixtures.json (manager, lastMatches, nextMatches) |
| nIRBIwaqKPfSEB3LM | h4YwPgVZySjflx1mF | playerIds 831005, playerMatches last, lineups + details | player-matches-index.json; lineups-2026/ (29 files) |
| Vpe60H4QiVjNHwZHe | mECdfx52MorJOdYOa | teamIds 2817, teamMatches last, playerStatistics | barca-matches-index.json; barca-squad-laliga-2627.json |
| to93Xk9WwWUevtzzI | Eib3CJxztMUBvt7w5 | tournamentIds 8: standings, topPlayers | laliga-standings.json (topPlayers over the 256 KB limit, not read) |
| Wa6TzWGhfhHTbzKIf | 2YxHAbOarZWLfSQj4 | 14 matches he missed: lineups (missing-player reasons) | lineups-2026/ (12 files; Getafe and Galatasaray were already in the bank) |
| spLCPOpc0hVXDrT58 | RZswx7SIxmeegcrFP | 19 matches: incidents, shotmap | incidents/ (5 files); newcastle-15631368-shotmap.json |

Files are the tool responses, copied byte for byte by build/collect.py. derived.json and year-2026.json are built by build/log2026.py and build/derive.py.
