# Checker B re-pull, 2026-12-10 23:51 UTC (zen-studio/sofascore-scraper, cap $1.00 each)
- Run Pj4WmA9KxAQ5mDN5Q / dataset ykcCvvMZsOZOOkE0q: teamIds ["2830","2817"], teamSections [standings,seasonStatistics,lastMatches], teamMatches none. 2 items (item0 = Barça 2817, item1 = Málaga 2830).
- Run KZLGIcCCDxLoJrPfm / dataset gPKfaRGIfjdleME3R: matchIds ["16462535"], matchSections [details,headToHead,pregameForm,lineups], maxItems 1. 1 item.
Files: teams-lastMatches.json and match-headToHeadMatches.json are the whole responses (harness-persisted, cp).
Inline responses (standings, seasonStatistics, pregameForm/manager, details, headToHead, lineups) are saved as key-value extracts typed from the returned text in inline-extracts.json (team/player metadata objects trimmed; every number used in the diff kept).
