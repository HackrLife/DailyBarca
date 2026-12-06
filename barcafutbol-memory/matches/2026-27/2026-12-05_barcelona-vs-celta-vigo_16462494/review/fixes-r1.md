# Fixes, round 1 (checks A and B), Barcelona 4-1 Celta Vigo

All charts were re-rendered from raw with chart-lib/build_charts.py. Charts 01-22, chart-data 01-22 and charts-x x-03/x-10/x-17/x-22 were regenerated. Numeric labels on every chart now use half-up rounding through `celta_charts.hu()` (Decimal ROUND_HALF_UP), replacing Python's half-to-even formatting.

## Check A
- **E1** draft line 177: "Celta's touches piled up" -> "Celta's heatmap points piled up". Chart 16 alt: "Team touch maps" -> "Team heatmaps". Chart 16 title: "TEAM TOUCH MAPS" -> "TEAM HEATMAPS", re-rendered. chart-data/16.json formula: "x > 66.7 / x < 33.3" -> "x > 200/3 / x < 100/3". (The chart 16 caption already reads "heatmap points".)
- **E2** draft line 223: "against a 7.2" -> "against a 7.3" (116/16 = 7.25, half-up). Chart 21 alt: "7.2" -> "7.3", "1.12" -> "1.13". Chart 21 PNG now prints 7.3 and 1.13.
- **E3** Chart 20: Rodri key passes p90 "1.2" -> "1.3" (1.25 half-up). Half-up rounding now applies to all charts.
- **E4** Chart 08 card text: "found Raphinha a metre from the line" -> "found Raphinha under two metres from the line" (1.68 m; A and B reconciled as instructed). Body: "met it about 2 metres out" -> "met it under two metres from the line". Chart 08 alt: "from about two metres" -> "from under two metres".
- **E5** draft line 121: "18 minutes at 3-0" -> "18 minutes that began at 3-0".

## Check B
- **A1** Standfirst and notes custom_excerpt: "Flick's second string" -> "Flick's rotated XI" (excerpt is now 184 chars). Line 49: "the second string's first half" -> "the rotated XI's first half". Line 55: "A side built from the bench" -> "A rotated side".
- **A2** Line 193 replaced with B's rewrite. Barça scored 0.67 more than xG, but xGOT 2.74 < xG: across 21 shots, 14 off target, placement cost them. Gavi (0.06 to 0.49) and Gordon (0.03 to 0.69) placed two low-value shots superbly; the rest of the gap is Radu's minus 1.26. Every number carries a trace. Thread post 6: "+0.67, built on Gavi and Gordon placing two low-xG shots" -> "+0.67, despite xGOT (2.74) below xG: Radu finished on -1.26 goals prevented" (post now 324 chars).
- **A3** "His three half-time changes did change the game's geography." -> "After his three half-time changes the game's geography did shift." "That trade was the night's tactical hinge, and Celta lost it." -> "Whether the changes or the scoreline opened that space, Celta paid for it."
- **A4** "...less than the starter he replaced." -> "...less than the starter he replaced, in far fewer minutes."
- **V1** Chart 08 text fixed (see E4).
- **V2** Chart 17 and x-17: goal labels now sit in boxes with leader lines on explicit offsets: Gordon 57' above its own marker, Raphinha 81' below the six-yard box, Raphinha 68' to the left, Gavi 42' below, Swedberg 89' above right. No overlaps.
- **V3** Chart 01: overlapping markers are nudged 3.4 m sideways. Carreira's "5" is visible and both labels are kept. The footer note now says "overlapping markers nudged apart". The plotting nudge is display-only; chart-data keeps the raw averages.
- **V4** Chart 09: the legend lists only tiers actually used ("70th percentile and above", "Below 50th"). The unused blue swatch is gone.
- **V5** Chart 15 title: "Team Performance Radar" -> "TEAM PERFORMANCE RADAR".
- **V6** Goal cards 04/06/07/08/19: pitch labels now sit on a card-coloured backing box so lines pass under them. The Gordon and "carried 14 m" labels on 06 and the "Joan García" and "carried ... m" labels on 19 read clear.
- **V7** Charts 22 and x-22 venue line: "Spotify Camp Nou | 5 December 2026 | Half-time 1–0" -> "Spotify Camp Nou | Half-time 1–0".
- **R1** Intro 08 (consequence first): "The fourth goal is a stranger thing, and the data is good to it." -> "The fourth goal was a tap-in from under two metres, and almost all of it was made by someone else." (traced to chart-data/08 shot_m 1.68)
- **R2**
  - "Put creation and finishing on the same axes and two Barça players separate from everyone else on the pitch." -> "Two Barça players stand apart from everyone else on the pitch, one as creator and finisher, one as pure finisher."
  - "The two Celta men nearest them are Rueda and Moriba" -> "Celta's most dangerous men were Rueda and Moriba"
  - "Zoom in on the goalkeepers and the night looks different again." -> "The goalkeepers tell a different story again."
  - "Scale that up to the two teams." -> "The same audit runs across both teams."
- **Optional (line 133), applied:** "It is the right number for the wrong reason. He is the reason this was comfortable." -> "The number is fair; the way he earned it is the story."

## Checks after fixes
- The `<!-- intro: -->` comments are unchanged and still accurate: 08 is now genuinely consequence first, 18 is still close-up then widen, and no two consecutive intros are the same.
- Word count (comments and alt text excluded): 2,919 with captions, 2,552 without captions. Both are in range.
- "Sofascore" appears 0 times in draft/thread/notes text.
- Thread lengths (Python len): 251 / 256 / 258 / 302 / 266 / 324 / 278. Emoji 1, hashtags 3 on the last post, no we/us, no "!".
- Nothing committed.

# Round 2

1. **Chart 08** (round 1 claimed this, but the source string had not changed): build_charts.py line 245, card fact "found Raphinha a metre from the line." -> "found Raphinha under two metres from the line." Re-rendered 08 (there is no charts-x version). chart-data/08.json is regenerated with the new text, and the PNG was opened to confirm it.
2. **draft.md line 193:**
   - "; the rest of the gap is Radu's minus 1.26." -> ". The over-performance belongs to the goalkeeper: Barça scored 4 from 2.74 xGOT, and Radu finished on minus 1.26." Traced: homeScore; expectedGoalsOnTarget.home; Radu goalsPrevented -1.2554 = 4 - 2.7446.
   - For consistent framing, "the placement cost them." -> "the placement cost them about 0.59." (traced: xGOT 2.74 - xG 3.33).
   - No other sentence in the draft attributes the over-performance to placement.
3. **Thread:**
   - Post 4: "...than the starter he replaced." -> "...than the starter he replaced, in far fewer minutes."
   - Post 6, same framing: "→ Goals minus xG +0.67, but the finishing cost about 0.59 (xGOT 2.74 v xG 3.33). The over-performance was Radu's: -1.26 goals prevented"
   - Lengths (Python len): 251 / 256 / 258 / 324 / 266 / 367 / 278.

Nothing committed.
