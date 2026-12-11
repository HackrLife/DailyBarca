# Checker B, round 2: Thom van Bergen scout report

This is a full re-check of the current thom-van-bergen-scout-report.html, draft.md, .md, all 13 PNGs (each opened), chart-data/*.json and derived.json, after fixes-r1.md. There was no Apify re-pull. The round-1 re-pull (run Lw4wtaAg6rSAIKrhF) matched the writer's data. The piece was not edited.

B25 (Barca in headlines) was ruled house style and is not re-raised.

## Totals
- Items checked: **279** = 25 round-1 fixes verified + 130 chart checks (13 PNGs x 10) + 13 captions + 13 alt texts + 9 headings + 5 house-rule scans + 83 numeric or factual claims re-verified + 1 text-identity check (HTML, .md and draft.md).
- Passes: **273**
- Open errors: **6**

## Round-1 fixes: all 25 landed
- B1, B2: quote paragraph cut. B3: one year left. B4: chart 03 caption and alt text. B5: heatmap zone. B6: chart 06 caption. B7: kick-off logic. B8: text, chart 09 title, note and caption. B9: chart 11 subtitle and alt text. B10: 13th-highest. B11: home/away line. B12: foul rate.
- B13: sentence cut. B14: "these six leagues". B15: data sentence. B16: heading. B17: both headings. B18: lead-in added (but see error 1). B19: market value. B20: 31.3%. B21: number style. B22: chart 01 colours and 1,117. B23: captions 07 and 11. B24: "is expected to". B26: "a clear hole".
- Checker A's fix A1/A2 was also verified: Raphinha xG per 90 = 15.4488 x 90 / 1117 = 1.244756, shown as 1.24 in the text, chart 10 and chart-data/10.
- The rounding change in derive.py moved no other printed figure. Rechecked: Jesus 2.05 (2.045455), 2.63 and 5.55; Raphinha 1.45; Van Bergen 5.48, 4.60 and 0.75; all pizza and risk percentiles; and 13th-highest (rank 121, percentile 9.1, so 12 strikers are worse).
- The text of the HTML, the .md body and draft.md (comments stripped) is identical word for word. Trace comments are present on every changed line.

## Passes
- **House rules:**
  - "Sofascore", "the chart shows", StatsDex and LLC: 0 hits in the HTML.
  - All 13 PNGs carry the credit "Dev Das · BarcaFutbol · @HackrLife" bottom right, and "Data: Sofascore" in pixel (58,58,58) = #3a3a3a on (13,17,23) = #0d1117 bottom left. The attribution is never in a title, subtitle or legend.
  - Headings are specific.
  - Chart lead-ins are all different. Chart 11 now has a lead-in and chart 12 opens straight off its H2.
- **Charts:**
  - 01: Raphinha gold, Jesus #8a8a8a, "1,117".
  - 09: title "HIS LAST THREE EREDIVISIE SEASONS"; note on 2022/23.
  - 10: 1.24.
  - 11: new subtitle; five rows below the 50th percentile plus ground duels and key passes, which matches.
  - 02 to 08, 12 and 13: unchanged and still correct. Subtitle seasons and leagues are right. No clipping or overlaps.
  - Heatmap orientation is still correct, and both teams attack upward.
- **Analysis:**
  - The sample caveats, the Eredivisie ≠ LaLiga line and the percentile sets are all present.
  - No fee, wage or club interest; Barça interest is explicitly denied.
  - The verdict is supported.

## OPEN ERRORS

1. **The chart 11 lead-in does not match the section.** It promises three data points and one "in the schedule". The section then gives four points, all from the data: aerials, first touch, the home/away split and the sample. A home/away split is not a schedule. (This wording came from my round-1 suggestion; it was wrong.)
   - old: `Three things in the data argue against him, and one in the schedule.`
   - new: `Four things in the data argue against him.`
2. **"Stayed … this summer" has lost its anchor.**
   - In a piece dated 11 December, "this summer" reads as summer 2027.
   - "Stayed" implies an exit was on the table, which only the cut quote and the unsourced AZ snippets said.
   - old: `He stayed at Groningen this summer, and has since put together the best-rated league season of his career.`
   - new: `Meanwhile he has put together the best-rated league season of his career: a 7.56 average, against a previous best of 7.02.`
   - (Source: careerStatistics league ratings 6.65, 7.02, 6.86, 6.76 and 7.56. The 7.02 is the 2023/24 Eerste Divisie season, which is a league season.)
3. **Chart 09 alt text was not updated with B8.**
   - old: `across three Eredivisie seasons`
   - new: `across his last three Eredivisie seasons, 2024/25 to 2026/27`
4. **Unit inconsistency next to the B12 fix.** The same paragraph now says "per 90" for fouls but "a game" for shots, and 4.60 is a per-90 figure.
   - old: `Very few of them run like that and also take 4.60 shots a game.`
   - new: `Very few of them run like that and also take 4.60 shots per 90.`
5. **Comma splice in the kick-off audit** (from the B7 wording).
   - old: `Groningen have conceded 33 in his games, the side that concedes kicks off, and a striker touches the ball at nearly every kick-off.`
   - new: `Groningen have conceded 33 in his games, the side that concedes kicks off, and a striker touches the ball at nearly every one of those kick-offs.`
   - Better: `Groningen have conceded 33 in his games; after each one they kick off, and a striker touches the ball at nearly every kick-off.`
6. **Heatmap paragraph: "the other bright zone" now has no referent.** The sentence before names only the penalty spot. The comparison to the centre circle comes before the text has mentioned the centre circle, and the chart has three bright zones, so "the other" is wrong.
   - old: `But the other bright zone, almost as hot as the centre circle, is in the left half-space short of the box`
   - new: `But the brightest zone after the centre circle is in the left half-space short of the box`
   - (KDE: centre circle 1.00, left half-space 0.96, right half-space 0.84, penalty spot 0.83.)
