# Notes: Málaga CF v FC Barcelona preview (LaLiga 26/27, round 16, 12 Dec 2026, event 16462535)

Written 10-11 Dec 2026. Inputs: raw/*.json (authority), data.json (exploration only), scrape-log.md, preview/sweep.md (quotes and context only, no numbers). Charts built by preview/chart-lib/build_charts.py (pv.py and preview_charts.py copied from the City preview and adapted; new functions in mal_charts.py). Credit line "Dev Das · BarcaFutbol · @HackrLife"; "Data: Sofascore" small, #3a3a3a, bottom left on every chart; provider not named in the article, headings, captions, standfirst, alt text or HTML. Not committed, not pushed; Ghost and Typefully untouched.

## Step 0: refresh result

- Run 9zC965QQyiEWIr5So, dataset 8AcUFX4YG2t2gJsSt (zen-studio/sofascore-scraper; matchIds ["16462535"], maxItems 1, sections details/managers/lineups, cap $1.00), 2026-12-10 23:36:51-23:36:57 UTC, SUCCEEDED. Saved as raw/refresh-2026-12-11-details.json, -managers.json, -lineups.json; logged in raw/runs.md.
- **Manager:** still "Juan Funes" (id 816256) for Málaga. Press (sweep #25, #26, #44) says Funes is leaving and Francis Bravo (reserve-team coach) is interim; Futeros says not yet official. The article says only what is sourced: the headlines (Andalucía Información, 101TV), the Futeros caveat, and that the match data still lists Funes. No guess at who will be on the bench.
- **Referee:** still null (not appointed at refresh).
- **Line-ups:** not confirmed (confirmed=false). Predicted XIs changed since 9 Dec:
  - Málaga 3-5-2 -> **3-4-2-1**: Herrero; Puga, Recio, Murillo; J. Muñoz, Merino, Cajuste, Salinas; Larrubia, P. Martínez; Niño. Chupete dropped from the predicted XI.
  - Barça 4-3-3 unchanged shape, big rotation in the predicted XI: Joan García; Eric García, Cubarsí, Gerard Martín, Cancelo; Rodri, Olmo, Bernal; Adeyemi, Raphinha, Gordon (Koundé, Balde, Gavi, Fermín, Gabriel Jesus out of the predicted XI; Raphinha back in).
- **missingPlayers:** Barça unchanged (Pesquer national team; De Jong, Abdelkarim, Lamine Yamal, Pedri, Bardghji, Espart out; Christensen doubtful). Málaga: Dotor, Lobete, Rafa Garrido out; **Adam Aznou and Álex Pastor (doubtful on 9 Dec) no longer listed.**

## Structure

Displaced opening (Sevilla 6-1 on Monday 7 Dec, then the Funes/Bravo headlines) -> table and form -> how Málaga play (season profile, goal timing) -> last three games (xG, three shapes, shot maps, self-audit) -> Niño and the unsung Málaga players (Larrubia, Pablo Martínez) -> Barça team news and attackers -> head to head -> three duels -> predicted line-ups -> what Barça must do (second person) -> close loops Sevilla.

Thesis: Málaga concede 16 of 34 between minutes 16 and 45 (6 of 11 in that window over the last three); Barça must win the game in that window, keep the ball off Larrubia, make Niño compete in the air, and manage the last 15 (6 of 18 conceded after 75').

Word count (HTML body incl. captions): 2,208. Charts: 14.

## Charts (preview/charts, 300 dpi, solid #0d1117; data in preview/chart-data/NN-name.json)

01 laliga-table · 02 form · 03 season-profiles · 04 goal-timing · 05 malaga-last3-xg · 06 malaga-shapes · 07 malaga-shotmaps · 08 nino-pizza · 09 malaga-matrix · 10 barca-matrix · 11 head-to-head · 12 nino-cubarsi · 13 rodri-pablo · 14 predicted-xis. X versions (3600x2025): x-04, x-05, x-12, x-14. Every PNG opened and checked. Fixes during checking: chart 03 row label shortened (overlapped bars); chart 04 y-range extended (labels touched axis); chart 07 subtitle replaced (the first version said Niño scored "both open-play goals" v Athletic, which was wrong: Cajuste also scored from open play).

## Comparison sets and conventions

- Pizza (08): percentile within a stated set of nine attacking players pulled for this preview with 300+ LaLiga minutes (Niño, Chupete, Larrubia, Pablo Martínez; Raphinha, Fermín, Gordon, Adeyemi, Gabriel Jesus). Formula in chart-data. No league position-group set was available (seasonTopPlayers and tournament tables were over the page limit).
- Matrices (09, 10): shading per column, brighter = higher.
- Average positions: across = (100 - averageY); Puga (RB) on the right, Salinas on the left, consistent with listed roles. Shot map: X = y*0.68, Y = 105 - x*1.05 (same convention as the City preview).
- Predicted XI chart: players placed in listed order, right to left across each line; flanks not confirmed (stated on chart).

## Self-audit in the article

1. Shot-level xG sums v official match xG: conceded 7.27 (shot sum) v 6.99 (match totals); Athletic 3.58 v 3.41. Article uses the match totals in text and says the shot map is for location.
2. Sample size: three games for the shot maps; nine-player set for the pizza; Niño's 7 goals from 4.07 xG over 730 minutes flagged as a likely overperformance, set against Chupete's 1 goal from 4.21 xG.

## Quotes used (all from sweep.md; every sweep item is SNIPPET, nothing VERIFIED; check on the page before publishing)

| Quote | Speaker / type | Outlet + link | Sweep |
|---|---|---|---|
| "There is a long way to go, but we made a big step forwards." | Hansi Flick, after City | Barça Blaugranes, https://www.barcablaugranes.com/barcelona-uefa-champions-league/140420/hansi-flick-reacts-win-over-man-city | #21 |
| «El Málaga CF y Funes separan sus caminos... y Bravo asume el cargo de forma interina» | headline | Andalucía Información, https://www.andaluciainformacion.es/malaga/malaga-deportes/malaga-cf-funes-separan-caminos-bravo-asume-cargo-forma-interina/202612091537093560977.html | #25 |
| «Marc Bernal y João Cancelo ya están disponibles tras regresar a la convocatoria frente al City» | report text | FútbolFantasy, https://www.futbolfantasy.com/laliga/noticias/156972-posibles-alineaciones-y-previa-fantasy-del-malaga-barcelona | #5 |

Translations of the two Spanish quotes are the sweep writer's, given in brackets.

## Press items paraphrased (attributed and linked)

Funes apologised / relegation chants (Canal Sur, #29); Bravo on the bench (101TV, #26); not yet official (Futeros, #25); Olmo might rest and Chupete at risk of the bench (FútbolFantasy, #13/#14/#39); Zaragoza Copa tie next Tuesday (beIN, #11); Aarón Ochoa out (LiveScore matchday-16 page, #36; not in the match data).

## Numbers deliberately not used

Press figures in the sweep; injury expectedEndDate values; pregame average ratings and player ratings (opaque); head-to-head "under 2.5 goals 7/8" streak (scope unclear); Málaga's "5/7 over 2.5 goals" (all competitions, adds nothing); Barça errors leading to goal (5) as unexplained; the all-time 60-meeting record (the article uses the last ten).

## Gaps / not verified

- Flick's and Málaga's pre-match press conferences had not happened at sweep time: no pre-match quotes.
- Who will actually coach Málaga: unresolved (data says Funes, press says Bravo interim).
- Referee not appointed.
- No season data for Olmo, Bernal, Cancelo, Gerard Martín, Joaquín Muñoz, Merino, Salinas: the Larrubia v left-back duel is prose only.
- No league-wide player set for percentiles (see above).
- All sweep items are SNIPPET; quotes and linked claims must be checked on the page.

## Proposed Ghost metadata

- **title:** Málaga vs Barca preview: bottom, winless and between coaches, Málaga leak goals before half-time. That is where Barca have to win it
- **custom_excerpt (220 chars):** Málaga have five points from 15 games and concede almost half their goals between the 16th and 45th minutes. Barça come without Lamine, Pedri and De Jong, four days after City. Adrián Niño is the Málaga player to respect
- **meta_title:** Málaga vs Barça preview: form, stats, team news, XIs
- **meta_description:** Barça visit bottom side Málaga in LaLiga on 12 December. How Málaga play, Adrián Niño, Niño v Cubarsí, Barça team news and predicted line-ups.
- **tags:** Preview, LaLiga, Málaga vs Barca, Adrián Niño, Raphinha, Pau Cubarsí, Rodri, David Larrubia
- **slug:** malaga-vs-barcelona-match-preview
- Images: the HTML uses relative charts/NN-name.png; the orchestrator must upload and rewrite src before posting.
