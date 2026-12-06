# Check B: Barcelona 4-1 Celta Vigo (16462494), analysis, visuals, structure, prose

Checker B, 6 Dec 2026. Independent of the writer and of checker A. No edits made to draft, thread or charts. Nothing committed.

## 1. Independent re-pull and diff

- Run 9taa3Frn8VClPBLCG (zen-studio/sofascore-scraper), dataset 4uJmFkLdcgSmezyvy, input `{"matchIds":["16462494"],"maxItems":1,"matchSections":[details,statistics,lineups,incidents,shotmap,momentum,averagePositions,bestPlayers]}`, maxTotalChargeUsd 1.00. Status SUCCEEDED in 15 s.
- Reads: the meta fields inline, then `statistics,lineups`, `incidents,shotmap,lineups` and `meta+momentum,bestPlayers,averagePositions,lineups`. The tool saved each of these to disk and they were copied unchanged to `checkb/`.
- Diff: a deep recursive comparison of values against `raw/*.json` items[0].
  - meta (id, teams, score 4-1, HT 1-0, date 2026-12-05): **0 differences**
  - statistics: **0** · incidents: **0** · shotmap: **0** · momentum: **0** · averagePositions: **0** · bestPlayers: **0** · lineups: **0**
- **Result: the re-pull matches the scraper's raw files exactly.**

## 2. Analysis

About 120 numbers in the draft were checked by recomputing them from raw: player lines, team stats by half, shotmap ranks, the momentum split (39 of 46), season averages (62/16, 51.78/16, 328/16, 94/16, 116/16, 18/16, 68.625), standings (45 pts from 16, 15 wins, Real Madrid 36 from 15), fixtures (City Tue 8 Dec, Málaga Sat 12 Dec) and sub timings (56, 56, 72, 72, 80; Celta 46 x3, 58, 73). **All of them match.**

- **VAR 4':** incident `varDecision`, class `penaltyAwarded`, `confirmed:false`, Adeyemi. No penalty situation appears among the 29 shots. The draft says exactly that. OK.
- **Raphinha's 34 minutes:** the minutes are stated wherever the numbers are raw totals, and the pizza is labelled "raw match totals, not per 90". The per-90 matrix flags Pedri (34') and Olmo (18') as small samples. OK.
- **Sub claims:** timings are supported (2-0 one minute after the 56' double change, built by starters, per footballPassingNetworkAction). Press accounts are not used as data (the one press reference, line 63, is labelled as press). OK.

### Open errors (analysis)

**A1. Overreach: "second string" / "built from the bench".** The XI kept Joan García, Koundé, Cubarsí, Rodri, Fermín and Gavi. Only Pedri and Raphinha were rested and Lamine was injured, and the notes say "five changes" could not be verified.
- Standfirst (and notes custom_excerpt): `Flick's second string made the chances` -> `Flick's rotated XI made the chances`
- Line 55: `A side built from the bench was doing the hard part` -> `A rotated side was doing the hard part`

**A2. xG audit reasoning contradicts itself (line 193).** xGOT 2.74 < xG 3.33 means placement across the 21 shots cost Barça about 0.59. The +0.67 over xG is therefore Radu's -1.26 netted against that. It does not come from "most" being Gavi and Gordon's placement.
- `which sounds like finishing luck until you notice their xGOT, 2.74, was lower than their xG. Most of the over-performance is Gavi's and Gordon's placement on two low-value shots against Radu's minus 1.26.` -> `but their xGOT, 2.74, was lower than their xG: across 21 shots, 14 of them off target, the placement cost them. Gavi and Gordon placed two low-value shots superbly (0.06 to 0.49, 0.03 to 0.69); the rest of the gap is Radu's minus 1.26.`
- Thread post 6: `→ Goals minus xG +0.67, built on Gavi and Gordon placing two low-xG shots` -> `→ Goals minus xG +0.67, despite xGOT (2.74) below xG: Radu finished on -1.26 goals prevented`

**A3. Sub cause claim not isolated (line 169).** The half split cannot separate Giráldez's changes from game state (2-0 at 57', 3-0 at 68').
- `His three half-time changes did change the game's geography.` -> `After his three half-time changes the game's geography did shift.`
- `That trade was the night's tactical hinge, and Celta lost it.` -> `Whether the changes or the scoreline opened that space, Celta paid for it.`

**A4. Like for like (line 121).** `Every other substitute produced less than the starter he replaced.` -> `Every other substitute produced less than the starter he replaced, in far fewer minutes.`

## 3. Visuals (26 PNGs opened: 22 charts + 4 X renders)

**Passes on all 26:**
- The subtitle reads "Barcelona 4-1 Celta Vigo · LaLiga 26/27 · 5 Dec 2026".
- The credit reads exactly "Dev Das · BarcaFutbol · @HackrLife". No "HackrLife Media LLC", no "StatsDex".
- "Data: Sofascore" sits bottom-left, small and dark grey.
- Sofascore does not appear in any title, subtitle or legend.
- Barça are crimson and Celta are blue throughout.
- Pitch sides check against the coordinates:
  - Adeyemi right and Gordon left (avg y 28.8 / 80.2).
  - Barça's heat is deep left and Celta's is high on their right.
  - Gavi's shot is right of centre (y 39.7).
  - The 81' build-up is on the left (y 78).
  - Rueda is on Celta's right in chart 19.
- Every value printed on the charts was spot-checked against raw (per-90 matrix, radar 92.2/77.2, season bars, bench pairs). OK.

### Open errors (visuals)

- **V1. 08-goal-raphinha-2 contradicts the prose.** Card text: `found Raphinha a metre from the line` -> `found Raphinha about two metres out`. The prose and the chart's own "shot from 2 m" both use 1.7 m.
- **V2. 17-shot-map and x-17 have overlapping labels.**
  - "Raphinha 81'" is overlapped by shot circles, most badly in x-17.
  - "Gordon 57'" sits between two goal markers and reads as the label for the 68' marker.
  - Fix: offset the labels with leader lines. Put Gordon 57' above its own marker and Raphinha 81' below the six-yard box.
- **V3. 01-average-positions:** Celta #3 (M. Alonso) and #5 (Carreira) markers overlap and the "5" is hidden. Fix: jitter or offset one marker and keep its label.
- **V4. 09-raphinha-pizza:** the legend shows a "50-69th percentile" swatch in bright blue (Celta-like) that no segment uses. Fix: drop the unused legend entry.
- **V5. 15-team-radar:** the title is Title Case while every other chart is caps. `Team Performance Radar` -> `TEAM PERFORMANCE RADAR`.
- **V6 (minor). Line clutter:**
  - 06: the "Anthony Gordon" label overlaps the carry line and "carried 14 m".
  - 19: the "Joan García" label is crossed by the shot line, and "carried 25 m" is crossed by the carry line.
  - Fix: nudge the labels clear of the lines.
- **V7 (minor). 22 / x-22:** the date appears twice (subtitle and venue line). `Spotify Camp Nou | 5 December 2026 | Half-time 1–0` -> `Spotify Camp Nou | Half-time 1–0`

## 4. House rules and structure

- **Sofascore in article text:** 0 mentions in prose, captions, alt text, standfirst or thread. "the chart shows": 0.
- **Headings:** all specific to the match. OK.
- **THE QUESTION:**
  - The question is asked plainly (para 2).
  - Sections answer it in evidence order.
  - The answer is one paragraph (line 231).
  - The coach's prescription and the Málaga line come after it. This is acceptable but not strictly "closes with the answer". Advisory only.
- **Rotation:**
  - THE QUESTION is not among the last four structures (THREE ACTS, BAGGAGE, UNSUNG, CALLBACK). OK.
  - The opening (reader's question) differs from the previous one (the Metropolitano callback). OK.
  - The first chart is average positions. OK.
- **Chart intros:**
  - No two consecutive intros are the same (22 checked). The prose does what each comment says, except 08.
  - **R1. Intro 08 "consequence first":** the prose is a chronological build-up. `The fourth goal is a stranger thing, and the data is good to it.` -> `The fourth goal was a tap-in from two metres, and almost all of it was made by someone else.`
- **R2. Walking the reader through a chart:**
  - Line 143: `Put creation and finishing on the same axes and two Barça players separate from everyone else on the pitch.` -> `Two Barça players stand apart from everyone else on the pitch, one as creator and finisher, one as pure finisher.`
  - Line 149: `The two Celta men nearest them are Rueda and Moriba` -> `Celta's most dangerous men were Rueda and Moriba`
  - Line 187: `Zoom in on the goalkeepers and the night looks different again.` -> `The goalkeepers tell a different story again.`
  - Line 187: `Scale that up to the two teams.` -> `The same audit runs across both teams.`
- **Word count** (excluding comments):

  | What is counted | Words | In range? |
  |---|---|---|
  | Body after the standfirst, alt text excluded | 2,849 | Yes |
  | Including alt text | 3,529 | No |
  | Excluding alt text and captions | 2,482 | No |

  This passes if alt text is not counted, which is the usual convention. Flagged so the editor can confirm.
- **Spelling and accents:** Raphinha, Fermín, Koundé, Cubarsí, Giráldez, Gavi, Adeyemi, Gordon, Swedberg, Núñez, Fariñas, Gerard Martín, Ionuț Radu are all correct.
- **Grammar and voice:** fine. Optional clarity fix at line 133: `It is the right number for the wrong reason. He is the reason this was comfortable.` -> `The number is fair; the way he earned it is the story.` The original overclaims against the piece's own answer, which credits the whole rotated XI.

## 5. Thread

- **Posts:** 7. Character counts (Python len): 251, 256, 258, 302, 266, 305, 278. All are 500 or under.
- 🧵 is on the opener. Emoji total: 1.
- No we/us, no "!", and no "Data: Sofascore".
- 3 hashtags, all in the last post.
- All numbers match the article and raw. The only open item is A2 (post 6).

## Summary of open errors

| Area | Errors |
|---|---|
| Analysis | 4 (A1–A4) |
| Visuals | 5 (V1–V5), plus 2 minor (V6–V7) |
| Structure and prose | 2 (R1, R2) |
| Thread | 1 (shares fix A2) |

The re-pull diff is clean.
