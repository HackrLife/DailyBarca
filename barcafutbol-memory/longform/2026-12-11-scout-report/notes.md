# Notes: scout report, 11 Dec 2026 (Sydney)

## Proposed metadata
- **title:** Thom van Bergen wins the ball back like almost no striker in six feeder leagues. Barca's No.9 problem has a name to watch in Groningen
- **custom_excerpt (≤300):** Barça have one senior specialist No.9 and a winger turning 30 doing the scoring. A screen of 133 strikers in six feeder leagues finds Groningen's Thom van Bergen: elite pressing, 4.60 shots per 90, and a finishing record that keeps him one to watch. (263 chars)
- **meta_title:** Thom van Bergen scout report: the pressing No.9 Barça should watch
- **meta_description:** 133 strikers, six leagues, one name: Groningen's Thom van Bergen, 22. His pressing, shots, heatmap, finishing audit and fit next to Raphinha and Gabriel Jesus.
- **tags (in order):** Scouting, Eredivisie, FC Groningen, Thom van Bergen, Gabriel Jesus, Raphinha, Oumar Diakité, Steve Ngoura, Artem Stepanov, Nicolò Tresoldi
- **slug:** thom-van-bergen-scout-report
- **verdict:** One to watch (not a priority signing; not "not for Barça").

## Structure (scout-report adaptation of the match structure)
1. Displaced opening: Raphinha turns 30 on Mon 14 Dec; Groningen v Feyenoord the day before.
2. The Need (chart 01).
3. The Screen (02 funnel, 03 recoveries v xG scatter) + self-audit on age checking and league scope.
4. Who He Is (profile, career path from Eerste Divisie, 08 form).
5. How He Plays (04 pizza, 05 heatmaps v Jesus, 09 engine) + kick-off audit on the centre-circle hot spot.
6. The Finishing Question (06, 07) — main self-audit: 24 goals from 36.60 xG over three Eredivisie seasons.
7. The Barça Fit (10 v Jesus and Raphinha) — "per-90s in the Eredivisie are not per-90s in LaLiga" stated plainly.
8. The Risks (11) — aerials, first touch, home/away split, sample, pool-only percentiles.
9. The Other Four (12 matrix, 13 value scatter) — one paragraph with key numbers + why not Diakité.
10. Close/verdict: "One to Watch, Not Yet One to Buy"; loops to Raphinha's birthday.
Charts are numbered in article order 01-13.

## Choices
- Every number recomputed from raw/ by chart-lib/derive.py (writes derived.json); data.json and scrape-log.md were used only as a map, then cross-checked. Reproduced: pool 133, 77 past the output bar, 34 aged 18-23, Van Bergen percentiles (e.g. xG 92.4, shots 98.5, recoveries 99.2).
- Percentile = (others below + 0.5 x ties) / 132 x 100, pool-only. Inverted for "fewer is better" metrics in chart 11.
- Physical per-90s are the provider's own figures over tracked minutes (1,245 of 1,330 for Van Bergen), stated in chart 09's note and the text.
- Van Bergen is the featured colour (grana #a50044); Jesus #8a8a8a and Raphinha #E8B000 per design_system.md player colours, in charts 01 and 10 alike (round 1).
- Provider never named in text, headings, captions or chart titles; charts carry "Data: Sofascore" small in #3a3a3a bottom left and "Dev Das · BarcaFutbol · @HackrLife" bottom right. All 13 charts passed the house validator plus the in-canvas check; all PNGs opened and checked.
- League mapping for chart text: league counts in the pool from raw/feeder-leagues-teams.json — Eredivisie 26, Primeira Liga 18, Belgian Pro League 27, Austrian Bundesliga 21, Swiss Super League 19, Danish Superliga 22.

## Is another shortlisted player the stronger piece?
- **Diakité** has the loudest numbers (1.07 npG/90, 1.10 xG/90, both pool-best) and a June 2027 contract, but 672 minutes (7.5 games), ground duels 26th pct, key passes 19th pct. Too small a sample to lead a scout report; argued in the piece.
- **Tresoldi** is the most complete (aerials 53.7%, xG 0.91) but valued €38m and already in the press cycle — a benchmark, not a discovery.
- Data supports keeping **Van Bergen**: largest minutes, unique press+chance profile (only striker in the pool with ≥0.60 xG/90 and ≥3.50 recoveries/90), highest rating in the age band.

## Gaps / not verified
- Top-5 leagues, Brazil, Argentina, Sweden, Norway NOT screened (topPlayers items too large to read; see scrape-log §5). The piece says so.
- Ages/values only pulled for the 77 strikers past the output bar; under-24s below the bar were never age-checked. Stated in the piece.
- No shot map (no shot-level coordinates pulled); finishing section uses season aggregates.
- Team-level playerStatistics assumed league-only; confirmed for Van Bergen (team-level 1,330 min / 11.1283 xG = his Eredivisie seasonStatistics) and for Jesus (308 min = LaLiga 26/27 seasonStatistics). Not checked for every pool member.
- Heatmap "own half" share (30.4%) uses x<50 on the 0-100 heatmap grid; centre-circle hot spot partly kick-offs (flagged in text). Left/right orientation uses the same transform as the 9 Dec Fermín profile (x across = 100 - y).
- xG includes penalties (no npxG in raw); Van Bergen took 2 penalties (1 scored).
- No league-strength coefficient in raw; the "Eredivisie per 90 is not LaLiga per 90" caveat is qualitative only.
- **Quote (round 1):** the FCUpdate headline quote was CUT (page cannot be opened; orchestrator ruling). The piece now has no quotes. Replacement line: "He stayed at Groningen this summer, and has since put together the best-rated league season of his career."
- No Barça interest implied; AZ / Villarreal / unnamed CL-club reports in sweep.md deliberately NOT used (snippet-level, no original). No fee or wage figures used. Tresoldi–Barça Sport report NOT used (original not located).
- Abdelkarim injury date comes from the Málaga preview raw (matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/lineups-headToHeadMatches.json), not this folder.
- "Barça play half their games away from home" and "Flick's Barça press from the front" are general football statements, not data claims.

## Round 1 (checks A and B)
All open errors fixed except B25 ("Barca" without accent in the headline is house style; rejected by the orchestrator). See fixes-r1.md. derive.py now rounds half-up and keeps incumbent per-90s unrounded (Raphinha xG/90 1.244756 -> 1.24).
