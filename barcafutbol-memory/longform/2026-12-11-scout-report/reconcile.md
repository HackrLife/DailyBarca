# Reconcile: Gemini step, 11 Dec 2026 (round 2: chunked)

The verified body (thom-van-bergen-scout-report.md without frontmatter) was split at H2 boundaries into three chunks. Each chunk went to `gemini_rewrite` inline with the coordinator's instructions at temperature 0.5. All three calls succeeded. (The earlier single-call attempt timed out after 60 s.)

| chunk | sections | words | output | tool number_check |
|---|---|---|---|---|
| A | opening, The Need, The Screen | 860 | gemini_out_a.md | missing [], new [] |
| B | Who He Is, How He Plays, Ten Goals From 11.13 xG | 1,079 | gemini_out_b.md | missing [], new [] |
| C | The Barça Fit, The Risks, Why Not Them, One to Watch | 1,172 | gemini_out_c.md | missing ["9 ×1"], new [] |

Method: final.md starts from the verified draft.md (trace comments kept). Only Gemini sentences that are pure wording improvements were taken: no new claims, no change of meaning, every number present in the same order. Everything else stays verified. Every figure (img, alt, caption) is exactly as verified (Gemini did not alter any of them). Headings are unchanged. The .md and .html were regenerated from final.md by chart-lib/publish.py, with no trace comments.

## Accepted (6)
1. Opening: "Nobody has linked Thom van Bergen with Barcelona. This piece does not either. It asks…" -> "Nobody has linked Thom van Bergen with Barcelona, and this piece does not either. Instead, it asks…" (rhythm only)
2. Screen: "he is first for ball recoveries and for possession won in the final third, and third for xG per 90" -> "he ranks first for ball recoveries, first for possession won in the final third, and third for xG per 90" (clearer list, same facts)
3. Screen: "The one striker above him in the full pool" -> "The one striker above him for recoveries in the full pool" (adds precision; Brüls is above him only on recoveries)
4. How He Plays: "the 84th and 90th percentiles of the pool" -> "… of the pool respectively"
5. Why Not Them: "Six under-24s in the screen out-chance Van Bergen per 90 and two of them, Diakité and Ngoura, are valued lower" -> "Across the wider under-24 screen, six strikers generate more xG per 90 than Van Bergen, and two of them, Diakité and Ngoura, carry lower estimated market values" (defines "out-chance" as xG, uses the house term "estimated market value"; Gemini's dashes replaced with commas)
6. Why Not Them: "as likely to be a hot streak as a level" -> "as likely to be a hot streak as a true baseline"

## Rejected (every other Gemini change), by reason
- **Added or inflated claims:** "runaway top scorer", "single-handed haul", "well over a third of the team's output" (changes the base from goals by players to team output); "presses relentlessly … lives to shoot"; "Raphinha's blistering numbers"; "tireless runner"; "the profile of a relentless hunter immediately snaps into focus"; "pure poacher … lives exclusively on the last defender's shoulder"; "heavily inflated by kick-offs" (verified says "partly"); "requires serious lung capacity"; "his ball-striking and placement are actually upgrading the quality of his chances"; "an elite coach would drill out"; "the warning lights start flashing"; "a massive 17.17 xG", "a staggering 12.60", "squandered"; "chronic under-performer", "learning his craft"; "pure final-third devastation", "towering over"; "Van Bergen right behind at 1.42" (overstates); "a centre-forward who drops deep to link play and coughs up possession", "In a system built on high-line ball retention" (claim about Barça's system); "no spreadsheet can automatically translate"; "four warning flares … against making the leap"; "a tight game requires a physical presence to attack a high cross"; "the rarest trait in this entire dataset"; "out-of-possession pressing"; "the exact pressing profile Flick needs"; "In recruitment, contract timing matters just as much"; "zero incentive to sanction a cut-price winter exit"; "most compelling budget forward".
- **Meaning shifts:** "a winger entering his thirtieth year" (he is in it now); "logs just 22.7% of his touches" (heatmap points are not touches); "Read those centre-circle numbers with that caveat firmly in mind" (fine, but no gain); "His shot quality dips away from home, and his conversion dips even sharper" (verified B11 wording kept); "when he enters the final year of his deal" (kept checked "with one year left"); "Right now, he is putting together…" (orchestrator ruled the exact "Meanwhile…" sentence).
- **House voice / one-line beats flattened:** the fragments "Shots per 90 at the 98th percentile. xG at the 92nd…", "In a team that is not good.", "Raphinha is one.", "Not a crisis. A hole.", "Aerials first.", "Then the sample.", "Then you widen the lens." were all kept as verified.
- **Number order changed:** Stepanov "turning a modest 2.23 shots per 90 into 0.82 non-penalty goals" (reorders 0.82 / 2.23); "Across his 15 appearances, Groningen have won four…" (no gain). Verified kept.
- **Lost a number:** chunk C's tool flagged "9 ×1" missing (Gemini rewrote "Barça's No.9 slot" as "Barça No.9 shirt" and changed other sentences); not adopted.

## Number diff (verified vs final)
Numbers extracted with the regex `\d[\d,]*(?:\.\d+)?%?` after stripping trace comments, from draft.md (verified) and final.md, and from the published .md bodies before and after.
```python
verified count: 331  final count: 331
identical as multiset: True
identical in order:    True
figures identical (img+alt+caption): True 13
headings identical: True
```
