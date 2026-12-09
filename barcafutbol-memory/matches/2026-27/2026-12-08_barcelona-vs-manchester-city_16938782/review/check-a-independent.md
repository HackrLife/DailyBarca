# Checker A (data), independent: Barcelona 2-1 Manchester City (Sofascore 16938782)

Sources: raw/ post-match files only (each one `items[0]`). Recomputed with my own Python in the session scratchpad. I did not use data.json, checka/, build_charts.py or the writer's check files. I opened all 20 PNGs.

## Counts
- Items checked: 214 (draft prose 148, headline/standfirst 9, captions 20, alt texts 20, charts 20 checked against chart-data and raw, plus identity).
- PASS: 205
- OPEN ERRORS: 4
- ADVISORY (accurate, but the wording could be tighter): 3
- UNVERIFIABLE from raw: 4

## Identity: PASS
`raw/meta.json`, `raw/meta-extra.json`:
- id 16938782, 2026-12-08, 20:00Z (a Tuesday)
- FC Barcelona (2817) v Manchester City (17)
- UEFA Champions League 26/27, round 6
- FT 2-1, HT 1-0
- Spotify Camp Nou
- 4-3-3 v 4-2-3-1
- Flick v Maresca
- POTM Raphinha 8.0

## Key verifications (PASS)
- **Goals** (`incidents.json`): Fermín 34', no assist, 1 action. Haaland 73', no assist, 1 action, set piece, head. Raphinha 78', assist Dani Olmo, 6 actions: Rodri (52.6,55)->(60.7,13.6), Adeyemi, Raphinha, Adeyemi, Olmo isAssist, goal with left foot.
- **Cards:** Anderson 16' and Enzo 30', both yellow.
- **Subs:** 50' O'Reilly for Anderson. 66' Semenyo/Doku, Lewis/Nunes, Cherki/Enzo. 70' Bernal/Gordon. 84' Balde/Fermín and Jesus/Adeyemi. 89' Gavi/Olmo.
- **Timing:** shotmap timeSeconds 4651 - 4353 = 298 s = 4 min 58 s.
- **Per-shot xG/xGOT** (`shotmap.json`):
  - Fermín 0.2779/0.9622, high-right, regular
  - Haaland 0.2458/0.8606, low-left
  - Raphinha 0.2652/0.2644, low-left
  - Rodri 30' 0.0371, header, set piece
  - Gordon 5' 0.1269 (largest home non-goal shot)
  - Ndiaye 65' 0.1827 (miss)
  - Khusanov 90+2
- **Shot counts:** 16/8 shots. 10/2 in the first half. Fermín's goal was Barcelona's 8th shot.
- **Windows:** from 66', City 0.3933 v Barcelona 0.3616. Raphinha: 7 shots, 2 on target, sum xG 0.5534, sum xGOT 0.5596.
- **Distances:**
  - Fermín 7.09 m, Haaland 4.74 m
  - Raphinha pass to shot 27.87 m, using hypot(dx·1.05, dy·0.68)
- **statistics.json** (ALL/1ST/2ND): every team figure in the copy and on charts 09, 10, 11, 13 and 20 matches. Pass accuracy is 491/556 = 88.3 and 339/402 = 84.3. Goals minus xG is +0.66 and +0.18.
- **Momentum:**
  - First half: 46 points, 33 positive.
  - Negative runs after half-time: 53-55, 66-67, 73-78 (6), 86, 88-90.5.
  - MOM79 = +28, MOM70 = +30.
- **lineups.json:** every player stat in the copy is confirmed (Raphinha, Olmo, Fermín, Adeyemi, Rodri, Joan García, Donnarumma, Haaland, Semenyo, Cherki, Bouaddi, woodwork, minutes).
  - Rankings hold: Raphinha 20 possessions lost, the most in the match. Olmo xA 0.4343, the most on the pitch, 38.5% of the team's 1.1294. Adeyemi is joint second on rating with Haaland.
  - Missing players: Lamine Yamal, Pedri and Frenkie de Jong.
- **Per-90 figures** (chart 18): all cells recomputed, raw × 90 / minutes.
- **Bench sums:** City 0.3041, Barcelona 0.0095. Each pair on chart 19 recomputed.
- **Pizza** (chart 14): the comparison set is stated in the copy and on the chart (14 Barcelona outfield players who played). I recomputed all 9 percentiles (93/96/89/96/89/89/96/96/11). They match.
- **Average positions** (`averagePositions.json`):
  - Rodri 44.4, Olmo 52.6/60.1, Fermín 53.5/49.7
  - Adeyemi Y 25.3, Gordon Y 80.0, Raphinha 62.5/41.8
  - Haaland 67.4 is the highest of all starters
  - Nunes 55.4/15.0
- **Heatmaps** (`teamHeatmaps.json`), with x > 200/3 and x < 100/3: 793/638 points. Final third 22.6/22.4, own third 34.4/29.6.
- **Next fixture** (`team-2817-postmatch-lastMatches+nextMatches+squad.json` nextMatches[0]): Málaga CF v FC Barcelona, LaLiga, 2026-12-12 17:30Z, a Saturday.
- **Records:** there are no "first" or record claims in the copy.

## OPEN ERRORS
1. **Headline: "at the end of City's best spell".** The 73-78 run (6 points, sum -118) is only the longest City run of the second half. The first-half run 1-6 is just as long. The run at 22-25 is far stronger (-55/-82/-67/-37, sum -241). The body itself says "the longest spell of City pressure in the second half". Source: `raw/momentum.json`.
   Replace with: `# Barca beat Manchester City 2-1. Raphinha answers Haaland inside five minutes, at the end of City's longest spell of the second half`
2. **Standfirst: "from a six-action move that began with Rodri and ended with Olmo's pass".** The six actions include Raphinha's goal. A move that ends with Olmo's pass is five actions. Source: `raw/incidents.json` goal 78, footballPassingNetworkAction.
   Replace with: `from a five-pass move that began with Rodri and ended with Olmo's pass`
3. **Body, twice: "finds Dani Olmo on the edge of the area" and "Olmo's pass, from the edge of the area".** Olmo's pass starts at x = 77.7. The box edge is at x = 84.3, so he was about 6.9 m outside the area. Source: `raw/incidents.json` action[4].
   Replace with: `finds Dani Olmo about seven metres outside the area` and `Olmo's pass, from about seven metres outside the area`
4. **Chart 07: alt text "Rodri the deepest Barcelona midfielder" and body "Rodri is the deepest midfielder".** The chart also plots substitute Marc Bernal (M) at averageX 43.9, which is deeper than Rodri's 44.4. Source: `raw/averagePositions.json`.
   - Alt: `Rodri the deepest of Barcelona's starting midfielders`
   - Body: `Rodri is the deepest of the starting midfielders`
   - The chart 07 subtitle should get the same change: `Rodri the deepest starting midfielder`

## ADVISORY
- "Four minutes earlier Erling Haaland headed in" (Rodri's pass). The gap from the goal to the shot is 298 s, so `Nearly five minutes earlier` is closer.
- Alt 12: "Barcelona's 16 shots clustered inside City's box". 13 of the 16 were inside the box (`totalShotsInsideBox` 13). A safer wording is `Barcelona's 16 shots, 13 of them inside City's box`.
- "second best after Maresca's changes" rests on a 0.39 v 0.36 xG margin from 66'. That is accurate but thin.

## UNVERIFIABLE (not in raw)
- "Rodri against the club he left". Raw has no transfer history. It is supported only by review/sweep.md (CBS/Goal).
- The "league phase" label (captions and charts). Raw has round 6, roundName null and a single standings table. It is consistent but inferred.
- Olmo's comment to Goal and Maresca's "too much punishment" comment. Both are paraphrases marked unverified in sweep.md.
- Opinion and interpretive lines (the Lamine role, "Caution as much as ambition", the prescription for Málaga).
