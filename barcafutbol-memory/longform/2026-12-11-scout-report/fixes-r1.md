# Fixes, round 1 (check-a.md 5 open, check-b.md 26 open)

Applied in draft.md, then regenerated thom-van-bergen-scout-report.md and .html with chart-lib/publish.py (so all three are identical in text). derive.py was re-run (derived.json rebuilt), charts rebuilt with chart-lib/build.py (house validator + in-canvas check passed on all 13), and the changed PNGs (01, 09, 10, 11) opened and checked.

| # | Error | Change |
|---|---|---|
| A1 | Raphinha xG/90 printed 1.25 (double rounding of 1.245) | Text now 1.24. derive.py keeps incumbent per-90s at 6 dp (xG_p90 = 15.4488 x 90 / 1117 = 1.244756), and r() now rounds half-up from the decimal repr. Trace comment corrected. |
| A2 | Chart 10 printed 1.25 | Re-rendered from the unrounded value: 1.24. chart-data/10 shows 1.244756. |
| A3 / B20 | 31.2% should be 31.3% (10/32 = 31.25) | Text 31.3%; derived.json vb_share_of_groningen_goals_in_his_games.goals_pct = 31.3 (half-up). |
| A4 / B4 | Chart 03 caption "alone on the right" false (Brüls further right, Smith level) | Caption: "sits alone in the top right"; alt: "isolated in the top right, the only striker high on both axes". |
| A5 / B1 | FCUpdate quote unverified | Paragraph cut (ruling 1). Replaced with: "He stayed at Groningen this summer, and has since put together the best-rated league season of his career." |
| B2 | "He wants to move." | Dropped along with the quote paragraph (ruling 1). |
| B3 | Contract arithmetic | "with two years left" -> "with one year left". |
| B5 | Heatmap brightest zone wrong | "But the other bright zone, almost as hot as the centre circle, is in the left half-space short of the box". |
| B6 | Chart 06 caption "similar left-sided lean" | "Van Bergen's touches run from the penalty spot back to both half-spaces and the centre circle; Jesus has fewer touches and leans left." |
| B7 | Kick-off audit logic | "Groningen have conceded 33 in his games, the side that concedes kicks off, and a striker touches the ball at nearly every kick-off." |
| B8 | "Three Eredivisie seasons" omits 2022/23 | Text "Across his last three Eredivisie seasons"; chart 09 title "HIS LAST THREE EREDIVISIE SEASONS", note adds "2022/23 (12 apps, 361 min, no xG) not shown"; caption ends "Eredivisie league games only, 2024/25 to 2026/27." |
| B9 | Chart 11 subtitle contradicts the 91st-percentile row | Subtitle now "Five numbers to worry about, with ground duels and key passes for contrast"; alt text adds "with ground duels (91st) for contrast". |
| B10 | Rank direction ambiguous | "121st of 133 per 90" -> "the 13th-highest rate of 133 per 90". |
| B11 | "The chances travel" unsupported (xG/90 0.84 home, 0.66 away) | "The chances drop away from home, and the finishing drops further." (trace comment carries both rates). |
| B12 | Foul rate 2.57 per 90 | "a little under three times a game" -> "about two and a half times per 90". |
| B13 | Unsupported inference | Cut "Centre-backs in the Eredivisie have not found a cleaner way of dealing with him." |
| B14 | Scope overreach | "in Europe's feeder leagues" -> "in these six leagues" (verdict). |
| B15 | Leagues do not publish the data | "because the same per-match data, down to how far a player runs, exists for all six". |
| B16 | "Groningen's Own" unsourced | Heading -> "Who He Is: Groningen's No.9, Two Years Out of the Second Tier". |
| B17 | Stock headings | "The Finishing Question" -> "Ten Goals From 11.13 xG, and Three Seasons Below the Line"; "The Other Four" -> "Diakité, Ngoura, Stepanov, Tresoldi: Why Not Them". |
| B18 | Charts 11 and 12 introduced the same way | Lead-in added before chart 11: "Three things in the data argue against him, and one in the schedule." (the schedule point is the home/away split). |
| B19 | "Price" implies a fee | "His estimated market value is under a fifth of Tresoldi's." |
| B21 | Number style | "nine goals in 2,473 minutes"; "10 goals and three assists"; "Last season he scored nine goals"; chart 13 caption "aged 18 to 23". |
| B22 | Chart 01 colours and "1117" | Raphinha #E8B000, Jesus #8a8a8a (others grey), minutes label "1,117" (hbar_groups gained a row_colors option). |
| B23 | Minutes threshold missing in captions 07 and 11 | Both now "Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27." |
| B24 | Lineup stated as fact | "is expected to lead the line for FC Groningen against Feyenoord". |
| B25 | "Barca" in headline | NOT changed: rejected by orchestrator (house style, no accent in headlines). |
| B26 | Comparative claim | "the clearest hole in the squad" -> "a clear hole in the squad". |

Other: notes.md updated (quote cut, colours, round-1 note). Nothing committed or pushed; Ghost untouched.

## Round 2 (check-b-r2.md, 6 open; Checker A clean 182/182)

Text only, no chart changes. Applied in draft.md, then .md and .html regenerated with chart-lib/publish.py.

| # | Error | Change |
|---|---|---|
| B1 | Chart 11 lead-in promised a "schedule" point | "Four things in the data argue against him." |
| B2 | "Stayed ... this summer" lost its anchor | Per ruling, exactly: "Meanwhile he has put together the best-rated league season of his career." (no new numbers) |
| B3 | Chart 09 alt text not updated | "across his last three Eredivisie seasons, 2024/25 to 2026/27" |
| B4 | Unit inconsistency | "4.60 shots a game" -> "4.60 shots per 90" |
| B5 | Comma splice in kick-off audit | "Groningen have conceded 33 in his games; after each one they kick off, and a striker touches the ball at nearly every kick-off." |
| B6 | "the other bright zone" had no referent | "But the brightest zone after the centre circle is in the left half-space short of the box" |
