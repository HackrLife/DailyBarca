# Apify runs: Espanyol v FC Barcelona (event 16462582)
Actor zen-studio/sofascore-scraper, maxTotalChargeUsd 1.00 per call. Pulled 2026-12-30 23:35-23:39 UTC (31 Dec Sydney).

| # | runId | datasetId | input | items |
|---|---|---|---|---|
| 1 | iGLnVED3tcnsoY3si | 8bBaeZt1gK4jgqKaw | teamIds 2817, match check, teamMatches both, maxItems 12 | 12 |
| 2 | BnpgtBN1EkWxxXCgJ | adJ5HGMUwZmtnkdZ7 | matchIds 16462582: details, headToHead, pregameForm, managers, lineups, teamStreaks | 1 |
| 3 | upTraG70AZKR6ZwUT | 6k1p59raLL65XYBE2 | teamIds 2814, 2817: seasonStatistics, standings, lastMatches, squad, seasonTopPlayers, playerStatistics | 2 |
| 4 | qua4NjbCcWvRThnRY | OS5RQDjxEE1VD12G6 | matchIds 16462573, 16462529, 16462485, 16421112, 16421099, 16462559: details, statistics, lineups, incidents, shotmap, averagePositions, momentum, managers | 6 |
| 5 | CLYTwAuwPy6mPD0qq | QVbKrIFdtIOMevGhe | 20 playerIds: attributes, characteristics, seasonStatistics, seasonHeatmap | 20 |
| 6 | iHuRZFDpT3ctcKCmO | ISBVAyexcf68eWkHb | matchIds 14083203, 14083113, 16416306, 16421071: details, statistics, lineups, incidents, shotmap, averagePositions, managers | 4 |
| 7 | JHahlRDGJBhtAFOdj | GpncRohGhneyugDgU | the other 11 Espanyol matches of 26/27: details, statistics, managers | 11 |

File names carry the match or player ids and the fields read. All files are the tool's reply text, byte for byte. seasonTopPlayers (run 3) was not read.
Heatmaps saved: Roberto Fernández, Gordon, Lamine Yamal, Javi Hernández, El Hilali, Raphinha. The other 14 are in dataset QVbKrIFdtIOMevGhe (read one or two per page).
Percentile pool: ../../../../longform/2026-12-30-pedri-vs-vitinha/raw/teamstats (28 Dec); data.json checks that every Espanyol and Barça player still has the same minutes.
- Build day (1 Jan 2027 Sydney): match 16462582 + team 2817: run xe0fUjCQuN8QKQThY, dataset WUD2LiOGQgsW0B6oH -> build-day-*.json
