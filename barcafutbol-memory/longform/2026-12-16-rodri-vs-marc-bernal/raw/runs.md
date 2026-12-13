# Raw Sofascore pulls: Rodri vs Marc Bernal (prep, Mon 14 Dec 2026 Sydney)
Actor: zen-studio/sofascore-scraper, called through the Apify MCP (`call-actor`, `callOptions.maxTotalChargeUsd: 1.00` on every call). The shell cannot reach api.apify.com, so every file below is a `get-dataset-items` response persisted by the harness (under /root/.claude/projects/-home-user-DailyBarca/*/tool-results/) and copied here verbatim with `cp`. Nothing was re-typed.

Player IDs: Rodri **827606**, Marc Bernal **1526618** (from team-2817-squad.json).

## Player and team data

| File | Run ID | Dataset ID | Input / read |
|---|---|---|---|
| team-2817-squad.json | Js4zF2Q9OQEcwmbBJ | LEK1BFErutWvMS0mn | teamIds [2817], teamSections [squad], teamMatches none; read fields=id,name,manager,squad |
| profile-season-laliga2627.json | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | playerIds [827606, 1526618], playerSections [attributes, characteristics, careerStatistics, seasonStatistics, seasonRatings, lastMatches, seasonHeatmap], season default (LaLiga 26/27, id 97268); read omit=careerStatistics,lastMatches,seasonHeatmap,raw (identity, attributes, characteristics, LaLiga 26/27 seasonStatistics with home/away splits, seasonRatings) |
| season-ratings-laliga2627.json | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | same run; fields=id,name,seasonStatistics,seasonRatings |
| bernal-career-season-ratings.json | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | same run; offset 1, limit 1, fields=id,name,careerStatistics,seasonStatistics,seasonRatings (Bernal only) |
| rodri-lastmatches-heatmap.json | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | same run; offset 0, limit 1, fields=id,name,lastMatches,seasonHeatmap |
| bernal-lastmatches-heatmap.json | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | same run; offset 1, limit 1, fields=id,name,lastMatches,seasonHeatmap |
| (not saved) | CcR0eqmdQ8Gp1fq0E | 7PidVQFOH0y8dGzxN | **Rodri careerStatistics**: offset 0, limit 1, fields=id,name,careerStatistics is over 256 KB (one item, one array). Unreadable. Covered instead by the season-specific runs below. |
| season-ratings-laliga2526.json | 6tdQfcgsDq3g5p3B2 | CaQTvJ1ZoOTWk0d5F | playerIds [827606, 1526618], playerSections [seasonStatistics, seasonRatings], season "25/26"; fields=id,name,seasonStatistics,seasonRatings. Bernal resolved to LaLiga 25/26; **Rodri resolved to UEFA Champions League 25/26 (Man City)**, not the Premier League |
| (not saved, check only) | nrcyWX6o1t2atkZFa | hfc6nthylukH9C848 | playerIds [827606], seasonStatistics, season "96518" (UCL 26/27 season ID): test that a season ID works; read only minutes/apps. Superseded by Fxhlr8HzMnwzpOQDc |
| (not saved) | JKMBhibbpfLBeLmQY | Sx460Ilhkk8yijO2k | playerIds both, [seasonStatistics, seasonRatings], season "96518". Response (47 KB) came back inline, not persisted, so it could not be copied verbatim. Re-run below with lastMatches added so the harness would persist it |
| ucl2627-season-ratings-lastmatches.json | Fxhlr8HzMnwzpOQDc | sMrAcG8iO0t6rONzc | playerIds [827606, 1526618], playerSections [seasonStatistics, seasonRatings, lastMatches], season "96518" (UCL 26/27); read omit=raw |
| rodri-pl2526-transfers.json | oXL5a6o2WyeTrlXzg | 2bSruZSLhKX70devZ | playerIds [827606], playerSections [seasonStatistics, seasonRatings, transfers], season "76986" (Premier League 25/26); full item |
| barca-midfield-laliga2627.json | 8R1NDn8SbiQivkZlo | st18QRVk1lBsDYJMw | playerIds [827606, 1526618, 992587 Pedri, 795222 De Jong, 1103693 Gavi, 789071 Olmo, 1153270 Fermín, 1544613 Fariñas, 876214 Eric García], playerSections [seasonStatistics], season default; fields=id,name,positions,seasonStatistics |
| lineups/offsetNN-match-&lt;eventId&gt;.json (23 files) | yxSAqqpurhgumhqHs | SsktBNcCDpbNhNHwj | matchIds = all 23 Barça LaLiga + UCL 26/27 matches to 12 Dec (from the two lastMatches lists), matchSections [lineups]; read one item per call (offset 0..22, limit 1), fields=id,startTime,homeTeam,awayTeam,homeScore,awayScore,uniqueTournament,lineups. File name gives the dataset offset and the event ID |

## LaLiga percentile attempts (gap)

| File | Run ID | Dataset ID | Result |
|---|---|---|---|
| (not saved) | vXzlVzFSIFH1x6w4g | xhhH5bG9HqNohRBBh | tournamentIds [8], tournamentSections [playerStatistics], season 26/27 (LaLiga 26/27, season 97268). One item; `fields=playerStatistics` over 256 KB. The table is one array inside one item, so offset paging cannot split it and dotted paths into the array return nothing. **Unreadable.** |
| (not saved) | 71siJtqqyV2fj3L5u | dyUiuT87EFf1XFlk2 | tournamentSections [topPlayers], season 26/27. `fields=topPlayers` over 256 KB; `topPlayers.tackles` etc. return {} (array). **Unreadable.** |
| (not read) | 0binzIEbMFtRvC6df | f3qdxUdhGRh5GaNtr | tournamentSections [teams], season 26/27 (team list, ~17 KB). Pulled as a first step towards a squad-by-squad LaLiga DM set; not pursued. |

## Sweep fetches (apify/rag-web-browser; WebFetch blocked by the session's network allowlist)

| Saved | Run ID | Dataset ID | Query / URL |
|---|---|---|---|
| sweep/rag-LKREwhJkw5gkqnl7E.json | 8fVMeV5x8iHmQ6xso | LKREwhJkw5gkqnl7E | Google: "Marc Bernal" Barça lesión Celta Atlético diciembre 2026 (5 pages: MD 6 Dec, Facebook group, dailysports, dongqiudi/All Football, Ara EN 5 Apr) |
| no | MTyMoAQzHSXHI0VOi | lSa9Xk6HWGSigobXn | Google search; 1 page: xcatalunya.cat "La jugada que prepara Hansi Flick amb Rodri i Marc Bernal" |
| no | cMKTzmSF1jrAYOwfs | xwkfJ8HEhieweyzPE | elgoldigital.com rodri-hernandez-rotacion-marc-bernal-barcelona |
| no | yleilC5JKPq3RTnqC | xtL4fsrlFbD3o3hsR | espn.com story 49598191 (HTTP 202, empty: blocked) |
| no | 2PUzKgxc0sCI9FMgg | ylunrQWElAb5PRdtA | barcablaugranes.com 139904 (Christensen and Bernal out of Celta) |
| no | 36TISIKSOQ6wRMe9V | y5BP88YXiJwFrps48 | barcauniversal.com Rodri thigh injury (4 Nov) |
| no | 96eOfw8thWYMSYIkL | OtN9lAkP6ZM18znPN | Google search (Flick rueda de prensa diciembre); 0 pages |
| no | pLjqlU1lXX54edUQM | TvQqhAXssXFJ5MtdK | Google search (site:theathletic/guardian/espn); 0 pages |
| no | WVYdnOK7QPFjzSo52 | 71WUO1NCuLcoS6GyE | barcauniversal.com "The Rodri effect" (13 Dec) |
| no | AbwHNS76O9tG0FHbz | 8iBAcUzuPONwnIPlj | 3cat.cat Flick protegeix Bernal (Aug 2025) |
| no | 00Ap0w5HBNR2LMEyb | hisVlnh4Cl7kEQGm9 | livescore.com GOAL syndication (404) |
| no | X6Rh3uf5CyveXTQl5 | roXdbJQ3lfDhnm2sI | sportsmole.co.uk midfield hierarchy (5 Sep) |
| no | p2b2pI9hSUKWMQH4z | YIbUzf1z4bUmvfitQ | fcbarcelona.es Rodri presentation (18 Aug) |
| no | Z43LnWxZp3JOWyjLP | Ufl1YTcldHFLgqeZq | emisorasunidas.com Flick on Rodri (19 Aug, EFE) |
| no | bDloklKx3TE5SbxT4 | XAEsQzd6p9wfvCPXV | barcauniversal.com Bernal clearest choice to replace Rodri (4 Nov) |
| no | hnbPzXQMvHbgiIeeW | WXPfc5CZK0mfEPaa8 | en.ara.cat Hansi Flick's promise to Marc Bernal (2026, 25/26 season) |

Sweep pages other than the first were returned inline (under the persist threshold) and are not saved as files; their datasets can be re-read by ID while Apify retains them. Quotes in sweep.md were copied from those responses.
