# CHECK A (data): Real Zaragoza v FC Barcelona preview

Checker A, working separately from the writer. Every figure was recomputed from `raw/*.json` with my own scripts in `preview/checks/checker-a/` (c1 to c6, with outputs in `c*.out`). No writer code was imported, and data.json and chart-data were not trusted. I read chart-data only to compare it with raw, and opened every PNG to read the printed values.

## What was checked

| Category | Items checked | Result |
|---|---|---|
| Event identity (id, teams, home/away, competition, round, date/time UTC and Spain, weekday, managers) | 9 | all OK: 17625402, Real Zaragoza (home, 2815) v FC Barcelona (away, 2817), Copa del Rey 26/27 Round of 32, 2026-12-15 20:00Z = 21:00 Spain, a Tuesday |
| League tables (both top sixes, leads, W/D/L, GF/GA, pts, xG 29.48) | 90 cells + 4 text figures | all OK |
| Form and streaks (last 10 W/D/L and goals, clean sheets, 10 wins, 17 unbeaten, the opening-day defeat, Málaga 6-0 and the 2.5 h gap) | 14 | all OK. "Unbeaten in 17" recomputed as 15 league + 2 Copa since the round-1 loss at Gimnàstic (friendlies excluded), so "17 matches in all competitions" is correct |
| Team season stats and ranks (possession 62.6 / 69.3, passes, shots, SoT, key passes, clean sheets 10, conceded 13 rank 2, tackles 26, clearances 34, def. contributions 36, xG 14.77) | 16 | values OK; direction checked where possible (see W1) |
| Goal timing (12 blocks per team, totals, halves, 76-90, 1-15) | 24 blocks + 10 derived | all OK (ZAR 1/3/6/5/4/12 = 31, conceded 3/0/2/1/2/5 = 13; BAR 9/10/11/9/13/16 = 68, conceded 5/3/1/2/1/6 = 18) |
| Zaragoza's last three (scores, half-times, scorers, minutes, assists, possession, shots, big chances, saves, xG, totals 6.43/2.75, formations, captain) | 30 | all OK |
| Average positions (4-2-3-1, full-back depth, Ademo v centre-backs, Jardí on the right) | 8 | OK, with W2 |
| Player season figures and per 90s (Jardí, Sans, Espiau, Díez, Saidu, Ureña, Delgado, Cuenca, D. González, Westerveld, Herrera, Gabriel Jesus, Olmo, Gordon, Gavi, Bernal, Rodri, Cancelo, Balde, G. Martín) | about 95 | all OK, rounding included (e.g. Díez possession lost 13.97 → 14.0; G. Martín aerials 19 of 30 = 63.3%) |
| Jardí percentiles (8 metrics, set of 10) | 8 | all OK (66.7, 55.6, 66.7, 88.9, 88.9, 88.9, 77.8, 100) |
| Head to head (last 10, 33-7, 86 finished meetings 54-19-13, 4 Copa legs, aggregates, away goals) | 20 | all OK |
| Barça absentees (7 names + reasons), squad of 32, 11 players with minutes | 10 | all OK; missingPlayers and squad injury flags agree |
| Charts: chart-data against raw, and printed PNG values (14 in charts/, 4 in charts-x/) | 18 PNGs | all printed numbers OK |
| Press paraphrases against sweep.md (outlet, link, meaning) | 13 | links and meanings match; see W5 to W7 |
| Numbers taken from the press | – | none found. Every article number traces to raw |
| "Sofascore" in body, headings, captions or alt text (HTML, draft.md, published .md) | 4 files | none |
| Thread: length, hashtags, data-source line | 5 posts | 313/317/310/322/284 chars (all ≤500, and match the declared counts); 3 hashtags, on post 5 only; no "Data: Sofascore" line |
| HTML against draft.md | full text | same body text and alt text |

## ERRORS

**E1. "Best finishing rate in the squad": the data cannot carry this claim.**
- Location: HTML/draft, section "Barça: Ten Wins, Seven Absentees, A Copa XI": "That is a small sample, from ten appearances and three starts, but it is the best finishing rate in the squad."
- The problem: season statistics were pulled for only 11 of the 32 Barça squad players (run 4; `raw/players-profile-...-offset0-9.json` and `offset9-8.json`). Raphinha, Fermín López, Adeyemi, Gistau, Koundé, Cubarsí and the others have no figures in raw. Among the 11 players pulled, Gabriel Jesus does lead both goals per 90 (5/340×90 = 1.32; next is Gavi at 0.32) and conversion (38.5%). Nothing in raw shows him leading the 32-man squad.
- Correct form: scope it to the data, e.g. "the best goals-per-90 rate of the Barça players pulled for this preview" or "of the six rotation candidates in the chart". Source: `raw/players-profile-attributes-characteristics-seasonStatistics-offset0-9.json:items[id=794839].seasonStatistics.statistics` (goals 5, minutesPlayed 340, goalConversionPercentage 38.46); the comparison set is the 11 Barça items in the two profile files.

## WARNINGS

- **W1. Rank direction for clean sheets, tackles, clearances and defensive contributions is assumed.** Chart 03 says "Rank 1 = most (for goals conceded: fewest)", and the text reads 26th/34th/36th as "few". From the standings I confirmed the direction only for goalsScored (31 = 3rd most of 40: Villarreal B 33, Alcorcón 32) and goalsConceded (13 = 2nd fewest: Ponferradina 12). Raw has no 40-team lists for the other stats. The assumption is plausible: Barça, with the most possession, rank 20/20 for defensive contributions and interceptions. But it cannot be verified.
- **W2. "Ten metres or more deeper" at Castilla.** Sangalli's averageX moves 48.4 → 38.6 = 9.79 units. That is 10.3 m only on the writer's 105 m pitch scale, and 9.8 m on a 100 m scale. Escudero's 12.35 units is safe. "About ten metres" would be safer. Source: `raw/zaragoza-match-16599873-lineups-averagePositions.json` and `...16599841...`, averagePositions.
- **W3. "Data: Sofascore" is printed in the footer of every chart PNG**, including the four charts-x images attached to the thread. The text, captions, alt text and thread lines are clean. Whether the image credit is allowed is a house-style call for the orchestrator.
- **W4. The HTML has no headline or standfirst.** It starts at "Saturday night in Madrid". The title and standfirst exist only in draft.md and the published .md. Their figures are correct: 12 of 31, 36th of 40, unbeaten in 17, 10 straight wins.
- **W5. ClaroSports positions were assigned by the sweeper.** sweep.md #14/#37 say "positions mine, unconfirmed" and "order as listed". The article presents a back four and midfield three, and "Cancelo or Alejandro Balde, depending on the predicted XI you read" relies on that assignment of Cancelo to left-back.
- **W6. Khelnow's Barça XI is incomplete.** The front three was not visible (sweep #15). The article lists eight names and does not say three are missing.
- **W7. Minor stretches in press attributions.** The "Tachi and Barrachina are injured" quote is "in the same presser (as relayed)" (sweep #27), not clearly Hoy Aragón's own words. "Not distracting his side **from the league**": the headline says only that the Barça game does not distract them. Both are close in meaning.
- **W8. Chart 14 headline: "Six goals and five assists from the right flank".** The data shows Jardí's average position on the right in only two games, not where his goals and assists came from.
- **W9. x-03 subtitle: "First of 40 with the ball".** Corners are 2nd and goals scored 3rd in the same block. The chart-03 version names the specific firsts and is accurate.
- **W10. Raw internal inconsistencies** (not used in the article, noted for the record). Team `saves` is 13, but Westerveld's player `saves` is 27. Team `penaltiesTaken` is 2, but `penaltyGoals` is 4, which equals Sans 2 + Jardí 2 as written. Team xG is 14.77 against 29.48 in the standings; the article flags this correctly and uses neither.
- **W11. "The most goals of any Zaragoza player pulled for this preview" (Jardí, 6).** This is correctly scoped and true. The pulled players account for 25 of 31 goals, so no unpulled player can have more than 6. Jardí is at least joint top scorer. No change needed.
- **W12. "Across all 86 listed meetings".** Correct for the finished items listed, but the list starts only in 1969 and has just 4 Copa legs, so it is not a complete history. The word "listed" covers it.
- Cosmetic: chart-data/05 still carries a `mal_xg` key, a template leftover. It is not printed.

## Could not be verified

- Rank direction for stats other than goals scored and conceded (W1).
- Anything in the press items beyond the sweep snippets: all 56 sweep items are SNIPPET, 0 FETCHED. That covers venue name, Ibercaja Estadio details, Tachi/Barrachina injuries, predicted XIs, the Herrera quote, and Flick's squad and rotation reports.
- Zaragoza injuries: raw has no Zaragoza missingPlayers or injury flags.
- Burgos match line-ups and incidents come from a hand-transcribed [T] file, and the Burgos statistics hold xG only. The 5-0 score, the 3-0 half-time and xG 3.15–0.77 match the [W] core file.
- Whether the 76-90 block includes stoppage time (a source definition question). It does not affect any claim.

OPEN ERRORS: 1
