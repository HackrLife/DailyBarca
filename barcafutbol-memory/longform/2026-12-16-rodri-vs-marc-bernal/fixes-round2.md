# Fixes, round 2: Rodri vs Marc Bernal

I read check-a-r2.md and check-b-r2.md. The fixes are in draft.md, chart-lib (build.py, rb_charts.py), charts 05, 11 and 12 with their chart-data files, and derived.json. I re-exported the .md and .html, and the parity check passes. I reopened charts 05, 11 and 12 after re-rendering. **Body: 2,988 words.** Nothing was published, and git was not touched.

## 1. The tackling claim

**Verified from raw/lineups** (`statistics.totalTackle` and `wonTackle` per match). build.py now writes these to `derived.json:bernal_tackle_splits_laliga`, with per-match rows and file paths.

| Bernal, LaLiga | Matches | Minutes | Tackles | Won | Per 90 |
|---|---|---|---|---|---|
| All | 12 | 570 | 21 | 11 | 3.32 |
| Elche (23 Aug) | 1 | 80 | 8 | 1 | 9.00 |
| Without Elche | 11 | 490 | 13 | 10 | 2.39 (Rodri: 2.72) |
| As starter | 5 | 370 | 20 | 10 | 4.86 |
| Off the bench | 7 | 200 | 1 | 1 | 0.45 |

I also pulled duels and aerials from the same files.
- Duels won: 36 of his 44 came in starts. Without Elche he still wins 6.61 per 90, against Rodri's 4.95.
- Aerials won: 8 of his 9 came in starts.
- So the duel lead does not depend on Elche. The tackle lead does.

**Text changes:**
- The standfirst now says "Bernal wins more duels and more headers", not "tackles more".
- The radar paragraph now reads: "Bernal leads on tackles, a lead built mostly in one match, duels won and aerials won, and on key passes."
- The defending section now opens on Elche: 8 tackles in 80 minutes, 1 of them won. "That one afternoon carries his season tackling figure." I cut "That appetite runs through his season".
- The section heading is now "One Afternoon at Elche, and Rodri Reads the Pass First".
- The body now gives the season figure (3.32 v 2.72), then 2.39 without Elche, and says 20 of 21 tackles came in starts, with one in 200 minutes off the bench.
- The tackle-success gap (64.3% v 52.4%) is now attributed to Elche too: Bernal won 10 of his other 13.
- Pizza paragraph: "Bernal ranks first for duels won and, thanks to Elche, tackles".
- **Verdict, reworked:**
  - Rodri's paragraph drops "and his tackles" and the rating line.
  - Bernal's paragraph is now "a starter's profile in contact", backed by the duel and aerial splits. It notes the sample is five league starts.
  - The role sentence is now "a starter for matches that will be fought in duels and in the air, and a safe circulator in his own half when Barça are managing a lead, as at Málaga". I cut "the man you bring on to win the ball back".
  - The deep-block sentence now says "Bernal's duels", not "tackles and duels".
- **Chart 05:**
  - The season per-90 figures are kept.
  - The footnote adds "8 of Bernal's 21 tackles came v Elche".
  - The caption now reads: "Bernal's season tackle rate is higher, but eight of his 21 tackles came at Elche; Rodri intercepts more and recovers more loose balls."

## 2. "Opening weekend"
Now "At Elche on 23 August, Barça's first league match of the season". It is the first LaLiga match in the 23-match list.

## 3. Rating breakdown
- The text now reads: "The rating model's passing component is 0.34 for Rodri and 0.11 for Bernal; its shooting component is -0.03 and -0.34. The shooting gap is the bigger one, so the rating says as much about Bernal's finishing as his passing."
- I no longer describe these as "points of his score".
- The 7.66 rating line is removed from the verdict.

## 4. Line 115 game state
Now reads: "because he comes on around the hour, often in a match Barça are winning." The "game decided" claim is no longer stated as fact. The audit section keeps the 11-of-11 wins figure and says the score at each substitution is not in the data.

## 5. Chart 07 and 08 introductions
The chart 08 introduction is now "Rank them against the rest of the midfield and Rodri comes out best on six of fourteen measures, Bernal on two." There is no colon frame, so it no longer matches chart 07's "The consequence first:".

## 6. Kannan date
"Argued this week" is now "argued on 13 December".

## 7. Grammar
Now "Playing them together, as in the 45 minutes against Alavés, has been tried once at length."

## 8. Chart 12
- The old value is now a hollow grey ring on the row itself, with the new value as a smaller filled dot inside or beside it. Nothing is lifted off the row any more.
- Value labels are moved further out, so they clear the rings.
- The panel key now reads "grey ring: …".

## 9. Chart 11
The axis label is now "Minutes (starter's share first; order approximate)". It no longer clashes with the subtitle "not a timeline of exact substitutions".

## 10. Double pivot pairs
Now "in those games one of these two lined up in the two deeper roles beside Pedri or Gavi, judging by the lineup order." The 6-of-23 formation count stays. The named pairs remain only in the trace comment.

## Cuts to stay at or under 3,000 words
- "The detail goes phase by phase."
- "Five starts is a small base."
- "The interesting number is the small one."
- The 17.6 v 9.5 touches-per-loss sentence. Chart 02 still shows the figure.
- "Three warnings before the verdict…"
- "None of the numbers above can correct for it."
- "One more usage figure."
- "That is less than two full matches of joint football in four months."

writer-notes.md has the new standfirst and word count.
