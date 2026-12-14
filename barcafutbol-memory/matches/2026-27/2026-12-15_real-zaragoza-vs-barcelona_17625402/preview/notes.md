# Notes: Real Zaragoza v FC Barcelona preview (Copa del Rey 26/27, round of 32, 15 Dec 2026, event 17625402)

Written 13-14 Dec 2026 by the reviewer-writer. Inputs: raw/*.json (authority for every number), data.json (exploration only), scrape-log.md, preview/sweep.md (context, links and paraphrase only; every sweep item is SNIPPET, nothing was read on the page). Charts built by preview/chart-lib/build_charts.py (pv.py, preview_charts.py and zar_charts.py copied from the Málaga preview and adapted; new functions two_tables, ranks_chart, depth_chart in zar_charts.py). Credit line "Dev Das · BarcaFutbol · @HackrLife"; "Data: Sofascore" small, #3a3a3a, bottom left on every chart; the provider is not named in the article, headings, captions, standfirst, alt text or HTML. Not committed, not pushed; Ghost and Typefully untouched.

Environment note: matplotlib was not installed in this session's Python; installed with pip (3.11.2). All charts passed the house validator (bf.validate) and the in-canvas check.

## Thesis

Zaragoza are a possession side at their level (1st of 40 for possession, passes, shots, key passes; 10 clean sheets) that rarely has to defend for long (26th tackles, 34th clearances, 36th defensive contributions) and does its damage late: 12 of 31 league goals after the 75th minute, 21 of 31 after half-time. Barça score early (9 in the first 15 minutes, 30 of 68 before half-time) and concede late (6 of 18 after the 75th). So: take the ball off them early, press Rubén Díez, protect the left against Jardí, and settle it before the last quarter-hour.

Headline: "Real Zaragoza vs Barca preview: the third-tier leaders keep the ball and score late. Barca have to win it before the last quarter-hour"

## Structure

Displaced opening (Castilla 0-2 Zaragoza on Saturday night, 82nd-minute Saidu goal from Díez, two and a half hours after Barça kicked off in Málaga) -> stakes: one leg at the lower-division side, Ibercaja Estadio (press), tables, form, rotation -> how Zaragoza play (rank profile, shapes, last three, self-audit) -> goal timing -> dangerous players (Jardí pizza, attackers matrix) and the unsung (Westerveld, Diego González, Herrera) -> Barça team news (who could start, rotation candidates, press on debuts) -> head to head -> three duels with the league caveat -> predicted XIs from press with the Barrachina flag -> what Barça must do (second person) -> close loops the 82nd minute.

Word count (body incl. captions, excl. alt text): 2,321 after round 2 (build_html.py count of the HTML fragment).

## Charts (preview/charts, 300 dpi, solid #0d1117; data in preview/chart-data/NN-name.json)

01 two-tables · 02 form · 03 zaragoza-ranks · 04 goal-timing · 05 zaragoza-last3-xg · 06 zaragoza-shapes · 07 jardi-pizza · 08 zaragoza-matrix · 09 barca-rotation-matrix · 10 who-could-start · 11 head-to-head · 12 sans-martin · 13 diez-gavi · 14 jardi-cancelo.
X versions (3600x2025): x-03-zaragoza-ranks, x-04-goal-timing, x-05-zaragoza-last3-xg, x-14-jardi-cancelo.

Every PNG opened and checked. Fixes during checking: 01 panel title "LaLIGA" -> "LALIGA"; 03 subtitle said "defensive actions" while the row says "defensive contributions" (aligned); 05 subtitle said "8-0 on aggregate" (misleading for three separate games; now "8 scored, 0 conceded"); 11 subtitle did not name the match/competition (now does); 14 subtitle called Jardí "Zaragoza's top scorer", which the data cannot prove (6 of 31 goals are unaccounted for in the player pull) - replaced; a 16:9 version of chart 10 came out at 4800x2700 and was dropped rather than shipped at the wrong size.

## Comparison sets and conventions

- Pizza (07): percentile within the ten Zaragoza outfield players pulled with 300+ Primera Federación minutes (Jardí, Pau Sans, Ureña, Espiau, Rubén Díez, Delgado, Saidu, Ander Herrera, Cuenca, Diego González). Team-internal, stated on chart and in prose. Metrics limited to the fields the subset file carries for every player (goals, xG, shots, assists, xA, key passes, big chances created, goals minus xG). Formula in chart-data.
- Ranks (03): rank of 40 as given (both Primera Federación groups), bar = (41 - rank)/40.
- Matrices (08, 09): shading per column.
- Average positions (06): across = (100 - averageY), so Sangalli (right-back) plots right and Escudero (left-back) left, consistent with listed roles; Jardí right in both.
- Duels (12, 13, 14): different leagues stated in subtitle, note and prose ("Primera Federación per 90 is not LaLiga per 90").
- Who could start (10): squad list positions as given by the data (Lamine Yamal and Raphinha are listed M); minutes only for the 11 Barça players pulled.

## Self-audit in the article

1. Zaragoza season xG conflict (14.77 in season statistics v 29.48 in the standings row, same 16 games): stated in the piece, no season xG used anywhere (charts omit xG columns).
2. Sample: last three games; two third-tier opponents; Burgos match has xG only. Castilla win 1.07 v 0.91 xG "could have gone the other way".
3. Pizza set is ten teammates: "it tells you who matters inside this team, nothing more".
4. Cross-league duels caveat before the duels section.
5. Rank profile caveat: low defensive counts partly follow from having the ball (chart note and prose).

## Quotes

No direct quotation ships (same ruling as the Málaga preview: no page could be opened to confirm wording). Attributed paraphrases with links: Herrera, Zaragoza had the arguments to fight Barça for the game (EFE via Infobae, sweep #29); Ibai Gómez, Barrachina and Tachi injured and the Barça tie not distracting his side (Hoy Aragón, #27); Flick saving rotations (FútbolFantasy headline, #7); almost all available first-team players travelling, Jesus/Gavi/Fariñas tipped (Goal citing Sport, #6); Goren and Bisiwu debuts considered (Barça Universal, #8); format (UEFA.com guide, #41); Ibercaja Estadio (EnjoyZaragoza, #30).

## Predicted line-ups

No line-ups in the data (confirmed=false, empty players for both). Round 1: Khelnow dropped (betting site). The article prints ClaroSports' predicted XIs as names only, without positions, from a snippet, and says no confirmed XI exists. It flags that the prediction includes Hugo Barrachina, whom Ibai Gómez reportedly called injured (and who did not start at Castilla), and that the data has no Zaragoza injury list. Chart 10 is an availability depth chart, not an XI.

## Numbers deliberately not used

- Zaragoza season xG/xGA (either source); standings xG columns.
- Zaragoza team goalsPrevented (-4.57; conflicts with Westerveld's +0.61) and the goal-type split (inside 14 + outside 1 = 15 of 31 goals) and penaltyGoals 4 > penaltiesTaken 2: internally inconsistent.
- Burgos Copa match lineups, scorers and subs (hand-transcribed [T] file). Only score, half-time score, formation, xG and venue from the core file; the venue is still attributed to press in the piece.
- Ibercaja Estadio capacity (data 2000 for the Burgos game; press figures not for use).
- teamStreaks "first to score", "first half winner", corners/cards streaks (scope unclear); expectedEndDate injury return dates; player ratings.
- 1986 Copa final (Zaragoza 1-0 Barça) and the 2004 final (Zaragoza v Real Madrid, not Barça): not in the data; press numbers not for use. Not mentioned.
- Szczęsny's 45 LaLiga minutes with an error leading to a goal (not needed; unfair on 45 minutes).
- Zaragoza's 2025/26 Segunda results visible in lastMatches (relegation not stated in the data).

## Gaps / not verified

- Flick's and Ibai Gómez's pre-match press conferences had not happened at sweep time: no pre-match quotes.
- Referee not appointed (null).
- Venue null in the match record; Ibercaja Estadio from press (snippet).
- Zaragoza injury data empty; Tachi and Barrachina from one press snippet; Tachi is not in the squad list in the data at all.
- Goalkeeper: ClaroSports predicts Szczęsny; no confirmed XI. Livaković is in the data squad list.
- Cubarsí's Golden Boy trip to Turin (14 Dec) and whether he plays: contradictory snippets; not used.
- Sell-out: unconfirmed; the article avoids "full" or "sold out".
- Zaragoza's six goals not covered by the player pull (25 of 31 accounted for): Jardí is "the most goals of any Zaragoza player pulled", not "top scorer".
- All sweep items are SNIPPET; every linked paraphrase must be checked on the page before publishing.

## Proposed Ghost metadata

- **title:** Real Zaragoza vs Barca preview: the third-tier leaders keep the ball and score late. Barca have to win it before the last quarter-hour
- **custom_excerpt (284 chars):** Barça arrive on ten straight wins in all competitions; Zaragoza are unbeaten in 17. The third-tier leaders score 12 of 31 league goals after the 75th minute and rank 36th of 40 for defensive contributions. Without Lamine, Pedri and De Jong, a rotated Barça must make them defend early
- **meta_title (58 chars):** Real Zaragoza vs Barça preview: stats, team news, line-ups
- **meta_description (156 chars):** Barça visit third-tier leaders Real Zaragoza in the Copa del Rey on 15 December. How Zaragoza play, Jardí, Sans and Díez, Barça team news and predicted XIs.
- **tags:** Preview, Copa del Rey, Real Zaragoza vs Barca, Jaume Jardí, Pau Sans, Rubén Díez, Gabriel Jesus, Gavi
- **slug:** real-zaragoza-vs-barcelona-match-preview
- Images: the HTML uses relative charts/NN-name.png; the orchestrator must upload and rewrite src before posting.

## Round 1
All coordinator/checker fixes applied; see fixes-r1.md. Charts 03, 06, 13, 14, x-03, x-14 re-rendered and reopened. Thread recounted: 359/358/328/324/296.

## Round 2
See fixes-r2.md. Charts 10, 12, 14, x-14 re-rendered and reopened. Words 2,321; thread unchanged.
