# Check B, round 3: analysis, visuals, style. Rodri vs Marc Bernal

This is Checker B's full re-check after `fixes-round2.md`. The only file I wrote is this one. Line numbers refer to `rodri-vs-marc-bernal.md` as it stands now.

## What was checked

- **Files read:** `fixes-round2.md`, the current `.md` (all 164 lines) and `.html`, `derived.json:bernal_tackle_splits_laliga` (every per-match row), and chart-data 05 and 12.
- **Charts:** I reopened all 12 PNGs, including 05, 11 and 12. For 03, 04 and 06 I also confirmed the files are unchanged since round 2 (same size and timestamp).
- **Recomputed from the per-match rows:**

| Bernal, LaLiga | Minutes | Tackles | Won | Duels won | Aerials won |
|---|---|---|---|---|---|
| Starts | 370 | 20 | 10 | 36 | 8 |
| Off the bench | 200 | 1 | 1 | 8 | 1 |
| Elche | 80 | 8 | 1 | 8 | 0 |

  - Without Elche: 2.39 tackles per 90, 6.61 duels won per 90, and 10 of 13 tackles won (77%).
  - Season: 21 tackles with 11 won (52.4%), and 44 duels won (6.95 per 90).
  - Every figure in the new prose matches these.
- **Mechanical checks:** word count, meta lengths, MD/HTML parity, dashes, Sofascore mentions, banned phrases and handles, accents.

### Item counts

| Item | Result |
|---|---|
| Body words | **2,988**: inside 2,500-3,000 |
| Body paragraphs MD = HTML | 45 = 45, 0 diffs, 0 comments, 12 figures |
| meta_title / meta_description | 49 / 148 characters: pass |
| Em/en dashes, Sofascore in text/alt/captions/meta, "the chart", "look at", "tells you", "this week", "opening weekend", banned handles, lists | 0 each: pass |
| Charts: credit line, small #3a3a3a "Data: Sofascore", solid #0d1117 background, colours | 12/12 pass |
| Round-2 items checked (N1-N11 plus the double-pivot wording) | 12: **11 resolved, 1 partly resolved** |
| New problems found | 9 (P1-P9) |

## Round-2 items: status

| R2 | Item | Status |
|---|---|---|
| N1 | Tackling claim | **Partly resolved.** The defending section (lines 60-67), the caption and footnote of chart 05, the radar paragraph and the pizza paragraph now carry the Elche caveat, and every figure is correct. But the year-on-year section (line 140) and chart 12 still present Bernal's tackle rise as real. See P1. |
| N2 | Verdict role ("bring on to win the ball back") | **Resolved.** Line 160 now reads "a starter for matches that will be fought in duels and in the air". Line 158 is backed by the start and bench split (36 of 44 duels won, 8 of 9 aerials won in starts, both verified). |
| N3 | "Opening weekend" | **Resolved.** Now "At Elche on 23 August, Barça's first league match of the season". This is the first LaLiga match in the 23-match list. The claim that it was the club's first league match of the season rests on the data starting there, which I accept. |
| N4 | Rating breakdown | **Resolved in direction.** The rating line is gone from the verdict. The wording at line 102 is now internally inconsistent; see P2. |
| N5 | Chart 07 and 08 intros | **Resolved.** Line 84 is "The consequence first: ..." and line 95 is "Rank them against the rest of the midfield ...". The constructions now differ. Minor redundancy remains; see P8. |
| N6 | Game state at line 115 | **Resolved.** Now "often in a match Barça are winning". |
| N7 | "This week" | **Resolved.** Now "on 13 December". |
| N8 | Grammar at line 160 | **Resolved.** Now "Playing them together ... has been tried". |
| N9 | Word headroom | **Resolved.** 2,988 words after the cuts. One cut created P3. |
| N10 | Chart 12 dots | **Resolved.** Last season's value is now a hollow grey ring on the row and this season's a filled dot. Nothing floats off its row, and the labels clear the rings. |
| N11 | Chart 11 axis label | **Resolved.** The label is now "Minutes (starter's share first; order approximate)", consistent with the subtitle. |
| R1 A7 | Double pivot | **Resolved.** Line 129 now reads "one of these two lined up in the two deeper roles beside Pedri or Gavi, judging by the lineup order". The trace comment lists the six pairs. |

## New problems (P)

**P1. The year-on-year tackle rise depends on Elche (line 140, chart 12 `12-year-on-year.png`, caption line 138).**
- Line 140 says "his tackles from 2.94 to 3.32". It concludes "He has become more aggressive...", and line 135 calls the change "mostly defensive".
- Without Elche, this season's rate is 2.39, which is *below* last season's 2.94. The rise exists only because of the Elche match.
- Chart 12's Bernal "Tackles" row shows 2.94 to 3.32 with no note.
- This contradicts the article's own Elche finding four sections earlier.

Fix (word-neutral): replace "and his tackles from 2.94 to 3.32" with "and his tackles from 2.94 to 3.32, though only because of Elche". Add "Bernal's 26/27 tackles include 8 at Elche (2.39 per 90 without)" to the chart 12 footnote.

**P2. The rating sentence contradicts itself (line 102).**
- The sentence says "The shooting gap is the bigger one, so the rating says as much about Bernal's finishing as his passing."
- The shooting gap (0.31) is bigger than the passing gap (0.23), so the rating says *more* about his finishing, not "as much".

Fix: "...so the rating says more about Bernal's finishing than his passing."

**P3. The cut warning frame leaves "The first" dangling (lines 146 and 152).**
- "Three warnings before the verdict..." was cut, so the section now opens "The first is sample size."
- Line 152 still refers to "all three warnings", which the text no longer introduces as warnings.

Fix (+2 words, total 2,990): open line 146 with "Three warnings. The first is sample size." Or change line 152 to "all three caveats" and the opening to "The first caveat is sample size." (+1).

**P4. The standfirst promotes a nine-header sample (frontmatter subtitle).**
- "Bernal wins more duels and more headers."
- Bernal has won 9 aerials to Rodri's 11. He leads only per 90, on 15 contested, and line 78 itself calls this "a handful of headers each".
- The standfirst's earlier clause is a rate, but "more headers" reads as a count, which is wrong.

Fix: "Bernal wins more duels per 90." The standfirst is not counted in the body.

**P5. The radar paragraph's list is ambiguous and understates the Elche effect (line 35).**
- The sentence is "Bernal leads on tackles, a lead built mostly in one match, duels won and aerials won, and on key passes".
- The comma list makes "a lead built mostly in one match" read as a list item.
- "Mostly" is too soft: without Elche he trails Rodri on tackles.

Fix (word-neutral): "Bernal leads on duels won, aerials won and key passes, and on tackles only because of one match."

**P6. The comma chain in the pizza paragraph (line 102).**
- "Bernal ranks first for duels won and, thanks to Elche, tackles, second for fewest possessions lost per 90, and last for..."

Fix: "Bernal ranks first for duels won and, thanks to Elche, for tackles; second for fewest possessions lost per 90; and last for final-third passes and long balls."

**P7. "One afternoon" appears three times in a row (heading at line 60, and twice at line 62).**
- Heading: "One Afternoon at Elche"; line 62: "Start with one afternoon." and "That one afternoon carries..."

Fix: cut "Start with one afternoon." (-4 words; this offsets P3).

**P8. The chart 08 intro repeats its caption (line 95 and caption line 98).**
- Intro: "Rodri comes out best on six of fourteen measures, Bernal on two."
- Caption: "Rodri tops the squad on six of fourteen measures; Bernal tops it on two."
- The chart is introduced by the exact claim it then captions.

Fix: change the caption to state the qualifier rather than the claim: "Bernal's two are duels won and tackles, the second on the strength of Elche. Percentiles within a six-player Barça set, LaLiga 2026/27 to 12 Dec."

**P9. Bernal's tackle success outside Elche is left for the reader to compute (line 67).**
- The line says "that gap is Elche too: Bernal won 10 of his other 13."
- 10 of 13 is 77%, *above* Rodri's 64.3%, so the gap reverses rather than just disappears.
- Charts 02, 05 and 08 still show Rodri ahead on tackle success without that note. This is a minor gap between charts and prose.

Fix (+3 words): "...Bernal won 10 of his other 13, 77%." Optionally add "(77% without Elche)" to chart 05's footnote.

## Charts reopened (all 12)

- **05:**
  - Footnote now reads "8 of Bernal's 21 tackles came v Elche"; caption carries the caveat.
  - Bars, colours and subtitle are correct.
  - Not an error: the chart still shows season values only, which is honest because it is labelled.
- **11:** The axis label is fixed. Starter-first order is verified against chart-data (Bernal first for Athletic, Rayo and PSG), with no clipping. The legend sits below the axes.
- **12:**
  - Rings and dots sit on their rows; nothing floats.
  - The panel key reads "grey ring: ...", and the aerials footnote is present.
  - Bernal's tackles row is the P1 issue.
- **01:** Re-rendered, with no visible change from round 2 ("unused" cells correct).
- **02, 03, 04, 06, 07, 08, 09, 10:** Unchanged since round 2 and still correct. Charts 02 and 08 show Bernal's tackle lead without the Elche note; the prose and caption fixes in P5 and P8 cover it.

## Could not be verified

- That 23 Aug at Elche was LaLiga matchday 1. The data starts there; there is no external schedule source.
- The data provider's definition of a "won" tackle. Elche shows 8 tackles with 1 won, yet 8 duels won in the same match. A reader may find "won one of them" odd next to 8 duels won, and the article does not define a won tackle.
- That the 4-2-3-1 "deeper roles" pairing, inferred from lineup order, matches on-pitch roles.
- The original sources behind the relayed quotes (unchanged from earlier rounds).
