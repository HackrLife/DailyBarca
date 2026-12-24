# Checker A (data): scout report, 25 Dec 2026

Method: recomputed from raw/ (and the 11 Dec raw for POR/BEL/AUT/SUI/DEN) with my own code in checks/checker-a/ (pool.py, people.py, matches.py, rest.py, charts.py). data.json and derived.json were not used as sources. draft.md not edited.

## Count
- Chart data: 1,237 plotted fields checked by script: chart 3 = 927 (309 players x minutes, passes, recoveries), the other twelve = 310. Passed 1,234; 3 failed (E3 and E5).
- The 13 PNGs were also read by eye against chart-data. Extra failures there: two printed labels on chart 9 (E3).
- Prose, headline, standfirst, alt text, captions: checked paragraph by paragraph as listed below, not given a single invented total. 5 errors (E1-E5) and 6 soft points (S1-S6).
- Quotes and links: 6 direct quotes and 11 link placements checked against sweep.md; all 17 match in wording, translation, attribution and claim. The pages were not reopened.

## Errors

**E1. Screen: a left-footed under-25 in the pool was missed.** (Funnel "15", "How did 309..." paragraphs 1 and 2, charts 2 and 13, caption "Nobody else in the group reaches 30 passes".)
- Ruud Nijstad, FC Twente, is in the 309: 1,125 min, 32.56 completed opposition-half passes per 90 and 12.32 in the final third, second to Baas in the Eredivisie on both. He is in neither profile file, so his foot was never checked.
- Web search summaries (Eredivisie.nl and FCUpdate profiles) give left foot, born 17 Jan 2008, centre-back. They also show Barça links: FCUpdate, 19 Nov 2026 (https://www.fcupdate.nl/voetbalnieuws/2026/11/fc-barcelona-krijgt-concurrentie-gevecht-ruud-nijstad). One report says he is injured. I could not open the pages (proxy 403), so confirm by pulling his Sofascore profile.
- If confirmed: at least 16 names, not 15; he breaks 30, so the chart 13 caption fails for the wider group; and he belongs in the piece.
- "Fifteen of those we checked" is literally true, but the disclosure hides where the gap is (E2).

**E2. "leaving out smaller-league defenders with modest ratings or few minutes, so a late developer in Denmark could have slipped past us".** Wrong description of the gap. 143 were unchecked: 35 of the 43 Eredivisie centre-backs (only 8 checked) and 108 of the 181 others; all 85 in Germany and France were checked. The Eredivisie is Baas's own league and the biggest hole. The rule (700+ min and 7.00+) was applied to 10 Dec figures, so players now above it were also missed: Ahmetcan Kaplan (794 min, 7.33), Wouter Goes (1,283, 7.03), Armando Obispo (1,312, 7.01). Marco Kana, above Baas for opposition-half passes, is unchecked too. Fix: check the feet of the other 35, or say so plainly.

**E3. Double rounding (rounded to 2 decimals, then to 1).**
| Where | Printed | Exact | Correct |
|---|---|---|---|
| "Why does the left foot matter?", chart 9: Cubarsí opposition-half passes | 37.6 | 37.549 | 37.5 |
| Same paragraph, chart 9: Martín opposition-half passes | 32.3 | 32.247 | 32.2 |
| Chart 12 and chart-data/12: Touré opposition-half passes | 23.7 | 23.645 | 23.6 |
Source: raw/team-2817-playerStatistics-matches.json; raw/shortlist-profile-attributes-seasonStatistics.json. Fix the rounding helper in the chart code.

**E4. "His top speed this season is 34.9 km/h, compared with 33.5 for Martín and 32.9 for Cubarsí ... he would lose fewer races".** These are domestic-league figures only. Across all competitions in 2026/27 (career-ratings raw files): Baas 35.37 (Conference League), Martín 33.84 (Champions League), Cubarsí 35.96 (Nations League). Cubarsí's best is higher than Baas's, so the "fewer races" inference fails against him. In LaLiga, Eric García (35.65) and Christensen (36.0) are also faster than Baas's 34.9. Fix: cut the comparison and the inference, or at minimum say "in the league" and drop the inference.

**E5. Percentiles computed on rounded values, creating false ties.**
- Chart 11, times dribbled past: printed 38, correct 36 (15 of 42 worse than him).
- Chart 4 data, tackles: 44, correct 45 (19 of 42 below). It changes only slice length.
- "Bottom half" in the prose still holds.

## Soft points
- **S1.** Standfirst, "The best passer among them": reads as best of 309. He is 5th for opposition-half passes, 11th for passes, 24th for accuracy (1st only for key passes). Among the 15, Lukeba (94.2%) and Touré (93.2%) are more accurate. Say on what measure and in what group.
- **S2.** Zabransky: chart 3 uses the 9-10 Dec pull (1,113 min, 23.29); charts 12 and 13 use 1,203 min, 26.03. His dot is unlabelled in chart 3. The feeder-league data is about two weeks older than the rest, and the draft does not say so.
- **S3.** "against 43 Eredivisie centre-backs" (alt text, charts 4 and 11): he is one of the 43, so it is 42 others.
- **S4.** Chart 5 alt text, "rising sharply in 2026/27": true, but opposition-half passes first fell from 30.0 to 25.0.
- **S5.** Src comment "recoveries 30th" should be 31st of 309. The prose, "more than nine in ten of the others", is right (278 of 308).
- **S6.** Barça's squad file also lists Àlex Campos (DC, right-footed, no league minutes). "Only left-footed" holds; the draft names only three right-footers.

## Passed
- **Opening:** derby 2 Jan; Gorrotxategi, boot to the face, 38', yellow upgraded to red after the screen; one-match ban per GOAL; Barça 51 v 43 points, both 18 played; feet of Cubarsí, García, Christensen, Martín; Christensen out, January return in the squad file; Martín at left-back that night.
- **Chart 1 and minutes:** 1,232 / 1,175 / 1,087 / 467, and starts.
- **Pool:** 43 + 85 + 181 = 309; 166 foot-checked; 15 among those; median 16.98; under-25 cut-off dates correct.
- **Ranks over 309:** opposition half 5th (38.65, behind Araújo, Kana, Lenglet, Tah: clubs correct); final third 2nd (17.57); key passes 1st (1.36).
- **Eredivisie ranks:** passes, opposition half, final third, key passes all 1st; accuracy 3rd (92.9%); long balls 42nd (1.29); fouls lowest (5 in 15 games).
- **Profile:** 23, dob 17 Mar 2003, 188cm, left, contract 30 Jun 2028, €17.5m, NEC loan 2023/24. Today's re-pull agrees with the older raw on every season statistic and all 15 ratings.
- **Seasons:** 7.94, 7.79, 17.57; key passes 0.31, 0.29, 1.36; Ajax possession 59.1%; Bouwman 1,091 min, 30.7, 10.5, ratios +26% and +68%.
- **Roles:** 11 left centre-back, 2 left-back, 1 midfield, 1 sub; 8.5 v Utrecht, 4-0, assist for the 39' opener; key passes 1.00 in the middle, Martín 1.00.
- **By opponent:** all 11 values; 225 of 435 (51.7%); other eight average 26.25; PSV 19, AZ 14; AZ his deepest league average position.
- **Touch maps:** 40.3% and 35.3%.
- **v Barça pair:** accuracy, final third, long balls, recoveries, ground and aerial duels, clearances; Martín 24 with Champions League minutes.
- **Europe:** 685 min; 6.65/7.18, 6.77/7.15, 7.25/7.32. PSV 1-3, 6.7. Feyenoord 1-1, 6 of 6 duels, 6 clearances.
- **Fitness and fixtures:** absent at Go Ahead Eagles 0-0; Willem II away 9 Jan, Feyenoord cup 13 Jan, Heerenveen away 31 Jan (3rd, 34 pts), Feyenoord home 28 Feb.
- **Shortlist prose:** every figure for Lukeba, Touré, Willemsen, Zabransky.
- **Market:** SPORT, Verweij, Cruijff, Baas, €30m and about €34m. Deco 18 Nov to Laporta 10 Dec is about three weeks.

## Not verified
- Nijstad's foot, from an opened page or Sofascore (E1); feet of the other 142 unchecked players.
- Quotes against the live pages; SPORT's original article (second-hand in the sweep).
- Míchel "formerly of Girona": not in raw or sweep.
- "Barça have had enough experience of hamstrings this year": no source; the listed injuries say calf, thigh, muscle and cruciate.
- Christensen's return beyond Sofascore's estimate; sweep.md found no confirmation.
- Tactical and editorial judgements (Eredivisie allows more time, opponents "sat deep").
