# Check B, round 2 (analysis and visuals): Málaga CF v FC Barcelona preview, LaLiga 26/27 R16, event 16462535

Checker B, 11 Dec 2026. Piece not edited. No re-pull (round 1 re-pull matched the raw data on every number used).
Inputs: preview/fixes-r1.md, malaga-vs-barcelona-match-preview.html, draft.md, thread.md, chart-data/*.json, every PNG in charts/ (14) and charts-x/ (4), each opened.

## Totals

- Items checked: 142. That is the 13 round-1 fixes; about 70 numeric and factual claims re-run against the current text; 9 headings; 14 captions and 14 alt texts; 18 PNGs; 5 thread posts x 8 rules; 6 press attributions; and the house rules.
- Passes: 139.
- Open errors: 3.

## Round-1 fixes: all 13 landed

| R1 # | Status |
|---|---|
| 1 Box shots | Landed. chart-data 07 `box_from_match_statistics` gives Málaga 17 inside and 15 outside of 32, and opponents 36 of 43. The per-match figures match the raw match stats (4/1, 9/9, 4/5; 9/2, 13/2, 14/3). The chart 07 subtitle, prose ("Fifteen of… 36 of their 43") and "almost half" all agree. The caption and chart footer say "location only". The new alt-text claim "ten of the 11 goals within about 12.6 metres" was recomputed from the shot map: x_raw <= 12.0 gives 10 of 11, and 2 are inside the six-yard box. |
| 2 Niño v Chupete | Landed in the article ("similar xG total, 4.21, but over 1,025 minutes") and in thread post 3. |
| 3 Opening | Landed ("the last quarter of an hour"). |
| 4 Line-ups heading | Landed. |
| 5 Chart 09 caption and title | Landed. The alt text did not change: see open error 1. |
| 6 Chart 06 alt | Landed. It matches the chart: Pastor (5) is the deepest outfielder at Osasuna, and Puga (3) is high on the right at Sevilla. |
| 7 Chart 10 alt | Landed and correct. Adeyemi leads key passes (2.57) and xA (0.27); Fermín is second on both (2.51, 0.25). |
| 8 Chart 06 labels | Landed. Markers carry numbers only and there is a shirt-number key under each pitch. Nothing collides, and the key matches the starters in each match. |
| 9 Chart 14 / x-14 keeper labels | Landed. The Herrero label is now under his own marker in both. The "Joan García" label still crosses the six-yard line slightly in x-14 but is fully legible, so it passes. |
| 10 Canal Sur | Sentence cut. |
| 11 Quotes | No direct quotes remain. The Andalucía Información, 101TV, Futeros, FútbolFantasy (two items), beIN, Barça Blaugranes and LiveScore items are paraphrases. Each is linked and matches its sweep.md item (#25, #26, #5/#13/#39, #11, #21, #36). |
| 12 "How Málaga Play" heading | Landed ("Half The Ball, Few Real Chances"). |
| 13 Thread post 4 label | Landed. |

## Other passes

- **Numbers.** These all match the raw data: the table and gaps; form (32-11, nine straight wins in all competitions, seven without a clean sheet in all competitions, five league defeats); per-game figures and ranks; goal timing (16 of 34, 19 of 62, 6 of 18); the last three games (xG 2.93 v 6.99, big chances 6 v 16, goal minutes, 6 of 11 conceded in minutes 16-45); every player per-90 figure; H2H (6-2-2, 11-4, 15 goals); XIs and absentees; times and days.
- **Analysis.**
  - The three-game sample is hedged and tied to the season numbers.
  - The pizza states its set (nine named players) and its 300+ minute threshold.
  - Pairs are like-for-like or carry minutes.
  - No score prediction and no odds.
  - The manager situation is reported only as sourced, with the data still listing Funes.
- **House rules.**
  - "Sofascore" does not appear in the HTML text, headings, captions, alt text or thread.
  - No "the chart shows" and no walk-throughs. The 14 lead-ins are all different.
  - Headings are specific to this match.
  - The only "we/our" left refers to Barça ("Our own weak spot", "the 18 we have conceded") apart from one line (open error 2). "I" appears only in the audit paragraph.
- **Charts.**
  - All 18 have a #0d1117 background.
  - Credit line exactly "Dev Das · BarcaFutbol · @HackrLife", bottom right.
  - "Data: Sofascore" small, dark grey, bottom left. It never appears in a title, subtitle or legend, and there is no StatsDex or LLC.
  - Subtitles give LaLiga 26/27 and the right rounds and dates.
  - Orientation: chart 14 has Barça attacking right with their right flank at the bottom, and Málaga attacking left with their right flank at the top (Puga, J. Muñoz, Larrubia). This agrees with chart 06 and with the prose on Larrubia against Barça's left. Charts 06 and 07 state "attacking upward".
  - The x-versions match their article charts.
- **Thread.**
  - Five posts, counted in code: 300 / 342 / 300 / 341 / 335 characters, all under 500.
  - No we/us, no "!", one emoji, three hashtags on the last post only, no data line.
  - Every number matches the article.
- **Copy.** Málaga, Fermín, Cubarsí, Niño, Joaquín Muñoz and Alcázar are all correctly accented. draft.md and the HTML body text agree.

## OPEN ERRORS

1. **Chart 09 alt text still says "four main attackers".** The round-1 fix changed the caption and title but not the alt text. "Main" is as unsupported as "most-used": Joaquín Muñoz was not pulled.
   - Fix, in draft.md and the HTML: change `alt="Per-90 matrix for Málaga's four main attackers: …"` to `alt="Per-90 matrix for four Málaga attackers pulled for this preview: …"`. Keep the rest of the alt text.
2. **Voice: "That run of wins hides something we should not ignore".** Here "we" is the writer and reader, not Barça as the stake, which goes against the voice ruling.
   - Fix: change it to "That run of wins hides something easy to miss: Barça have not kept a clean sheet in seven matches (all competitions)."
3. **Copy repetition in the second paragraph.** "Francis Bravo" is named in full in two consecutive sentences ("…that Francis Bravo would take charge on an interim basis. 101TV reported that Francis Bravo, the reserve-team coach, …").
   - Fix: change the second to "101TV reported that Bravo, the reserve-team coach, will sit on the bench against Barça." Or move "the reserve-team coach" into the first mention and keep "Bravo" in the second.

## Advisory (not counted)

- The chart 03 subtitle "then create almost nothing" is stronger than the softened heading ("Few Real Chances"). "then create very little" would match.
- The title and meta use "Barca" while the standfirst and body use "Barça". Keep it only if that is the house SEO convention.
- The Joan García label in x-14 grazes the six-yard line. It is legible; nudging it 1-2 m right would clear it.
