# Notes: Barcelona v Manchester City preview (UCL 26/27, round 6, 8 Dec 2026)

Written 6-7 Dec 2026. Inputs: data.json, raw/*.json (authority), scrape-log.md, preview/sweep.md. Charts built by preview/chart-lib/build_charts.py (reuses the Celta review's chart code, copied as pv.py, with this piece's subtitle and #0d1117 background). Credit line "Dev Das · BarcaFutbol · @HackrLife"; attribution line small, #3a3a3a, bottom left, on every chart. Provider not named in article, captions, titles, subtitles or legends.

## Thesis

City arrive unbeaten in five but with one win in that run, conceding early (8 of 17 league goals against in the first 30 minutes) and giving up as many chances as they make (xG 4.44 v 4.66, big chances 5 v 8 in their last three). Haaland's Champions League big-chance misses (7 in 4 games) sit inside a 5-goal haul. A Barça side without Lamine, Pedri and De Jong should press early, defend the air (Haaland 8/10 aerials in the UCL v Cubarsí 7/13), manage the last 15 (6 of 18 LaLiga goals against after 75'), and lean on Raphinha.

## Quotes used (all from sweep.md; every sweep item is SNIPPET, nothing VERIFIED)

| Quote | Speaker | Outlet + link | Sweep item | Status |
|---|---|---|---|---|
| "Overall, I think we're going in the right direction." | Enzo Maresca, after Brentford | beIN Sports, https://www.beinsports.com/en-us/soccer/premier-league/articles/maresca-insists-man-city-going-in-the-right-direction-despite-brentford-draw-2026-12-05 | #32 | SNIPPET. The sweep says this is the one line consistently given as a direct quote. Check on the page before publishing. |

Only one direct quote used. The Semenyo line (#34) was not used.

## Press items paraphrased (attributed and linked; all SNIPPET)

- Pedri: mild right groin injury (club statement via Goal) — #1.
- Lamine: mild right hamstring, back in training after the Christmas break (club statement via Goal ES-MX) — #2. Spanish statement paraphrased in English, not quoted.
- Bernal back in training (beIN ES) — #7. Consistent with the fresh pull (raw/fresh-fresh-pull-summary.json), which moves him from missing to doubtful.
- Kovačić doubt, Nunes knock (beIN) — #21, #22. Kovačić's injury substitution at Brentford is confirmed in raw (injury=true at 55').
- Koundé warned about late lapses after Celta (Goal FR) — #18. Paraphrase of a snippet summary.
- Flick on the every-three-days schedule (Goal) — #17. Paraphrase.
- ESPN: City's slow build-up suffers against man-to-man pressing — Maresca sweep #9, https://www.espn.co.uk/football/story?id=50642037. Paraphrase.
- City's own preview expects Barça aggressive and on the front foot (mancity.com) — #40. Paraphrase.
- Rodri reunion framing (The Guardian via AOL) — #50. "The club he left in the summer" rests on this piece.
- Round 1: the Chelsea attribution for Maresca's 1-0 head-to-head was cut; only the 1-0 from raw/headToHead.json remains. "Maresca's old club" for Chelsea also cut.
- Predicted XIs: Sports Mole for both sides (#10, #26), alternatives ClaroSports (#11), SPORT via FútbolFantasy (#12), tips.gg (#28).

## Predicted XIs used

- Barça (Sports Mole, https://www.sportsmole.co.uk/football/barcelona/champions-league/predicted-lineups/raphinha-cancelo-pedri-decisions-predicted-barcelona-xi-vs-man-city_610627.html): Joan García; Koundé, Cubarsí, Eric García, Balde; Gavi, Rodri; Adeyemi, Fermín López, Gordon; Raphinha.
- City (Sports Mole, https://www.sportsmole.co.uk/football/barcelona/champions-league/preview/barcelona-vs-man-city-prediction-team-news-lineups_610623.html): Donnarumma; Nunes, Guéhi, Gvardiol, O'Reilly; Anderson, Bouaddi; Semenyo, Enzo Fernández, Doku; Haaland.
- Chart 14 draws both 4-2-3-1 with players placed in the order Sports Mole listed them (right to left across each line). That order is an assumption about the outlet's listing convention; it puts Doku on City's left (his listed position) and Adeyemi on Barça's right, which is consistent.
- Note: SpazioCalcio's "Allan" (sweep #27) is a real City player: "Allan" came on for Doku against Leeds (raw/city-match-16363689-...incidents).

## Numbers chosen not to use, and why

- Press figures in the sweep (injury durations, Pedri "10 to 15 days", Flick's "two or three weeks", winless-run lengths, Raphinha's club milestone, fees, odds): marked not for use.
- Injury expectedEndDate values from the injury data (e.g. Pedri 20 Dec, Lamine 10 Jan): estimates, not stated.
- Defensive contributions rank (both teams 20th of 20): used only as the self-audit, not as evidence; possession artefact.
- Goals-conceded rank (Barça 4th, City 8th): the direction of the rank (1 = fewest?) is not stated in the raw block, so left off the chart and the text.
- Pregame avg ratings (7.99 / 7.80): opaque provider metric.
- Team streaks other than wins/unbeaten (BTTS, cards, "first half winner"): competition scope unclear.
- City's 7 fast-break shots at Brentford: three came in the 6th minute and may be one passage; did not want to over-read.
- Haaland's average position "barely past halfway" is stated without the number (averageX 56.9 on a 0-100 scale) to avoid implying a metre value.
- Chart 12's Cubarsí recoveries and aerials won per 90 display as 2.8 and 1.8 (2.75 and 1.75 rounded half up); the prose uses raw counts instead.

## Gaps

- No team-level Champions League season stats (xG, shots, possession): domestic league only, labelled as such in every team chart.
- No percentile data: no pizzas. Per-90 comparisons only, minutes and competition on every chart.
- No Koundé (or other Barça defenders bar Cubarsí) player data scraped: Doku v Koundé kept to one sentence with no numbers.
- No Anderson/Bouaddi player data: the midfield battle uses Fermín v Enzo Fernández instead.
- Pre-match press conferences (7 Dec) not held at sweep time; no Flick or Maresca pre-match quotes. Referee now appointed (Clement Turpin, fresh pull, raw/fresh-fresh-pull-summary.json).
- Every press item is SNIPPET; the Maresca quote and all linked claims need checking on the page before publishing.
- Sports Mole, ESPN and mancity.com pages could not be fetched in the sweep.

## Charts (preview/charts, 300 dpi, solid #0d1117)

01 ucl-table · 02 form · 03 league-profiles · 04 goal-timing · 05 city-last3-xg · 06 city-shape · 07 city-shotmap · 08 haaland-per90 · 09 city-creators · 10 barca-matrix · 11 head-to-head · 12 haaland-cubarsi · 13 fermin-enzo · 14 predicted-xis. Each has chart-data/NN.json with sources and formulas. X versions (3600x2025): x-01, x-05, x-12, x-14.

## Coordinate conventions checked

- Average positions: across = (100 - averageY), Nunes (RB) and Ndiaye on the right, O'Reilly/Semenyo on the left: consistent with listed roles.
- Shot map: across = y (shotmap y is mirrored relative to averagePositions; Ndiaye's shots fall on the right, Semenyo's on the left, matching their average positions).

## Round 1 changes
See fixes-r1.md. Thesis reframed away from Haaland's big-chance misses (small sample) to City's one win in five and early concessions.
