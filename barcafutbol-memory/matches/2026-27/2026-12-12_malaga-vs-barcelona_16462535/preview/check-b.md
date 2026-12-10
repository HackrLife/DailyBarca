# Check B (analysis and visuals): Málaga CF v FC Barcelona preview, LaLiga 26/27 R16, event 16462535

Checker B, 2026-12-10 ~23:50-00:30 UTC. Piece not edited. Re-pull files in preview/checks/checker-b/.

## Totals

- Items checked: 131 (re-pull fields 14; article numeric/factual claims 68; headings 9; chart captions + alt texts 28 counted with charts; 18 PNGs opened (14 charts + 4 charts-x); thread 5 posts x 8 rules; 4 quotes + 6 paraphrased press items against sweep.md).
- Passes: 118.
- Open errors: 13 (below).

## 1. Fresh re-pull and diff

Runs (zen-studio/sofascore-scraper, input schema read first, maxTotalChargeUsd 1.00 each):
- Pj4WmA9KxAQ5mDN5Q / dataset ykcCvvMZsOZOOkE0q: teamIds ["2830","2817"], teamSections [standings, seasonStatistics, lastMatches]. 2 items (item0 = Barça, item1 = Málaga; the writer's run had the opposite order).
- KZLGIcCCDxLoJrPfm / dataset gPKfaRGIfjdleME3R: matchIds ["16462535"], matchSections [details, headToHead, pregameForm, lineups]. 1 item.
Read one field group per call. Saved: teams-lastMatches.json, match-headToHeadMatches.json (whole responses), inline-extracts.json (key values from the inline responses), README.md.

| Item | Writer raw | Re-pull | Result |
|---|---|---|---|
| Table rows (all 20: pos, P, W/D/L, GF, GA, Pts, xG, xGA) | Barça 1st 16-15-0-1 62-18 45 pts, xG 52.13/16.66; Málaga 20th 15-0-5-10 13-34 5 pts, 14.42/27.84; Madrid 37, Getafe 13, Elche 11, Racing GA 35 | identical | MATCH |
| Season stats (goals, xG, shots, shots against, big chances for/against, possession, dribbles, goals prevented, aerial %, clean sheets) | as article | identical | MATCH |
| League ranks | Málaga numberOfSprints rank 16 | rank 17 | DIFF (not used anywhere in the piece) |
| Goal-time distributions (overall/home/away, both teams) | Málaga conceded 3,8,8,4,4,7; Barça conceded 5,3,1,2,1,6; Barça scored 8,10,9,9,13,13 | identical | MATCH |
| Form (pregameForm) | Málaga LLLLL, Barça WWWWW | identical | MATCH |
| lastMatches (30 per team, ids + scores) | | identical sets | MATCH |
| H2H teamDuel 2-2-6; 63 headToHeadMatches (ids + scores) | | identical | MATCH |
| Details: 12 Dec 17:30 UTC, La Rosaleda, round 16, referee null, lineupsConfirmed false | | identical | MATCH |
| Predicted XIs (Málaga 3-4-2-1, Barça 4-3-3, 11 names each, order) | refresh-2026-12-11-lineups.json | identical | MATCH |
| Missing players (Málaga 3; Barça 7 out + Christensen doubtful) | refresh file | identical | MATCH |
| Manager (team items) | Juan Funes / Hans-Dieter Flick | identical | MATCH |

Diff result: no difference in any number the piece uses. One immaterial rank change (Málaga sprints 16th -> 17th, unused).

## 2. Passes (summary)

- Table, gaps (8 clear, 8 from 17th, 6 from 19th, 40 points), form (32-11, 9 straight wins all comps, 7 without clean sheet all comps verified match by match, Málaga 2W 2D 6L, last five league = five defeats), per-game season figures (3.88, 3.26, 0.96, 1.60, 16.0, 3.33, -3.73, ranks), goal timing (16 of 34; Barça 19 of 62; 6 of 18 after 75'), last three (xG, big chances 6 v 16, formations as listed, goal minutes 27/34/38/44, 8/30, 13' own goal, 85' Romero, 1 shot on target at Sevilla, 6 of 11 in 16-45), all player per-90s (Niño, Chupete, Larrubia, Pablo Martínez, Raphinha, Fermín, Adeyemi, Gordon, Gabriel Jesus, Cubarsí, Rodri) recomputed from raw, Niño age 22, H2H (6-2-2, 11-4, 15 goals, 10 Mar 2018, Apr 2017), predicted XIs and absentees, kick-off times, day-of-week arithmetic.
- Pizza: set (9 named players) and minutes (300+) stated on chart and caption. Matrices and duel charts state minutes.
- Streaks labelled all competitions in the article. No betting odds. No score prediction. Manager situation reported only as sourced (headlines, Futeros caveat, data still lists Funes).
- "Sofascore" absent from HTML text, headings, captions, alt text, thread. No "the chart shows". Consecutive charts introduced differently. Headings match-specific.
- Every PNG: background #0d1117, credit exactly "Dev Das · BarcaFutbol · @HackrLife" bottom right, "Data: Sofascore" small #3a3a3a bottom left, never in title/subtitle/legend; no StatsDex / HackrLife Media LLC. Subtitles carry LaLiga 26/27 and the right rounds/dates. Chart 14 orientation correct: Barça attack right (right flank = bottom: Eric García, Adeyemi), Málaga attack left (right flank = top: Puga, J. Muñoz, Larrubia); consistent with Larrubia v Barça's left side and with chart 06 average positions (Larrubia right-sided). Charts 06/07 "attacking upward" stated. Predicted line-ups labelled predicted/not confirmed in heading, prose, caption, chart title and thread.
- Thread: 5 posts; 300/342/283/337/335 chars (Python len); no we/us; no "!"; 1 emoji; 3 hashtags on last post only; no data line; numbers match the article.
- Copy: Málaga, Fermín, Cubarsí, Niño, Joaquín Muñoz, Alcázar accents correct. Andalucía Información headline, FútbolFantasy quote and Flick quote match sweep.md word for word, with the sweep's links and translations.

## 3. OPEN ERRORS

1. **Shots inside/outside the box (last three) disagree with the official match statistics.** chart-data 07 uses a depth-only box test (x <= 15.7) and gets 16 of 32 inside / 35 of 43 inside. The match statistics (Shots inside box / outside box) give Málaga 4+9+4 = 17 inside, 15 outside; opponents 9+13+14 = 36 of 43 inside. The article's own audit rule is "the match figure is what I quote". Fix: HTML "Half of Málaga's 32 shots came from outside the box. Opponents took 35 of their 43 from inside it." -> "Fifteen of Málaga's 32 shots came from outside the box. Opponents took 36 of their 43 from inside it."; in "What Barça Have To Do", "which is where half their shots come from anyway" -> "which is where almost half their shots come from anyway"; chart 07 subtitle -> "17 of Málaga's 32 shots came from inside the box; 36 of the 43 they faced did" (use the match-stat counts, or apply the full box test x <= 15.7 and 20.4 <= y <= 79.6 and reconcile to 17/36); same fix in draft.md and chart-data 07 totals.
2. **Niño v Chupete is not like-for-like.** "Chupete, the other striker, has the same expected output, 4.21 xG, and one goal from it. Same chances, seven goals against one." Chupete has 1,025 minutes and 31 shots to Niño's 730 and 28 (xG per 90 0.37 v 0.50). Fix: "Chupete, the other striker, has a similar xG total, 4.21, but over 1,025 minutes, and one goal from it. Seven goals against one from a similar total." Thread post 3: "Chupete has 4.21 xG and one goal." -> "Chupete has 4.21 xG in 1,025 minutes and one goal."
3. **Opening overreaches on Barça's second halves.** "stop treating every second half as a race against its own legs?" Data: Barça concede 9 in first halves and 9 in second halves, and score 35 of 62 after the break; the only weak block is 76-90 (6). Fix: "stop letting the last quarter of an hour turn into a race against its own legs?"
4. **Predicted line-ups heading implies a change against an unstated baseline.** "Olmo, Bernal And Cancelo In, Chupete Out" compares with the 9 Dec prediction the reader never sees; Olmo started v City (sweep #18), and "Chupete Out" reads as unavailable. Fix: "Predicted Line-ups: A Back Three For Málaga, Chupete On The Bench" (or keep players but say "Bernal And Cancelo Back, Chupete On The Bench").
5. **Chart 09 caption claims "Málaga's four most-used attackers".** Joaquín Muñoz (predicted starter) was not pulled; minutes for him are unknown, so "most-used" is unsupported. Fix caption: "Four Málaga attackers pulled for this preview, LaLiga 26/27, per 90. Minutes in brackets." (chart title "MÁLAGA'S FRONT FOUR" is acceptable but better "FOUR MÁLAGA ATTACKERS, PER 90").
6. **Chart 06 alt text does not match the chart.** "a flat 4-4-2 at Osasuna": the Osasuna panel shows Pastor alone deepest with Recio and Murillo either side and Salinas high, not a flat back four. Fix alt: "Málaga's starters' average positions in their last three league games: listed as 4-4-2 at Osasuna with Pastor the deepest defender, a 4-2-3-1 against Athletic, a back three with Puga high on the right at Sevilla".
7. **Chart 10 alt text wrong on key passes.** "Fermín leads key passes alongside Adeyemi": Adeyemi 2.57 per 90 leads, Fermín 2.51 second. Fix: "Adeyemi and Fermín lead key passes (2.57 and 2.51)" or "Adeyemi leads key passes, just ahead of Fermín".
8. **Chart 06 label collisions (Osasuna and Athletic panels).** Osasuna: "Larrubia" label sits above Dotor's marker 8 rather than marker 10; "P. Martínez" label sits above Dotor/18 cluster; "Niño" and "J. Muñoz" labels crowd marker 11. Athletic: "Cajuste" label floats well above marker 2; "Recio" label sits over the 12/15/22 cluster. Fix: re-place labels directly under their own markers (or use shirt-number key), nudging markers apart further in the Osasuna midfield cluster; re-check at 100%.
9. **x-14 predicted XI: "Herrero" label touches Recio's marker** (label placed left of the keeper, between Recio and Herrero), so it reads as Recio's. Fix: put the keeper label below the Herrero marker (as for the other players) in both 14 and x-14; also move "Joan García" label off the box line.
10. **Canal Sur attribution.** "Funes apologised to the fans afterwards, by Canal Sur's account, with the home crowd chanting about relegation." sweep #29 gives the apology and chants as a paraphrase from two sources (Canal Sur and the Andalucía Información crónica); the Canal Sur headline does not mention an apology. Fix: verify on the Canal Sur page; if not there, attribute to the Andalucía Información crónica (https://www.andaluciainformacion.es/malaga/malaga-deportes/cronica/202612072258133559885.html) or write "according to reports in Andalucía (Canal Sur, Andalucía Información)" with both links.
11. **All quotes are SNIPPET, unverified on the page (sweep: "even words inside quotation marks may be paraphrased").** Andalucía Información headline, FútbolFantasy Bernal/Cancelo line, Flick's Blaugranes quote, 101TV and Futeros paraphrases. Fix: open each URL and confirm the exact wording before publishing; amend any that differ, or drop the quotation marks and paraphrase with attribution.
12. **Heading "How Málaga Play: Half The Ball, Very Little In The Box"** contradicts the data: 101 of Málaga's 167 league shots (60%) are from inside the box, and 17 of 32 in the last three. What is low is chance quality (xG and big chances 19th). Fix: "How Málaga Play: Half The Ball, Few Real Chances".
13. **Thread post 4 streak label placement.** "→ 9 straight wins (all competitions), but 7 games without a clean sheet" leaves the clean-sheet run unlabelled. Fix: "→ 9 straight wins and 7 games without a clean sheet (both all competitions)". Recount length after the change (currently 337).

## Advisory (not counted)

- Voice mixes "we" as the publication ("the match data we pulled", "We do not have the numbers"), "we/our" as Barça ("Our own weak spot", "the 18 we have conceded") and "I" ("what I quote"). Consider one voice; "Our own weak spot" directly after a Málaga sentence briefly reads as Málaga's.
- Chart 03 subtitle "then create almost nothing" is strong for 0.96 xG per game (19th); "then create very little" is safer.
- Chart 12 bars are scaled per panel, so the shared "Aerials won p90" bars are not visually comparable across panels (stated in the footer); a shared scale for that one row would be cleaner.
