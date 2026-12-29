# Check A (data): Pedri vs Vitinha

Recomputed from raw files with own code: `checks/checker-a/a1_league.py` (956 squad rows, percentiles, ranks, shares, charts 01-02), `a2_rest.py` (Rodri split, charts 03-06, 08, 09, 11, 12, ratings, heatmaps), `a3_extra.py` (heatmap peaks). data.json and derived.json were not used as evidence.

## Result
- **No printed number, rank, date, score or minute is wrong** in draft.md or chart-data/*.json. Rounding is correct everywhere.
- **Six sentences claim something the numbers do not support** (E1-E6). Fix before publishing.
- Four smaller wording points (M1-M4).

## Errors (claims contradicted by the data)
| # | Where | Printed | Correct | Suggested fix |
|---|---|---|---|---|
| E1 | "They have met twice", para after chart 10 | Pedri won nine duels, Vitinha recovered 11, "which is each man doing the other's speciality" | Only half true. Recoveries are Pedri's speciality (1st of 89). Duels are Vitinha's weakest area: 71st of 71, as the article says itself | "In the first, Pedri won nine duels and Vitinha recovered the ball 11 times, which is Pedri's speciality rather than his." |
| E2 | Year on year | "Vitinha has grown into more of everything" | Recoveries fell 5.81 to 5.67 and dribbles 0.55 to 0.50 (both on chart 12) | "Vitinha has grown into more of the ball and more of the attack: ..." |
| E3 | Rodri section: "when Rodri was out", "Without Rodri", "74.2 ... with him, 77.4 without" | Reads as Rodri absent | In 4 of the 7 Rodri came off the bench: Athletic 27 min, Rayo 26, PSG 30, Deportivo 33. He was absent from only 3 (Atlético away, Villarreal, Sabah). Deportivo, one of the two "best days", is one of the four | Say "when Rodri did not start" throughout and add "he came off the bench in four of the seven" |
| E4 | Closing section | "few midfielders in Spain do any of them better" (recoveries, beating the first presser, key passes) | Recoveries 1st and key passes 6th of 89, but completed dribbles 25th of 89 (73rd percentile): 24 do better | "and few midfielders in Spain do the first or the last of them better" |
| E5 | Long-ball section | "No other part of their passing is this far apart" | Completed chipped passes are further apart: 2.39 v 8.65 per 90 (3.6x) against 3.4x for long balls. In raw count, own-half passes differ more (17.2 v 6.8 per 90) | "Nothing else on the chart below is this far apart" (true as a ratio) |
| E6 | Percentiles section | "His one real gap is interceptions, in the fifth" | Interceptions are the lowest, but duels won is 38th and shots 45th on the same chart, and he is dribbled past more often than all but 13 of the 89 | "His biggest gap is interceptions, in the fifth" |

## Minor
- **M1** "Pedri's passing has not moved": completed passes 80.4 to 80.1 is right, but completed long balls fell 4.02 to 2.77 on the same chart. Suggest "Pedri's passing volume has not moved".
- **M2** "The day before Barça went to Paris": the source (D7, 19 Oct) is the day before the match. Suggest "The day before Barça played in Paris".
- **M3** "had seldom run the game from deep": the French is "pas si souvent" ("not that often"). "Seldom" is a little strong. Suggest "had not run the game from deep that often".
- **M4** Heatmap: "33.7% fall in the left lane, with the densest patch just over halfway". The peak is about x 60-64, y 62-66, just inside the central lane (the left lane starts at y 66.7). Suggest "the densest patch is left of centre, just over halfway".

## Passed
- **Pool:** 160 players = 89 + 71, no duplicates; median 41.5. Ranks and percentiles, including all 24 on chart 07. Maxime López (Paris FC) 88.9, 22.3 back.
- **League:** all per-90s, totals, accuracy, loss per 100 touches (10.8 / 8.2 / Rodri 5.5), one key pass per 32 and 63 passes, opposition-half share 66.5% / 61.4%, club pass shares 16.3% / 15.9% / 12.4%.
- **20 Oct 2026:** 53%, 4-2, Pedri off on 60 at 1-1, Vitinha 81' for 3-2, xG 0.033, from outside the box, **Joan García in goal**, **Rodri on the bench** (on at 60 for Bernal), Pedri beside Bernal, two errors leading to shots, Vitinha 56 passes.
- **First defeat of the season:** confirmed from the calendar.
- **1 Oct 2025:** 1-2, nine duels, 11 recoveries. Key passes 0 in 180 min and 3 in 139. This is their only shared 25/26 Champions League match, so "met twice" holds.
- **Rodri split:** 18 starts, 11/7, 814/537 min, every value on chart 08 and every row of its log. Villarreal 6 key passes, Deportivo 109 passes.
- **Champions League:** 310 v 524 min, all chart 09 values, big chances 5 v 2, ratings 7.04 / 7.78, City and Villa both away for Vitinha, Pedri out v City with a muscle injury.
- **Ratings:** all 40 match ratings; Vitinha's lowest 7.1; Pedri under 7 in **nine of 22**; averages 7.20 / 7.70; 79 and 67 min per appearance; six full 90s in 18 starts; 18 min v Real Sociedad.
- **Season totals:** 1 goal, 1.11 xG, 16 v 31 shots. All 14 rows of chart 12.
- **Heatmap** shares and points. **Best recoverer:** Pedri leads Barça's outfielders with 300+ league minutes.
- **Two of the seven among his best days:** 7.8 and 8.1 are his fourth and second best ratings.
- **Fixtures and injury:** Espanyol Sat 2 Jan, Sporting (Copa) 7 Jan, Osasuna 10 Jan. De Jong still out (calf) in the 30 Dec squad file. Vitinha 172 cm.
- **Quotes:** wording, speakers, outlets, dates and all 9 URLs match sweep.md. Translations are fair apart from M3.
- **Style:** no em-dashes; "Sofascore" absent from prose and captions. The chart images carry a faint "Data: Sofascore" credit. All 12 PNGs were viewed at reduced size; no wrong value seen.

## Unverifiable from the files
- "PSG have the ball a great deal in a division where few teams dare to take it off them": no league possession data was checked.
- The Guardian original was not opened (sweep G). The draft correctly credits A Bola's Portuguese version.
- Quotes were checked against sweep.md only, not the live pages. The AS original (B2) was not found, and Ara's Flick quote is a Spanish translation.
- Reasons given for tactics (why Luis Enrique moved Vitinha, what Flick's press wants, why Pedri dribbles less) are opinion.

## Optional context
On 1 Oct 2025 Vitinha was charged with an error leading to a goal and rated 6.5. The article mentions Pedri's two errors in 2026 but not this.
