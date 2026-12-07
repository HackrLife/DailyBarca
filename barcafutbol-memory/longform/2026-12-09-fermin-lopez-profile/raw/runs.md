# Raw Sofascore pulls: Fermín López profile (prep, 8 Dec 2026 Sydney)
Actor: zen-studio/sofascore-scraper. Each file is the get-dataset-items response exactly as returned.

| File | Run ID | Dataset ID | Input |
|---|---|---|---|
| team-2817-squad.json | 4VQKprUzFVcEgvzx5 | PAji7GPttqTN99jtA | teamIds [2817], teamSections [lastMatches,nextMatches,squad], teamMatches none; read fields=squad |
| profile.json | hakjHZKdnxcC8SIKl | OZVHTciNnADpcLIrL | playerIds [1153270], playerSections [attributes,characteristics,careerStatistics,seasonStatistics,seasonRatings,lastMatches,seasonHeatmap]; read fields=identity/attributes/characteristics |
| season-career-ratings.json | hakjHZKdnxcC8SIKl | OZVHTciNnADpcLIrL | same run; fields=seasonStatistics,careerStatistics,seasonRatings |
| identity-heatmap-rest.json | hakjHZKdnxcC8SIKl | OZVHTciNnADpcLIrL | same run; omit=seasonStatistics,careerStatistics,seasonRatings,attributes,characteristics (lastMatches, seasonHeatmap, identity) |
| (not saved) | fQ7paEKUdN9Im8hq8 | U33wyc1VZfmNVfbgQ | tournamentIds [8], tournamentSections [playerStatistics], season 26/27: item over 256 KB, unreadable |
