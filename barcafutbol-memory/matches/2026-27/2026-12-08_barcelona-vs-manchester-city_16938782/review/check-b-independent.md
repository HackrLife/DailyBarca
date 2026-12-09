# Check B (independent): Barcelona 2-1 Manchester City, event 16938782

Independent checker (analysis, structure, visuals, copy), 9 Dec 2026. Draft not edited, nothing committed.

## Result: FAIL, 9 open errors (E1-E9) and 3 advisories

## Counts

- **Fresh pull:** run CkfgGX6IU3aKT2qeW, dataset QpcX479lH9HaFx99Z (zen-studio/sofascore-scraper, cap USD 1.00, sections details, statistics, lineups, incidents, shotmap, momentum, bestPlayers).
- **Compared with raw/:**
  - meta: score 2-1, HT 1-0, formations, venue, referee, player of the match 8.0
  - incidents: 3 goals, 8 subs, 2 cards, the 6-action move behind the winner, all coordinates and xG
  - statistics: every key in ALL, 1ST and 2ND (about 150 pairs)
  - lineups: 46 players, every statistics key; deep-equal to raw/lineups.json
  - shotmap: 24 shots; deep-equal
  - momentum; deep-equal
  - bestPlayers; deep-equal
- **Diff result: 0 differences.**
- **Body:** about 2,777 words without alt text and captions (3,001 with alt text). PASS (2,500-3,000).
- **Charts:** 20 (needs 15+). All 20 PNGs were opened.

## 1. Fresh-pull diff: PASS (0 differences)

## 2. Analysis: FAIL (E1, E2, E3, E4, E5)

These checks passed:

- Percentiles state their set (14 Barça outfield players).
- Per-90 states minutes, and Bernal's sample is flagged.
- There are no "first" or record claims.
- No quotation marks are used for quotes.
- Olmo's paraphrase is attributed to Goal.
- Momentum claims for 73'-78' match the data (6 of 6 readings negative, 79' positive).

Momentum runs, for reference:

- City runs of negative readings: 1-6 (6 readings), 13-15, 22-25 (peak -82), 53-55, 66-67, 73-78 (6 readings, peak -35), 86, 88-90.5.
- From 66' the readings split about 13 to 13. Barça were positive at 68-72 and 79-85.
- From 66' the xG was 0.39 (City) to 0.36 (Barça).

## 3. Structure: PASS

- THE MOMENT is not in the last five rows (THE THREE ACTS, THE BAGGAGE, THE UNSUNG, THE CALLBACK, THE QUESTION).
- The opening is a present-tense scene, which differs from Celta's opening (a reader's question).
- The first chart is the goal sequence card.
- Every heading is specific to this match.
- The close returns to the 78th minute.
- Checked from the text, no two consecutive chart intros use the same method.

## 4. Charts: PASS on Dev's rules (credit, "Data: Sofascore" small and dark grey, Sofascore not in any title, subtitle or legend), plus 3 advisories

- Sides and attack direction are consistent:
  - Raphinha on the inside right, Fermín right of centre, Haaland right of centre in City's frame.
  - Goal-mouth placements match the data.
  - On the shot map, City attack left, Barça attack right.
- All 20 charts carry the competition and date subtitle.
- No chart is clipped.

## 5. Copy: FAIL (E6, E7, E8, E9)

These checks passed:

- No "Sofascore" in the text.
- No source line or match link.
- No predictions or betting.
- Accents are correct in the body.

## OPEN ERRORS (exact replacements)

**E1. Headline overreach.** "City's best spell" is not true for the whole match. The first-half runs at 1-6 were as long, and 22-25 was stronger (-82 against -35).

- Old: `Raphinha answers Haaland inside five minutes, at the end of City's best spell`
- New: `Raphinha answers Haaland inside five minutes, at the end of City's best spell of the second half`

**E2. Close overreach.** After 66' the xG was 0.39 to 0.36 and momentum was split, so "second best" is not supported.

- Old: `Barça won a game in which they were second best after Maresca's changes`
- New: `Barça won a game that was level at best after Maresca's changes`

**E3. Line 210 overreach.** After the winner, City took only 0.09 xG (Cherki 88', Khusanov 90+2'), and Barça's momentum readings were positive from 79' to 85'.

- Old: `and the fairest way to describe the result is that Barça survived it rather than managed it.`
- New: `and the fairest way to describe it is that Barça were matched in those minutes, not in control of them.`

**E4. Line 76 overreach.** 0.79 xG does not "agree" on 2-0.

- Old: `What both agree on is that Barça's first half was good enough to be 2-0, and it was 1-0`
- New: `What both agree on is that Barça had much the better of the first half, 0.79 xG to 0.13, and it ended only 1-0`

**E5. Location wrong.** Olmo received at x=77.7, which is about 23 m from goal and about 7 m outside the box. Chart 01 shows him well outside the area.

- Line 28, old: `finds Dani Olmo on the edge of the area`
- Line 28, new: `finds Dani Olmo some 23 metres out`
- Line 38, old: `from the edge of the area to the spot where Raphinha shot`
- Line 38, new: `from 23 metres out to the spot where Raphinha shot`

**E6. Paraphrase not attributed to an outlet** (line 224).

- Old: `Maresca, for his part, felt the defeat was too much punishment for City's effort`
- New: `Maresca told the Spanish agency EFE that the defeat felt like too much punishment for City's effort`

**E7. Missing accent in the H1** (line 19).

- Old: `# Barca beat Manchester City 2-1.`
- New: `# Barça beat Manchester City 2-1.`

**E8. Chart walk-throughs.** Dev's rule is no chart walk-throughs. Make each of these replacements:

- Line 38, old: `Look at the dotted blue line first, because it is the whole goal in one stroke: Olmo's pass, from the edge of the area to the spot where Raphinha shot. Then widen out to the grey arrows on the right touchline. Raphinha's`
- Line 38, new: `The whole goal is in Olmo's pass, from 23 metres out to the spot where Raphinha shot. But the move began wider, on the right touchline, and Raphinha's`
- Line 48, old: `The blue block between Haaland's marker and Raphinha's is the one to look at. It starts at 73' and runs unbroken to 78'`
- Line 48, new: `From Haaland's goal to Raphinha's, City's pressure ran unbroken, 73' to 78'`
- Line 48, old: `and the first maroon bar after it is 79'`
- Line 48, new: `and Barça's next spell of pressure began at 79'`
- Line 56, old: `The rail under the axis tells the rest: Enzo Maresca`
- Line 56, new: `The benches tell the rest: Enzo Maresca`
- Line 64, old: `The maroon line does almost all its climbing before the dashed half-time marker: 0.79 xG to 0.13. After it, the blue line climbs faster than the maroon.`
- Line 64, new: `Barça built almost all of their chance quality before the break: 0.79 xG to 0.13. After it, City built faster.`
- Line 74, old: `Look at the gap on the rail at the bottom of the card. The chance was 0.28 xG`
- Line 74, new: `The chance was 0.28 xG`
- Line 93, old: `Start with Rodri's dot, number 16, because everything Barça did with the ball went through that spot.`
- Line 93, new: `Start with Rodri, because everything Barça did with the ball went through him.`
- Line 115, old: `Those two numbers are the match statistics card in one line.`
- Line 115, new: `Those two numbers are the night in one line.`
- Line 120, old: `Look at the one row where the bars are the same length: shots on target. Twice`
- Line 120, new: `Yet the shots on target were level. Twice`
- Line 123, old: `the reason a set piece was always dangerous is on the top row of the next chart.`
- Line 123, new: `the reason a set piece was always dangerous was in the air.`
- Line 136, old: `Read the bottom panel left to right and the story is the one the xG race told:`
- Line 136, new: `Split by half, the story is the one the xG race told:`
- Line 139, old: `Find the three gold rings first.`
- Line 139, new: `Start with where the three goals came from.`
- Line 144, old: `Then widen out to the scatter on the right. Barça's shots are many and small; the largest non-goal circle is Gordon's at 5', 0.13 xG.`
- Line 144, new: `Then widen out to the rest. Barça's shots were many and small; the best chance they did not score was Gordon's at 5', 0.13 xG.`
- Line 152, old: `The maroon shape reaches the edge on possession, xG, final-third entries, 42 to 30, and pass accuracy, 88.3 per cent to 84.3. The blue reaches it on tackles and duel win rate.`
- Line 152, new: `Barça led on possession, xG, final-third entries, 42 to 30, and pass accuracy, 88.3 per cent to 84.3. City led on tackles and duel win rate.`
- Line 162, old: `Every slice but one is maroon. Raphinha led`
- Line 162, new: `Raphinha led`
- Line 162, old: `The grey slice is pass accuracy, 70 per cent`
- Line 162, new: `The weak spot is pass accuracy, 70 per cent`
- Line 164, old: `A note on the chart: these are percentiles`
- Line 164, new: `A caution: these are percentiles`
- Line 169, old: `and the creators chart says it was not a one-off.`
- Line 169, new: `and Olmo's evening says it was not a one-off.`
- Line 182, old: `Only one player is near the top-right corner, and it is Raphinha, 0.55 xG and 0.31 xA. Olmo is out on his own to the right, a pure creator. Haaland is City's highest dot, 0.36 xG`
- Line 182, new: `Only one player did both, and it is Raphinha, 0.55 xG and 0.31 xA. Olmo was a pure creator. Haaland was City's biggest goal threat, 0.36 xG`
- Line 187, old: `Look at Adeyemi's first two bars, because they are the reason the winner started on the right.`
- Line 187, new: `Adeyemi's carrying is the reason the winner started on the right.`
- Line 192, old: `Widen out and the bottom half of the chart is where he falls behind: Raphinha shot more, Olmo created more.`
- Line 192, new: `Where he falls behind is the end product: Raphinha shot more, Olmo created more.`
- Line 200, old: `Read the matrix by its darkest cells. Rodri's are in the passing and recovery columns, Fermín's in the fighting ones:`
- Line 200, new: `Rodri led the midfield on passing and recoveries, Fermín on the fighting:`
- Line 200, old: `Olmo's darkest cells are pass accuracy and the one that matters most, xA per 90`
- Line 200, new: `Olmo led on the one that matters most, xA per 90`
- Line 200, old: `Fermín's row also carries the cost of his evening:`
- Line 200, new: `Fermín's evening also had a cost:`
- Line 210, old: `Semenyo's gold bar is the longest of any substitute:`
- Line 210, new: `Semenyo did the most of any substitute:`

**E9. Line 152 is imprecise.** The score was level only from 73'. Barça had the momentum at 68'-72'.

- Old: `and in the minutes between 66' and 78', that was enough to make it level.`
- New: `and with a set piece at 73', that was enough to make it level.`

## Advisories (not blocking)

- **A1. Chart 07:** the Ndiaye and Nunes labels sit above and below marker 7, so a reader could read 7 as Nunes. Put each label under its own marker.
- **A2. Chart 20:** the title repeats the subtitle's "Barcelona 2-1 Manchester City", and the title uses an en dash (2–1) where the subtitle uses a hyphen (2-1). Use one form.
- **A3. Line 88:** "is going to concede from a dead ball sooner or later" generalises from one match. Suggested replacement: `is always at risk from a dead ball`.
- **Press paraphrases (lines 224):** both the Olmo and the Maresca items are unverified snippets (sweep.md items 19 and 10). They are acceptable as attributed paraphrase, but confirm them at source before publishing.
