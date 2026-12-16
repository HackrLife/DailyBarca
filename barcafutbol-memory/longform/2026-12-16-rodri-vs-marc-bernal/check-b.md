# Check B: analysis, visuals, style. Rodri vs Marc Bernal (2026-12-16)

Checker B, independent of the writer and Checker A. Nothing was edited apart from this file.

## What was checked

- Read in full: `rodri-vs-marc-bernal.md` (frontmatter and body), `draft.md` (with src/quote comments), `rodri-vs-marc-bernal.html`, `writer-notes.md`, all 12 `chart-data/*.json`, the relevant parts of `scrape-log.md` and `sweep.md` (quote cautions, lineup notes, gaps), and the `barca_midfield_context_laliga_2627` and `players.*.identity` blocks of `data.json`.
- Opened all 12 PNGs in `charts/`, and sampled pixels for the background and the "Data: Sofascore" colour.
- Recomputed from chart-data: league and UCL minutes for both players (927/338, 570/169), starts and sub counts, bench share of minutes (309/739 = 41.8%, 116/1265 = 9.2%), minutes per appearance, overlap estimates (20+24+10+17+45+20 = 136), the 8 minute-swaps, team results in starts, rating ranges, means and 7.5+ counts, Bernal's start and bench rating means (7.06, 6.62), season totals behind chart footnotes (tackles 28 v 21, recoveries 67 v 31, key passes 14 v 9, big chances 3 v 1, aerials 11/14 v 9/15), possession lost per 100 touches (73/1282, 56/529), and the six-player squad set ranks.
- Mechanical: grep for Sofascore, em and en dashes, "the chart", "look at", "far right", "tells you", banned handles and list markers; word count; accents; meta lengths; MD/HTML paragraph parity.

### Item counts

| Item | Count | Result |
|---|---|---|
| Body paragraphs (MD and HTML) | 45 | Parity passes; 2,680 words (target 2,500-3,000) |
| h2 headings | 14 | writer-notes says 13 (notes wrong) |
| Charts embedded / PNGs / chart-data files | 12 / 12 / 12 | 10+ met |
| Quotes | 8 | All credited; 1 translation not marked, 1 overstated framing (below) |
| Numeric claims recomputed | ~95 | All arithmetic matches the data; the errors are in interpretation |
| Em dashes / en dashes | 0 / 0 | Pass |
| "Sofascore" in body, headings, captions, standfirst, alt, meta | 0 | Pass (draft.md comments only, stripped on export) |
| Banned handles (@DKostanjsak, @NealGardner_, @RobyPoto) | 0 | Pass |
| Bullet or numbered lists in body | 0 | Pass |
| "tells you" / "the chart shows" / "look at" / "far right" | 0 | Pass, but see S1 ("the last two rows") |
| Accents (Barça 23, Fermín 3, Málaga 5, Alavés 3, Atlético 4) | no unaccented forms | Pass ("Barca Blaugranes" is the outlet's real name) |
| meta_title | 49 chars | Pass (60 or fewer) |
| meta_description | 148 chars | Pass (155 or fewer) |
| Credit line "Dev Das · BarcaFutbol · @HackrLife" | 12/12 charts | Pass; no "HackrLife Media LLC", no "StatsDex" |
| "Data: Sofascore" small, bottom left, #3a3a3a (sampled RGB 58,58,58) | 12/12 | Pass; never in a title, subtitle or legend |
| Solid background #0d1117 (sampled 13,17,23) | 12/12 | Pass |
| Colours: Rodri #a50044, Bernal #e8b000 | 12/12 | Pass, consistent |

## Errors: analysis (A)

**A1. "Neither does" is contradicted by its own chart (MD line 40, chart 02).** The setup (line 35) asks whether either man leads "on both sides of the ball". Chart 02 shows Rodri ahead on interceptions (1.26 v 0.79) and recoveries (6.50 v 4.89), both defensive, as well as on every passing measure. Rodri does lead on both sides. The sentence then lists his passing and ball-security leads and leaves out his two defensive leads.
Fix: "Rodri does, on more axes than not: every measure of passing volume, the ratio of touches to lost balls, and interceptions and recoveries too. Bernal leads on tackles, duels won and aerials won, and, a small surprise, on key passes." Or reword the question at line 35 so that "Neither" is true.

**A2. "Survives all three warnings ... in the squad ranking" (MD line 152).** In the six-player set, Bernal ranks 2nd of 6 for fewest possessions lost per 90 (percentile 80, chart 08; only Rodri loses fewer: Pedri 11.03, Olmo 11.71, Eric 9.21, Fermín 13.88). The squad ranking puts Bernal as the second most secure midfielder, so it weakens the claim rather than supporting it. The per-90 gap (7.09 v 8.84) is also modest. The gap is large only per touch.
Fix: "It holds per touch and in opposition-half passing. Per 90 it is smaller, and within the squad set Bernal still loses the ball less often than four of the other five." Keep "the one to watch".

**A3. The standfirst says "loses it far less" per 90 (frontmatter subtitle and draft line 3).** The sentence opens "Per 90 minutes", but the per-90 gap is 7.09 v 8.84 (about 20%). "Far less" holds only per 100 touches (5.69 v 10.59).
Fix: "...Rodri moves the ball far more often and, per touch, loses it about half as often; Bernal tackles more and wins more duels."

**A4. The swaps are stated as fact when they are inferred from minutes (MD lines 12 and 122).** "In eight, their minutes add up to 90: one replaced the other." Only Málaga is confirmed by match events. Villa is supported by the Barça Universal report. The scrape-log says only "consistent with a straight swap" (some sum to 90 or 91). Line 12, "did what he has done all season ... Rodri came off. Marc Bernal went on", also overstates it. Of the 8 minute-swaps, only 5 are Rodri-off/Bernal-on (Valencia, Racing, Getafe, Villa, Málaga). In the other 3 (Athletic, Rayo, PSG) Bernal started and Rodri came on.
Fix (line 122): "In eight, their minutes add up to 90, which fits one replacing the other; Málaga is confirmed by the match events..." Fix (line 12): "did what he has done several times this season".

**A5. "Bernal's Year of Growth" (h2, MD line 131) overclaims.** The section itself says his interceptions and pass accuracy fell and that he has not "yet [become] more influential on the ball". The aerial rise (48.4% to 60.0%) rests on 15 duels this season (and about 31 last season) but is reported as growth without the sample caveat the article applies elsewhere (line 78).
Fix: heading "Bernal's Year On, and Rodri's Change of League". Add "on 15 aerial duels" after "48.4% to 60.0%" at line 138.

**A6. "On these numbers it is worth trying again" (MD line 160).** No number in the piece measures how the pair performed together. The 45 minutes against Alavés have no stats at all. This is a recommendation the data does not support.
Fix: "The numbers suggest the two skill sets complement each other, so it is worth trying again..." or drop "On these numbers".

**A7. "The double pivot exists only as a closing device" (MD line 127).** Barça used 4-2-3-1 in 6 of 23 matches (scrape-log), and MD reports Rodri and Gavi formed the double pivot against Celta. As written, the line reads as a claim about Barça's double pivot in general.
Fix: "The Rodri-Bernal double pivot exists only as a closing device."

**A8. Key-pass parity is presented as a finding on 9 key passes (MD lines 40, 58, 158).** Bernal has 9 league key passes, Rodri 14 (chart 04 footnote). The text calls the parity "a small surprise" and repeats "his key-pass rate matches Rodri's" in the verdict without the small-sample caveat it gives the long balls and aerials.
Fix: add "on nine key passes" at line 58, or add key passes to the sample list at line 146.

**A9. "Bernal drifts right and deeper" (chart 09 caption, MD line 107) is half right.** Bernal does have more own-half touches (48.2% v 43.1%) and more own-third touches (21.2 v 19.3), but he also has more final-third touches (17.7 v 15.4). "Deeper" ignores the second figure.
Fix caption: "Rodri stays central; Bernal drifts right and spreads more evenly by depth."

**A10. Heatmap labelled "touch locations" but the weights exceed touches (chart 09, MD lines 104-109).** Heatmap weight is 1,392 for Rodri against 1,282 league touches, and 623 for Bernal against 529. The heatmap counts more events than touches, so "every point where the ball was played" and "touch weight" are not exact. The lane convention (low y = Barça's right) is inherited from the Fermín profile and has not been re-verified here (writer-notes says so too). All the lane claims depend on it.
Fix: say "on-ball action locations" (or "heatmap locations") in the text, caption, alt text and chart subtitle, and re-verify the lane orientation against one known match before publishing.

**A11. Game-state claims are asserted, not measured (MD lines 113, 148).** "He enters at 60 minutes with the game decided", "skewed towards matches already won" and "a substitute protecting a three-goal lead". The data has no scoreline at the moment of each substitution. Only Málaga (3-0 at half-time) is shown. The warning section partly owns this ("None of the numbers above can correct for it"), but line 148 states the skew as fact.
Fix: "Bernal's minutes are likely skewed towards matches already won: Barça won all 11 games he came on in (chart 01)." Drop "three-goal lead" unless the scorelines at each substitution are checked, or soften to "tend to come".

**A12. "When Rodri signed, Flick singled out one quality" (MD line 73).** sweep.md Q2 shows Flick (in the club's Spanish version) praised several things: "una gran oportunidad", "un jugador fantástico", "elevará el nivel de todos los jugadores". Aerial duels was not the one quality he singled out. Sweep also flags this quote: "Find the club-media original before quoting."
Fix: "When Rodri signed, one of the qualities Flick named was..." and re-find the fcbarcelona.com original, or keep "as reported by" and accept the risk.

**A13. "The rating rewards passing volume" (MD line 100) is unsourced in the text.** The scrape-log's rating breakdown (pass component 0.34 v 0.11) supports it, but the reader never sees that.
Fix: "The rating's passing component is where most of the gap sits (0.34 against 0.11 of the season score), which suits Rodri's job..." Or soften to "The rating leans on on-ball actions".

**A14. "Rare events in 570 minutes prove little" (MD line 91).** Rodri's errors come from 927 minutes. The sentence frames the sample by Bernal's minutes only.
Fix: "Three errors in 927 minutes, none in 570, prove little, but the record is the record."

**A15. Small-sample tackle success (MD lines 67, 156).** 64.3% v 52.4% comes from 28 v 21 tackles. It is repeated in the verdict ("more of his tackles") without a caveat. This is minor but inconsistent with the caveats given for aerials.
Fix: add "(28 and 21 tackles)" at line 67.

**A16. "Lost most of November to a hamstring" (MD line 162).** He missed 3 matches (8, 22, 25 Nov) and was out from 3 to 29 Nov, so the wording is defensible. The club statement says "una pequeña lesión", and calling it a hamstring is the article's own gloss of "bíceps femoral" (correct anatomically). No change needed. Listed for Checker A.

## Errors: charts (C)

**C1. Chart 04 (`04-progression.png`) caption is wrong.** The caption reads "Bernal matches him only on key passes". The chart shows Bernal far ahead on successful dribbles (1.11 v 0.29 per 90). The prose never mentions dribbles either.
Fix caption: "Rodri moves the ball forward twice as often; Bernal leads only on key passes and dribbles." Optionally add a clause on dribbles in the line 58 paragraph.

**C2. Chart 10 (`10-form.png`) hides two Rodri points and draws lines across absences.** (a) At Athletic 27 Aug (both 6.8) and PSG 20 Oct (both 6.7), Bernal's gold marker is drawn on top of Rodri's hollow marker, so 2 of Rodri's 19 points cannot be seen. (b) The footnote says "Gaps: not in the matchday squad or an unused substitute", but both lines run straight through the gaps (Rodri Villa to Deportivo across 3 absences, Bernal Villarreal to City across 4, Bernal Galatasaray to PSG across Betis). This implies continuity that did not happen. (c) The gold dashed average line runs through the "LaLiga avg 6.85" label, and the crimson line through "LaLiga avg 7.66".
Fix: offset overlapping markers by a few pixels or draw Rodri on top with a larger hollow ring, break the lines (NaN) at missing matches, and give the average labels a background box or place them above the lines.

**C3. Chart 11 (`11-swaps-overlaps.png`): segment order implies the wrong sequence.** Every bar is drawn Rodri-first (crimson from 0), then together, then Bernal. In Athletic, Rayo and PSG, Bernal started and Rodri came on, so the bars read as if Rodri played the opening minutes. The x-axis also runs to about 135 with nothing past 90, which wastes a third of the width.
Fix: order the segments by who started (Bernal-first for Athletic, Rayo, PSG), or relabel the axis "minutes, not in match order". Set xlim to 0-95 and move the legend outside the data area.

**C4. Chart 08 (`08-squad-pizzas.png`): no percentile values shown, and 0-percentile slices are invisible.** Radius encodes the squad percentile but the labels print raw per-90 values, so the reader cannot read a rank. Bernal's 0-percentile slices (final-third passes, long balls) draw nothing and look like missing data. The axis label "Intercep- tions" has a stray hyphen break. Some wedge lengths look short against their percentiles (Rodri xA 40, Bernal key passes 40 appear nearer 25-30%), which may be a scale that starts at the inner hole. I could not verify this at pixel level.
Fix: add the percentile (e.g. "100 · 106.9") or a ring scale at 20/40/60/80, draw a thin minimum stub for 0, and check that the radius is linear from the hole edge.

**C5. Chart 07 (`07-ball-security.png`) subtitle says "per 90" for every row, but one row is per 100 touches and two are season totals.** The footnote covers the totals only. The chart also shows Bernal ahead on "Dispossessed per 90" (0.16 v 0.19), which the subtitle "lower is better on every row" makes a Bernal win, and the prose never mentions it.
Fix subtitle: "LaLiga 2026/27 to 12 Dec · Rodri 927 min, Bernal 570 min · units in each row label". Optionally acknowledge the dispossession row in the audit paragraph (line 91).

**C6. Chart 09 (`09-touch-maps.png`) subtitle "every LaLiga minute".** See A10: the source is the heatmap feed, whose weights exceed league touches, and lastMatches lists include matches where the player was an unused sub (scrape-log gap 6). Match counts (14, 12) do equal league appearances, which is reassuring.
Fix: "Season heatmap locations, LaLiga" instead of "touch locations, every LaLiga minute".

**C7. Chart 12 (`12-year-on-year.png`): overlapping dots and missing samples.** Bernal's grey and gold dots overlap on accurate passes and pass accuracy, and Rodri's on recoveries and aerial %, so the grey marker is hidden. Bernal's aerial % row (48.4 to 60.0) gives no duel counts.
Fix: draw a minimum-length offset, or show the delta as text when |delta| is small. Add "(31 v 15 aerial duels)" to the footnote if the counts are confirmed.

**C8. Chart 01 (`01-never-together.png`) prints "0" in unused-substitute cells but "out" in not-in-squad cells.** "0" reads like minutes, and chart-data holds null for these cells.
Fix: print "bench" (or a dash) in unused-sub cells.

**C9. Chart 02 (`02-phase-polars.png`), minor.** Bernal's key-pass marker sits close to the "Key passes 1.42" label (lower right). It is not clipped. No other issues: correct player, colour, minutes and season in the subtitle, and the dashed other-player outline is legible.

**C10. Charts 03, 05 and 06 have no errors found.** Right players, colours, season and minutes in the subtitle, footnote totals recomputed and correct, and no clipping. One note: per-row bar scaling (shown in each footnote) makes percentage rows such as 95.0 v 90.0 look nearly equal. This is acceptable because it is disclosed.

**C11. Article captions for charts 11 and 12 do not include the season and cut-off.** Every other caption carries "LaLiga 2026/27 to 12 Dec" or equivalent.
Fix: add "LaLiga and Champions League 2026/27 to 12 Dec" to the chart 11 caption and "LaLiga 2025/26 and 2026/27 to 12 Dec; Rodri 2025/26 is Premier League" to chart 12.

## Errors: house style (S)

**S1. Walking through a chart (MD line 80).** "The costs show in the last two rows." This refers to the chart's rows.
Fix: "The costs come in what follows a missed challenge."

**S2. Consecutive charts introduced the same way.** Charts 05 and 06 are both introduced by a quote (Kannan, then Flick) followed by a one-line twist ("with a qualification: Bernal does more...", "At Barça, the more frequent aerial winner is Bernal"). Charts 08 and 09 are both introduced by a methodology note ("It is a Barça squad set, not a league percentile...", "These are touch locations across the season..."), not by a point the chart proves.
Fix (08): move the method sentence after the chart and end the intro on a claim, e.g. "Inside the squad, the split is starker: Rodri tops six measures, Bernal two." Fix (09): open with the finding, e.g. "Rodri lives in the central lane; Bernal leans to the right," and put the method note after the chart.

**S3. Charts introduced by a question or a caveat instead of a point just made.** Chart 02 is introduced by a question (line 35, and the answer A1 is wrong). Chart 12 is introduced by a caveat about leagues (line 133).
Fix (02): state the point before the chart: "Before the detail, the outline: Rodri's shape fills the passing half, Bernal's reaches the edge on the contact measures." Fix (12): "Bernal's change is the like-for-like one, and it is mostly defensive; Rodri's crosses leagues and teams..."

**S4. Metrics used in prose without a definition at first use.** Long balls (line 49; give the length threshold or say "passes played long, usually to switch play"), interceptions (line 67), errors leading to a shot or goal (line 91), aerial duels (line 78), dribbled past (line 80), touches (line 44). Per 90, key passes, xA, recoveries, defensive contributions, duels, possession lost and rating are all defined.
Fix: add short appositives, e.g. "interceptions, passes cut out before they reach their target", "errors leading to a shot, a mistake that directly gives the opponent a shot".

**S5. Translation not marked on the Q4 quote (MD line 29).** "Bernal has played very well whenever he's been on the pitch" is an English translation relayed from SPORT (sweep: "FETCHED, English translation"). It is credited "as reported by Barça Universal, citing SPORT", but the translation is not flagged, unlike the Sports Mole quote ("as reported in English by"). The Barca Blaugranes quote (same line) may also be translated. Not verifiable from sweep.
Fix: "...as reported in English by Barça Universal, citing SPORT." Check Blaugranes the same way.

**S6. Section headings with stock-label prefixes.** "Build-Up:", "Defending:", "Duels and Aerials:", "Ball Security:", "Form:", "Swaps and Overlaps:" are stock labels before a specific clause. "What These Numbers Cannot Settle" is close to stock.
Fix: drop the prefixes, e.g. "Rodri Completes 44 More Passes Per 90", "Bernal Goes to Ground, Rodri Gets There First", "Five Losses Per 100 Touches Against Ten", "Nine Ratings of 7.5 or Better Against One", "136 Minutes Together in Four Months", "Small Samples, Easy Games and Safe Passes".

**S7. Grammar and clarity.**
- Line 49, "The gap is in range.": ambiguous (reads as "within an acceptable range"). Fix: "The gap is in distance."
- Line 67, "Rodri makes 1.26 interceptions to Bernal's 0.79, and add the two together and they are almost level": double "and" and a broken construction. Fix: "...to Bernal's 0.79; add tackles and interceptions together and they are almost level..."
- Line 78, "Bernal wins 2.0 more per 90": gives no base figures. Fix: "Bernal wins 6.95 duels per 90 to Rodri's 4.95 and loses 4.89 to Rodri's 2.14."
- Line 118, "he scored 7.1 at Atlético and 6.7 against Villarreal": "scored" reads as goals. Fix: "he was rated 7.1...".
- Line 140, "Rodri's passes jumped from 86.7 to 106.9": these are accurate passes. Fix: "Rodri's accurate passes per 90 jumped...".
- Line 49, "As a first receiver, the teenager is nearly as safe": own-half pass accuracy measures distribution, not receiving. Fix: "As the first passer out of the back...".

**S8. writer-notes.md says "13 h2 sections"; there are 14.** Fix the note.

## Passes (checked, no error)

- Sofascore is never named in the article text, captions, alt text, standfirst or meta. It appears only as the small dark-grey chart footer.
- No em or en dashes, no lists, no "tells you", no banned handles.
- Comparisons are like for like: the per-90 tables are LaLiga 2026/27 only, minutes are stated in the prose (line 33) and in every chart subtitle, UCL is kept separate (line 146), and the Premier League to LaLiga change is flagged in the prose (lines 133, 140) and on chart 12.
- The squad "percentiles" are called a six-player Barça set everywhere (line 95, caption, chart subtitle "not a league ranking"), and the set membership and 20-point step are stated. The set matches data.json (De Jong 298, Gavi 277 and Fariñas 145 minutes correctly excluded).
- Minutes together are labelled as estimates in the heading, prose, caption, legend and footnote, with the three confirmed matches marked.
- No record or "first" claims.
- Honest audits present: errors (line 91), three warnings (lines 144-150), and the Rodri year-on-year labelled context.
- Voice is analyst plus fan ("we", "the best understudy we could ask for").
- Word count 2,680, 12 charts, meta title 49 characters, meta description 148.

## Could not be verified

- The quote originals behind the relays (Q2 club Spanish version, Q3 Spanish transcript, Q4 SPORT, Blaugranes) were not re-fetched. That Domènech said it on El Chiringuito rests on the El Gol Digital relay.
- The heatmap lane orientation (low y = Barça's right) is inherited, not re-tested. The exact event types behind the heatmap weights are unknown.
- The provider's definitions of "defensive contributions", "long ball" and "possession lost" were not checked.
- Pizza wedge geometry against percentiles was not checked at pixel level (C4).
- The scoreline at each Bernal substitution (the game-state claim, A11) is not in the data. From chart 01, Barça won all 11 matches he came on in, which supports the direction of the claim but not "three-goal lead".
- Whether the Málaga and Alavés substitution files cited in draft.md say exactly what the comments say. I relied on chart-data `incident_confirmations` and did not open the match folders.
