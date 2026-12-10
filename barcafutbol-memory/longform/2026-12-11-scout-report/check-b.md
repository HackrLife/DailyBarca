# Checker B (analysis and visuals): Thom van Bergen scout report

Checked 10 Dec 2026 (UTC), independent of the writer and Checker A. The piece was not edited.

## Totals
- Items checked: **267** = 14 re-pull fields + 82 numeric or factual claims in the prose + 130 chart checks (13 PNGs x 10: title, subtitle season and league, labels, scales, colours, clipping and overlaps, credit line, attribution, background, prose-to-chart match) + 13 captions + 13 alt texts + 9 headings + 5 house-rule scans + 1 quote.
- Passes: **241**
- Open errors: **26** (listed below)

## 1. Fresh re-pull
- Actor `zen-studio/sofascore-scraper`. Input schema read with fetch-actor-details.
- Run **Lw4wtaAg6rSAIKrhF**, dataset **C0gcV1A3g9E54bwvg**, started 2026-12-10 23:50 UTC. Input: playerIds [1413536], playerSections [attributes, seasonStatistics, seasonRatings], playerMatches none, season left empty (the current season). maxTotalChargeUsd 1.00. Result: SUCCEEDED, 1 item.
- Read one field at a time and saved as returned to `checks/checker-b/`:
  - repull-1413536-profile.json
  - repull-1413536-attributes.json
  - repull-1413536-seasonStatistics.json
  - repull-1413536-seasonRatings.json
- Diff against the writer's raw/shortlist-profile-attributes-seasonStatistics.json and raw/player-1413536-career-ratings-lastMatches.json (run 11, XQ10CIK1sRfBTxcXZ, about 2026-12-09 23:40 UTC):

| field | writer | re-pull | |
|---|---|---|---|
| age / dateOfBirth | 22 / 2004-01-06 | 22 / 2004-01-06 | = |
| marketValue | 7,200,000 EUR | 7,200,000 EUR | = |
| contractUntil | 2028-06-30 | 2028-06-30 | = |
| height, positions, team | 180, [ST, AM], FC Groningen | same | = |
| season | Eredivisie 26/27 (seasonId 96143) | same | = |
| minutesPlayed / appearances / matchesStarted | 1330 / 15 / 15 | same | = |
| goals / assists / penaltyGoals | 10 / 3 / 1 | same | = |
| expectedGoals / expectedGoalsOnTarget | 11.1283 / 12.2324 | same | = |
| totalShots / on target / inside box | 68 / 31 / 51 | same | = |
| ballRecovery / possessionWonAttThird | 81 / 21 | same | = |
| bigChancesMissed | 13 | 13 | = |
| rating | 7.56 (15 ratings) | 7.56; all 15 match ratings and eventIds the same | = |
| home/away splits, physical figures | | identical | = |
| attributes | | identical | = |

- The only differences are follower counts (`userCount`): 1 in seasonStatistics.team (40448 vs 40422) and 58 in the seasonRatings event objects. None is used in the piece.
- **The re-pull is the newer dataset by about 24 hours, and it does not change any number.** His last match is still R15 at Telstar (4 Dec). The next is R16 v Feyenoord, 13 Dec. **The piece does not need a data update.**

## 2. Analysis: passes
- Sample size is stated repeatedly ("15 games", "Fifteen games do not settle that argument").
- The league caveat is stated plainly ("per-90s in the Eredivisie are not per-90s in LaLiga") and is also in the chart 10 subtitle.
- Percentiles name their set (133 strikers, six leagues, 600+ minutes; 34 aged 18 to 23) in the text and in every chart subtitle.
- No transfer fee, wage or club interest is given. Barça interest is explicitly denied. The AZ, CL-club and Villarreal snippets are not used.
- The verdict ("one to watch") follows from the finishing record and the sample caveats.
- Recomputed or confirmed:
  - W4 D5 L6 and GF 32 / GA 33, both from seasonRatings
  - mean rating 113.4 / 15 = 7.56
  - 4.60 shots, 0.75 xG and 5.48 recoveries per 90
  - percentiles 98.5 (shots), 92.4 (xG), 99.2 (recoveries), 99.2 (possession won in the final third), 90.9 (ground duels), 20.5 (aerials), 28.8 (unsuccessful touches), 28.0 (dispossessed), 9.1 (big chances missed)
  - pizza: 10 of 12 slices at the 70th percentile or above
  - only striker at xG ≥ 0.60 and recoveries ≥ 3.50: Van Bergen
  - Brüls 5.506 recoveries and 0.044 xG per 90
  - Eredivisie ranks: 1st (recoveries), 1st (possession won in the final third), 3rd (xG)
  - six under-24s with more xG per 90; the two cheaper ones are Diakité and Ngoura
  - 7.2 / 38 = 18.9% (under a fifth)
  - 1,245 tracked minutes
  - home and away splits
  - Raphinha 30 on Monday 14 Dec; Groningen (home) v Feyenoord on Sunday 13 Dec at 13:30Z
  - injuries to Abdelkarim and Lamine Yamal from the Málaga lineups raw
- Heatmap orientation: chart-lib heatmap_pair plots X = (100 − y) x W/100 with x up the pitch. The 9 Dec Lamine check (low y = right flank) puts low y on the right when attacking up, so the orientation is correct. Both panels attack upward, and the penalty-spot hot spot sits at the top goal, which agrees with this.

## 3. House rules: passes
- "Sofascore" appears nowhere in the HTML text, headings, captions or alt text (grep: 0 hits). "the chart shows", StatsDex and LLC: 0 hits.
- All 13 PNGs carry the credit "Dev Das · BarcaFutbol · @HackrLife" bottom right.
- "Data: Sofascore" is bottom left in pixel colour (58,58,58) = #3a3a3a on background (13,17,23) = #0d1117, in all 13. It is never in a title, subtitle or legend.
- All 13 subtitles carry the right season and league. No clipping or overlapping labels were found.

## 4. Copy: passes
- Accents are correct: Òscar Gistau, Nicolò Tresoldi, Oumar Diakité, Christian Brüls, Barça (body).
- No doubled words. Units are consistent (180cm, 10.61km, 34.41km/h, €7.2m).
- The quote matches sweep.md word for word, and the link matches the sweep URL. It remains unverified (see error 1).

## OPEN ERRORS

1. **Unverified quote (FCUpdate headline).** WebFetch of https://www.fcupdate.nl/voetbalnieuws/2026/06/thom-van-bergen-spreekt-transferwens-uit-maar-ik-ga-geen-oorlog-maken failed (ENOTFOUND; the host is not allowed in this session). sweep.md lists it as SNIPPET only. Either allow fcupdate.nl and verify the headline word for word, or cut. If cutting:
   - old: `He wants to move. In June FCUpdate ran a headline quoting him: "…" — he voiced a wish to leave, but said he would not go to war over it. He stayed, and has since put together the best-rated league season of his career.`
   - new: `He stayed at Groningen this summer, and has since put together the best-rated league season of his career.`
2. **Tense and support of "He wants to move."** Even if error 1 is verified, the source is from June and about a summer move.
   - old: `He wants to move.`
   - new: `In June he said he wanted to move.`
3. **Contract arithmetic.**
   - old: `every reason to sell next summer, with two years left`
   - new: `every reason to sell next summer, with one year left`
   - (The contract runs to 30 June 2028, so summer 2027 leaves one year.)
4. **Chart 03 caption is false.** Brüls (5.51) is further right than Van Bergen (5.48), and Smith (5.43) is level with him.
   - old: `Van Bergen sits alone on the right: 5.48 ball recoveries and 0.75 xG per 90.`
   - new: `Van Bergen sits alone in the top right: 5.48 ball recoveries and 0.75 xG per 90.`
   - Alt text: `isolated at the far right above the median` → `isolated in the top right, the only striker high on both axes`.
5. **Heatmap: wrong brightest zone.** The KDE with the chart-lib settings (bandwidth 4.5) puts the peak at the centre circle (1.00). The left half-space short of the box is 0.96, the right half-space 0.84 and the penalty spot 0.83. On the PNG the centre-circle blob is as bright as the left half-space.
   - old: `But the brightest zone is in the left half-space short of the box`
   - new: `But the other bright zone, almost as hot as the centre circle, is in the left half-space short of the box`
6. **Chart 06 caption: "similar left-sided lean".** Van Bergen's raw points are 51.2% on the right (y<50) and 47.2% on the left. He has a clear right half-space zone (0.84). Jesus is 61.2% left.
   - old: `Van Bergen's touches run from the penalty spot back to the left half-space and the centre circle; Jesus has fewer touches and a similar left-sided lean.`
   - new: `Van Bergen's touches run from the penalty spot back to both half-spaces and the centre circle; Jesus has fewer touches and leans left.`
7. **Kick-off audit logic.** After Groningen score, the opponent kicks off, so the 32 goals scored add nothing to Van Bergen's centre-spot touches.
   - old: `Groningen have conceded 33 and scored 32 in his games, and a striker touches the ball at nearly every restart.`
   - new: `Groningen have conceded 33 in his games, the side that concedes kicks off, and a striker touches the ball at nearly every kick-off.`
8. **"Three Eredivisie seasons" omits 2022/23.** careerStatistics has a 2022/23 Eredivisie season: 12 apps, 361 min, 0 goals, no xG.
   - old: `Across three Eredivisie seasons, 24 goals from 36.60 xG.`
   - new: `Across his last three Eredivisie seasons, 24 goals from 36.60 xG.`
   - Chart 09 title: `THREE EREDIVISIE SEASONS` → `HIS LAST THREE EREDIVISIE SEASONS`, and add to the note: `2022/23 (12 apps, 361 min, no xG) not shown`.
   - Caption: `Eredivisie league games only.` → `Eredivisie league games only, 2024/25 to 2026/27.`
9. **Chart 11 is mislabelled.** The subtitle "Van Bergen's weaker numbers" sits over a row for ground duels at the 91st percentile, which is a strength, and key passes at the 54th.
   - Chart fix: subtitle → `Five numbers to worry about, with ground duels and key passes for contrast`, or drop the two rows.
   - Alt text: `Percentile bars for Thom van Bergen's weaker metrics` → `Percentile bars for Thom van Bergen's weaker metrics, with ground duels (91st) for contrast`.
10. **Ambiguous rank direction.** The "second of 133" recoveries rank runs from the top; "121st" runs from the other end.
    - old: `121st of 133 per 90`
    - new: `the 13th-highest rate of 133 per 90`
11. **"The chances travel" is not supported.** xG per 90 is 0.84 at home and 0.66 away (−21%). One of the three away goals was a penalty.
    - old: `The chances travel; the finishing so far has not.`
    - new: `The chances drop away from home, and the finishing drops further.`
12. **Foul rate.** 38 x 90 / 1330 = 2.57 per 90.
    - old: `a little under three times a game`
    - new: `about two and a half times per 90`
13. **Unsupported inference** (no data on who commits the fouls). Cut `Centre-backs in the Eredivisie have not found a cleaner way of dealing with him.`
14. **Scope overreach in the verdict.** The piece's own rule is "best fit in these six leagues".
    - old: `the most interesting cheap striker in Europe's feeder leagues`
    - new: `the most interesting cheap striker in these six leagues`
15. **Leagues do not publish this data.** The data is one provider's coverage.
    - old: `because every one of them publishes the same per-match data, down to how far a player runs`
    - new: `because the same per-match data, down to how far a player runs, exists for all six`
16. **"Groningen's Own" is unsourced.** Nothing in raw shows academy origin, and the vi.nl "homegrown forward" item in sweep.md is an unconfirmed snippet.
    - old: `Who He Is: Groningen's Own, Two Years Out of the Second Tier`
    - new: `Who He Is: Groningen's No.9, Two Years Out of the Second Tier`
17. **Stock headings.**
    - `The Finishing Question` → `Ten Goals From 11.13 xG, and Three Seasons Below the Line`
    - `The Other Four` → `Diakité, Ngoura, Stepanov, Tresoldi: Why Not Them`
18. **Consecutive charts introduced the same way.** Charts 11 and 12 both sit directly under their H2 with no lead-in. Add a line before chart 11: `Three things in the data argue against him, and one in the schedule.` Or move the "Aerials first." paragraph above the figure.
19. **"Price" implies a fee.**
    - old: `The price, on the estimated value, is under a fifth of Tresoldi's.`
    - new: `His estimated market value is under a fifth of Tresoldi's.`
20. **Rounding.** 10/32 = 31.25%. Half-up gives 31.3%.
    - old: `He has scored 31.2% of those goals`
    - new: `He has scored 31.3% of those goals`
21. **Number style is inconsistent** (numerals and words mixed for 0 to 9).
    - `9 goals in 2,473 minutes` → `nine goals in 2,473 minutes`
    - `10 goals and 3 assists` → `10 goals and three assists`
    - `Last season he scored 9 goals` → `Last season he scored nine goals`
    - Chart 13 caption: `aged 18-23` → `aged 18 to 23`
22. **Chart 01 colours and number format.** Raphinha is drawn in the featured grana (#a50044) and Jesus in muted grana. The notes and chart 10 use Van Bergen grana, Jesus #8a8a8a and Raphinha #E8B000. The minutes label reads `1117`, while the caption, text and chart 10 use `1,117`.
    - Chart fix: Raphinha #E8B000, Jesus #8a8a8a, and the label `1,117`.
23. **Minutes threshold missing from captions 07 and 11.**
    - `Pool: 133 strikers, six leagues, 2026/27.` → `Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27.` (both captions)
24. **Lineup stated as fact** before the team sheet exists.
    - old: `will lead the line for FC Groningen against Feyenoord`
    - new: `is expected to lead the line for FC Groningen against Feyenoord`
25. **Metadata title spelling.** notes.md, draft.md H1 and the .md front matter read `Barca's No.9 problem`; the body uses Barça. → `Barça's No.9 problem`
26. **Comparative claim with no squad-wide comparison.** De Jong, Pedri and Lamine Yamal are also out.
    - old: `Depth at centre-forward is the clearest hole in the squad.`
    - new: `Depth at centre-forward is a clear hole in the squad.`
