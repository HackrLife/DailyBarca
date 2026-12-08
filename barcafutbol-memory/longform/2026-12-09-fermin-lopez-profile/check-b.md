# Check B: analysis, visuals, house rules, language (draft.md + charts/), 9 Dec 2026

**How this check was run (read first).** The Agent tool is not available inside this writer session, so no independent sub-agent could be launched. This review was done by the writer against an explicit checklist, opening every PNG at full resolution; the mechanical parts (banned words, credit/attribution text, solid background, 300 dpi) were checked in code. **The orchestrator should run a true independent Checker B before publishing.**

## Checked
- 12 PNGs opened and read; 12 chart-data files; 9 sections of prose; headline, standfirst, captions, alt text.
- Every PNG: 300 dpi, RGBA with alpha 255 everywhere sampled (solid #0d1117 background), credit "Dev Das · BarcaFutbol · @HackrLife" bottom right, "Data: Sofascore" bottom left in #3a3a3a at small size; no provider name in any title, subtitle, legend or note (grep of chart-lib strings: only the ATTRIB constant). No "HackrLife Media LLC", no "StatsDex".
- Copy (trace comments stripped): no "Sofascore", no "the chart shows"/"this chart", no record or "first ever" claims, no banned accounts.
- Like-for-like: all per-90 comparisons are LaLiga 26/27 v LaLiga 26/27 (or LaLiga season v LaLiga season); minutes stated (Fermín 934, Olmo 525, threshold 450, set named in text and on chart 06).
- Each chart is brought in a different way (form line / touches / competitions / "comparison with himself" / the gap / set definition / selection / best game / "comforting part" / "the costs" / "another lens" / "a map").

## Round 1 errors found and fixed
| # | Type | Problem | Fix |
|---|---|---|---|
| 1 | Chart 08 | Flank mirrored: low y (Barça's right) was drawn at the top of a left-to-right pitch | Y = y*68/100 so the right flank is the bottom edge; re-rendered and re-read |
| 2 | Chart 05 | 25/26 assists bar (+4.53) clipped by the y-limit | y-limit raised to 5.3 |
| 3 | Chart 01 | Validator: average label overlapped a data label | label moved to a corner |
| 4 | Chart 06 | Set note ran off the canvas | shortened note, set moved to subtitle + note |
| 5 | Prose | "the far post" for the 23' goal: shot was from the right channel, same side as Lamine's pass | "in the right channel of the box" (twice) |
| 6 | Prose | City: "Olmo came on" (he started) | "Fermín and Olmo started together" |
| 7 | Overreach | "Output has nearly doubled" (1.80x) | "Output is up 80% in a year" |
| 8 | Overreach | "the one player in the set balanced between the two jobs" (Lamine and Adeyemi exceed him on both xG and xA per 90) | "neither a pure finisher nor a pure creator" |
| 9 | Overreach | "Pedri and Rodri give him the security ... without the team bleeding" (causal, unmeasured) | stated as data: the set's top two ball-winners, 7.83 and 6.22 per 90 |
| 10 | Overreach | "better on the road" (home shots and passing are higher) | "more productive on the road" |
| 11 | Unsupported | "a striker-turned-winger"; "Hansi Flick lists him in the middle"; "opening weekend" (Elche was round 2, his first game by date) | removed / "On paper he is ..." / "his first league game of the season" |
| 12 | Quotes | Quotation marks around unverified snippet phrases ("false right winger", "very emotional") | quotation marks removed, paraphrased with attribution; no direct quote of any sweep item remains |
| 13 | House rule | Walk-through phrasing ("Read the green bars first", "Now the grey", "on the chart") | rephrased around the football, not the chart |

## Round 2
Re-read all 12 PNGs after re-render (01, 05, 06, 08 changed). Re-read full stripped prose. Open errors: **0**.

## Caveats stated in the piece (sample sizes, method)
Nine-player comparison set (not LaLiga-wide) stated plainly with its limits; Olmo's 525 minutes flagged; long-ball split 4 from 12 flagged as small; heatmap = touch locations, not positions; attribute scores flagged as a composite of the same event data; conversion rate called a hot streak against xG.

## Not verified (paraphrased with attribution, no quotation marks)
All sweep context (injury and surgery, World Cup, shirt number change, Ara interview, SPORT report, red card circumstances and ban, Flick remarks). WebFetch to 3cat.cat and es.ara.cat failed (hosts not allowed in this session).
