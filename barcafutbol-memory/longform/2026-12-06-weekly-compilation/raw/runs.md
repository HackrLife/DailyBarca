# Raw data: runs and datasets (weekly compilation, 6 Dec 2026)

All data: Apify actor `zen-studio/sofascore-scraper`, read with `get-dataset-items` (fields= projection). Each file is the get-dataset-items response saved as returned (the two lineups files are the MCP's own spill-to-disk copies of the response, copied byte for byte).

| File | Run ID | Dataset ID | Event | fields= |
|---|---|---|---|---|
| atleti_details.json | vf3vRxgJW8xJHTHc7 | 8JNgXD9S315ZzRWPd | 16462558 Barça 2-1 Atlético, LaLiga 26/27 R23 (brought forward), 2 Dec 2026 20:30 UTC | id,name,date,startTime,tournament,season,round,homeTeam,awayTeam,homeScore,awayScore,homeScoreHalftime,awayScoreHalftime,venue,attendance,homeFormation,awayFormation,playerOfTheMatch,playerOfTheMatchRating,playerOfTheMatchTeam,url,statusDescription,hasXg |
| atleti_statistics.json | vf3vRxgJW8xJHTHc7 | 8JNgXD9S315ZzRWPd | 16462558 | statistics |
| atleti_lineups.json | vf3vRxgJW8xJHTHc7 | 8JNgXD9S315ZzRWPd | 16462558 | lineups |
| celta_details.json | 1PEZMttQxugLbGPqj | m96txS3b2OTChyAlR | 16462494 Barça 4-1 Celta, LaLiga 26/27 R15, 5 Dec 2026 20:00 UTC | same as atleti_details |
| celta_lineups.json | 1PEZMttQxugLbGPqj | m96txS3b2OTChyAlR | 16462494 | lineups |

Atlético run input: {"matchIds":["16462558"],"maxItems":1,"matchSections":["details","statistics","lineups","incidents","shotmap","bestPlayers"]}, maxTotalChargeUsd 1.00. SUCCEEDED in 4.4 s.

Event checks (from the details files): 16462558 = FC Barcelona v Atlético Madrid, 2026-12-02, LaLiga 26/27 round 23, 2-1 (HT 1-0), Spotify Camp Nou, https://www.sofascore.com/football/match/atletico-madrid-fc-barcelona/rgbsLgb#id:16462558. 16462494 = FC Barcelona v Celta Vigo, 2026-12-05, LaLiga 26/27 round 15, 4-1 (HT 1-0), https://www.sofascore.com/football/match/celta-vigo-fc-barcelona/rgbswgb#id:16462494.

Not read this run: Barça team dataset zX75BGWkPEIcc3FH7 (run ddiz90nIpLUSsPE9S). No number in the draft depends on it. No player runs were needed.

Derived figures (computed in code from the raw files):
- Rodri pass accuracy vs Atlético = accuratePass / totalPass = 76 / 80 = 95%.

## Checker B fixes (6 Dec)
No new raw reads were needed. The new numbers (Atlético woodwork 2, Eric García 10.67 km, Raphinha 34 minutes, Lamine 1 goal, the 31 clearances spelled out) all trace to files already in raw/. Checker B's own re-pull is in checkb/ (run zIkEQWbilE39Xg3SJ, dataset 7GakPeH4lz0rt1mcI) and matched 43 of 43 values.
