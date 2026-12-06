# Check B, round 2: Barcelona 4-1 Celta Vigo (16462494)

Checker B, 6 Dec 2026. This is a full pass on the files as they stand after `fixes-r1.md`. Nothing was edited and nothing was committed.

## 1. Data

- **checkb/ re-pull:** run 9taa3Frn8VClPBLCG, dataset 4uJmFkLdcgSmezyvy. It is still identical to raw/ on all 7 sections (0 value differences).
- **New or changed numbers:** each was diffed against the checkb/ values.

| Number | Recomputed from checkb/ | Result |
|---|---|---|
| Shots against average 7.3 | 116/16 = 7.25 | OK |
| Goals against average 1.13 | 18/16 = 1.125 | OK |
| Rodri key passes per 90: 1.3 | 1/72 × 90 = 1.25 | OK |
| Raphinha tap-in "under two metres" | 1.68 m | OK |
| Gavi xG to xGOT, 0.06 to 0.49 | 0.0588 / 0.4943 | OK |
| Gordon xG to xGOT, 0.03 to 0.69 | 0.0318 / 0.6949 | OK |
| xGOT 2.74 vs xG 3.33 | statistics ALL | OK |
| 14 of 21 shots off target | statistics ALL | OK |
| Radu goals prevented -1.26 | -1.2554 | OK |
| Custom excerpt (184 characters) | — | OK |

- All other numbers in the draft are unchanged since round 1, when they were verified against raw.

## 2. Analysis

- All four round-1 analysis fixes are in the draft.
  - A1: "second string" and "from the bench" now occur 0 times.
  - A2: the xG/xGOT audit is consistent with the numbers.
  - A3: the sub-cause claim is hedged.
  - A4: "in far fewer minutes" is in the article.
- The 4' VAR line still matches the data, and minutes are stated wherever raw totals are used. No overreach found.

## 3. Visuals (all 26 PNGs opened: 22 charts and 4 X renders)

**Passes on all 26:**
- The subtitle names the match exactly.
- The credit reads "Dev Das · BarcaFutbol · @HackrLife".
- "Data: Sofascore" is small and dark grey.
- Sofascore does not appear in any title, subtitle or legend.
- Team colours and pitch sides are correct.

**Round-1 visual fixes:**

| Fix | Chart | Result |
|---|---|---|
| V2 | 17 and x-17 | Boxed labels with leader lines; no overlap. Confirmed |
| V3 | 01 | #3 and #5 nudged apart; note added. Confirmed |
| V4 | 09 | Legend shows only the tiers used. Confirmed |
| V5 | 15 | Title is now caps. Confirmed |
| V6 | 04, 06, 07, 19 | Label boxes; lines pass underneath. Confirmed |
| V7 | 22 and x-22 | Duplicate date removed. Confirmed |
| E2, E3 | 16, 21, 20 | Values 7.3, 1.13 and 1.3 confirmed; chart 16 title is TEAM HEATMAPS |
| V1 / E4 | 08 | **Not applied** |

## 4. House rules and structure

- **Sofascore in the text:** 0 mentions. "the chart shows" and other chart walk-throughs: 0. The R2 rewrites are in place.
- **Headings:** specific to the match.
- **THE QUESTION:** the opening asks the question plainly, the sections answer it in evidence order, and the answer is one paragraph.
- **Rotation:** the structure and opening differ from the last reviews, and the first chart is average positions. OK.
- **Chart intros:** 22 checked, no two consecutive the same, and the prose matches each comment. R1 is fixed: 08 now opens with the consequence.
- **Word count:** the body, excluding comments and alt text, is **2,866**, inside 2,500–3,000. With the H1 and standfirst it is 2,919.
- **Spelling, accents and voice:** OK.

## 5. Thread

- **Posts:** 7. Character counts: 251, 256, 258, 302, 266, 324, 278.
- 🧵 is on the opener and it is the only emoji.
- No we/us, no "!", no "Data: Sofascore". 3 hashtags, all in the last post.
- Post 6 (the A2 fix) is correct.

## Open errors (2)

**1. Chart 08 card text still reads "a metre from the line".**
- The PNG, `chart-lib/build_charts.py:245` and `chart-data/08.json:86` all still have the old wording.
- `fixes-r1.md` E4/V1 claims this was applied. It was not.
- It contradicts the body and alt text ("under two metres", 1.68 m) and the chart's own "shot from 2 m".
- Fix in build_charts.py line 245 (and in chart-data/08.json "fact"): `his shot across goal found Raphinha a metre from the line.` -> `his shot across goal found Raphinha under two metres from the line.`
- Then re-render chart 08.

**2. Thread post 4 was not given the A4 like-for-like qualifier that the article received.**
- `Every other substitute produced less xG + xA than the starter he replaced.` -> `Every other substitute produced less xG + xA than the starter he replaced, in far fewer minutes.`
- The post becomes 324 characters.
