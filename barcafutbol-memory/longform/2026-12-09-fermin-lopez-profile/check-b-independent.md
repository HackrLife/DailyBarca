# Check B (independent): analysis, visuals, copy rules. Fermín López profile
Checker B, independent agent, 8 Dec 2026 (UTC). Article not edited, nothing committed.

## What was checked
- **Fresh pull:** zen-studio/sofascore-scraper, run CJ3umBhycwYReS3UV, dataset jkmRFJmmSrjb4WMYb (playerIds [1153270], seasonStatistics + seasonRatings + careerStatistics, maxTotalChargeUsd 1.0). Compared with raw/season-career-ratings.json: 30 LaLiga 26/27 season fields, 13 per-match ratings (by eventId), 23 career entries x 10 key fields (matched by season id + team id).
- **Analysis:** about 60 claims recomputed from raw files (season totals, per-90, G-xG/A-xA, conversion, four-season series, nine-player ranks for every pizza/cost/scatter claim, Olmo comparison, home/away, attributes, Alavés incidents incl. flanks and xG, City incidents from matches/…16938782/data.json, fixture dates from timestamps).
- **Charts:** all 12 PNGs opened. Checked orientation, labels, scales, subtitles, clipping, credit line and attribution.
- **Copy:** final.md, fermin-lopez-profile.html and fermin-lopez-profile.md grepped for Sofascore, accents, walk-throughs, quotes and attributions. 8 headings, 12 captions and 12 alt texts read.

## Fresh-pull diff
- LaLiga 26/27 matches exactly: 13 apps (11 starts), 934 min, 8 G, 6 A, xG 4.6151, xA 2.5621, rating 7.60, 30 shots, 16 on target, 26.7% conversion, 4 yellows, 1 red, plus every other field the article uses. All 13 per-match ratings match.
- All 22 other career entries match on key fields. Only userCount values changed.
- **One change:** Champions League 26/27 now includes City. It reads 6 apps (4 starts), 408 min, 2 G, 2 A, avg 7.10 (raw: 5 apps, 324, 1, 2, 7.06). The new figures back up the prose: 84 minutes, a 7.3 rating (42.6 - 35.3) and a header goal (headedGoals 1 to 2). The article labels its CL line "all before City", so this is not an error. Optional: add that all-competitions totals become 10 G / 8 A in 1,342 min once City is counted.

## PASS
- Every season number, per-90, rank and percentile I recomputed matches. The nine-player set and the 450-minute threshold are stated. Gavi (261) and de Jong (298) are correctly excluded.
- "Running hot" is justified: 8 G against 4.62 xG, +3.38, and conversion of 26.7% against 8.8%. The small samples (Olmo 525 min, long balls 4/12) are flagged.
- All comparisons are like for like: LaLiga 26/27 per 90 throughout.
- Fixture dates and home/away are correct (Elche 23 Aug was his first game; Atlético 8 Nov; Villarreal 22 Nov; Celta 5 Dec). All the Alavés facts are correct: 8' left side of the box, 23' right channel with xG 0.053, 41' interception at x=54, the 45+1 pass to Cancelo, Mariano 84'. City facts are correct: 34' header, Haaland 73', Raphinha 78' assisted by Olmo, Olmo started.
- Charts: correct sides and attack direction on 02 (up, right = right) and 08 (left to right, low y = bottom = right flank). No clipping or overlaps. Right season and competition in every subtitle.
- All 12 charts carry "Dev Das · BarcaFutbol · @HackrLife". None has "HackrLife Media LLC" or "StatsDex". "Data: Sofascore" is small and dark grey at bottom left on all 12. Sofascore is never in a title, subtitle or legend.
- "Sofascore" does not appear in final.md, the html or the .md. There are no quotation marks in the text. Body accents are correct (Fermín, Barça Universal, Atlético, Alavés, João, Ràdio, Díaz). No record or "first" claims.

## FAIL: OPEN ERRORS with exact fixes
1. **Accent (headline and metadata).** final.md line 1 and the .md `title` both read "Barca's No. 7". The .md `meta_description` reads "Barca's No. 7 in numbers". Change all three to **"Barça's No. 7"**.
2. **Overreach on xG+xA.** "That is a real improvement — he is getting into better places — but it is a step, not a leap." In fact 24/25 was 0.71, higher than this season's 0.69, and chart 04 shows it. Replace with: **"That is a recovery rather than a breakthrough: back to roughly his 24/25 level of 0.71 after last season's dip. A step, not a leap."** In What Next, change "up from 0.57 last season" to **"up from 0.57 last season and close to his 24/25 level"**.
3. **Overreach on pressing rank.** "And he is second for possession won in the attacking third, at 0.87 per 90, behind only Lamine." Olmo, Adeyemi and Pedri are all on 0.86, and the figure rests on 9 regains. Append: **"— though Olmo, Adeyemi and Pedri are all on 0.86, so it is a near tie built on nine regains."**
4. **Wrong link between the Alavés steal and the pressing metric.** "That is the pressing number from the pizza, turned directly into a goal." The interception was at x=54, just past halfway, so it is in the middle third. It does not count toward possession won in the attacking third. The sentence also points at the chart. Replace with: **"That is the hunger to win the ball back, turned directly into a goal."**
5. **Chart walk-throughs (house rule).** Replace each of these:
   - "Start with the brightest patch: it sits in the right half-space…" → **"His busiest zone is the right half-space, just inside the opposition half, bleeding towards the edge of the box."**
   - "Start with what he produced: from 0.50…" → **"His output has gone from 0.50…"**
   - "Then look at what the chances were worth." → **"The chances tell a calmer story."**
   - "Three red slices stand out, and one of them…" → **"Three numbers put him near the top of the dressing room, and one of them…"**
   - "The blue slices are honest about the rest." → **"The rest is more ordinary."** The original is also wrong: shots and final-third passes are grey slices, not blue.
   - "Follow the colours in minute order." → delete.
   - "Raphinha sits at the top… far to the right… sit low… lives in the middle of the map" → **"Raphinha is the finisher, on 1.24 xG per 90. Lamine and Olmo are the creators, on 0.44 and 0.43 xA per 90. Pedri and Rodri create little of either, as controllers should. Fermín is in between: 0.44 xG and 0.25 xA per 90…"**
   - Caption 04: "Green is what he produced; grey is what the chances were worth." → **"Per 90, LaLiga only: what he produced against what his chances were worth."**
   - Caption 06: "The comparison set and the formula are printed beneath the wheel." → **"Set: Lamine, Raphinha, Pedri, Gordon, Rodri, Adeyemi, Olmo, Bernal."**
   - "Start with the comforting part." (third "Start with" in the piece) → **"The comforting part comes first."**
6. **Paraphrases without a named source.** These are sweep items that were never verified, so each needs a named outlet:
   - "as was widely reported in Spain" → **"as SI and Comuniate reported"**
   - "that the club's appeal did not overturn" → **"which stood after the Competition Committee rejected the club's appeal, according to those reports"** (sweep X1 shows the reports conflict)
   - "Flick, as reported afterwards," → name the outlet, or cut the sentence
   - "The Spanish press has swung back and forth on it all autumn — Olmo restored in September, Fermín back in front by October —" → **"Fichajes.net had Olmo back in the side in September; El Gol Digital had Fermín in front by October —"**
   - "when Flick said he was convinced Fermín would stay" → **"when Flick said, as Grada3 reported, that he was convinced Fermín would stay"**
7. **Stock headings.** Drop the template prefixes:
   - "Role and Positions: …" → "A No. 10 Who Lives on Lamine's Side"
   - "The Season in Numbers: …" → "Club and Country, and Four LaLiga Seasons"
   - "What Makes Him Elite: Fermín Against Barcelona's Own Attack" → **"Fermín Against Barcelona's Own Attack"**. "Elite" overclaims: the section ranks him 3rd to 6th of nine on most measures.
   - "The Best Game: …" → "Barcelona 6-1 Alavés: The Half That Explains Him"
   - "The Honest Audit: …" → "Hot Finishing, Lost Balls and a Red Card"
   - "How He Fits: …" → "Lamine's Partner, Raphinha's Supplier, Olmo's Rival"
   - "What Next: The City Test, the Olmo Question and a Contract to 2031" → **"The Finishing, the Olmo Question and a Contract to 2031"**. The section never discusses a City test.
8. **Unsupported guess.** "these percentiles would look different, and very probably kinder." There is no league-wide data behind this. Cut **", and very probably kinder"**.
9. **Chart 12 title.** "WHERE HE SITS AMONG THE ATTACKERS" does not fit a set that includes Pedri, Rodri and Bernal. Change to **"WHERE HE SITS IN BARÇA'S ATTACK AND MIDFIELD"**. The points for Raphinha (yellow), Lamine (blue) and Pedri (crimson) are coloured but there is no key. Make them grey, or add a key.
10. **Chart 07 scale.** Bars are normalised per row, but there is no axis or note to say so. Add the line chart 09 uses: **"Bar length normalised to the higher value in each row"**.
11. **Caption 08 exposes an internal ID.** Delete **" (event 16421091)"** from the caption in final.md and the html.

## Advisory (not blocking)
- Home "more productive on the road" rests on 8 against 6 G+A in 467 minutes each. It is fine as worded, and it is not called a trend.
- "It is a composite score, built on the same event data" is an unsourced description of how the attribute scores are built. It is acceptable as a hedge.
