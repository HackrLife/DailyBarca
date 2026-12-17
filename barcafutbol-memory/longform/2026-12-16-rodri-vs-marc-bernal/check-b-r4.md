# Check B, round 4: analysis, visuals, style. Rodri vs Marc Bernal

This is Checker B's full re-check after `fixes-round3.md`. The only file I wrote is this one. Line numbers refer to `rodri-vs-marc-bernal.md`.

## What was checked

- **Files read:**
  - `fixes-round3.md`.
  - The current `.md` and `.html`.
  - The new trace comments in `draft.md`. These cover the half-time scores: Málaga 0-3 and Aston Villa 1-0 from period-1 events; Alavés is traced the same way.
- **Charts:**
  - Reopened chart 12, the only one re-rendered this round (00:09).
  - All other PNGs have the same size and timestamp as in round 3 (01 at 00:05, 05 and 11 at 00:04, the rest at 23:57), and I had already reviewed them at those versions.
- **Mechanical checks:** word count, meta lengths, MD/HTML parity, dashes, Sofascore mentions, banned phrases and handles, HTML comments.
- **Squad set re-checked for the new chart 08 intro:** compared against `data.json:barca_midfield_context_laliga_2627`, all nine players.

### Item counts

| Item | Result |
|---|---|
| Body words | **2,984**, inside 2,500-3,000 |
| Paragraphs MD = HTML | 45 = 45, 0 diffs, 0 comments, 12 figures |
| meta_title / meta_description | 49 / 148 characters, pass |
| Em/en dashes; Sofascore in text, alt, captions or meta; "the chart", "look at", "tells you", "this week"; banned handles; lists | 0 each, pass |
| Charts: credit line, "Data: Sofascore" footer, background, colours | 12/12 pass |
| Round-3 items (P1-P9) | **8 resolved, 1 not addressed (P6)** |
| New problems | 3 (Q1-Q3) |

## Round-3 items: status

| R3 | Item | Status |
|---|---|---|
| P1 | Year-on-year tackles | **Resolved.** Line 140 adds "though without Elche this season's figure is 2.39, below last season's". Line 135 now reads "it shows mainly in recoveries". The closing sentence rests on recoveries (3.28 to 4.89). Chart 12's footnote carries "Bernal's 26/27 tackles without Elche: 2.39 per 90". |
| P2 | Rating sentence | **Resolved.** Line 102 now reads "says more about Bernal's finishing than his passing". |
| P3 | Dangling "The first" | **Resolved.** Line 146 opens "Three warnings before the verdict. The first is sample size." Line 152 ("all three warnings") now has a referent. |
| P4 | Standfirst "more headers" | **Resolved.** Now "Bernal wins more duels per 90". |
| P5 | Line 35 list | **Resolved.** Now "on tackles only because of a single match at Elche; without it he trails Rodri there too". |
| P6 | Comma chain at line 102 | **Not addressed.** It still reads "Bernal ranks first for duels won and, thanks to Elche, tackles, second for fewest possessions lost per 90, and last for...". It is not in fixes-round3.md. See the fix below. |
| P7 | "One afternoon" ×3 | **Resolved.** The heading is now "Eight Tackles at Elche...". But the rewrite broke the sentence at line 62; see Q1. |
| P8 | Chart 08 intro repeats the caption | **Resolved as a repetition.** The new intro overclaims, though; see Q2. |
| P9 | Tackle success outside Elche | **Resolved.** Line 67 reads "outside Elche Bernal won 10 of 13, 77%, so the gap reverses". Verified: 10/13 = 76.9%, against Rodri's 64.3%. |

P6 fix (unchanged from round 3): "Bernal ranks first for duels won and, thanks to Elche, for tackles; second for fewest possessions lost per 90; and last for final-third passes and long balls." This adds +1 word, for a total of 2,985.

Check A's game-state item is also confirmed. Line 148 reads "in our data only for his three half-time entries", and the trace comments support it.

## New problems (Q)

**Q1. Line 62 is now ungrammatical: a run-on with no main clause for "Start".**
- It reads: "Start at Elche on 23 August, Barça's first league match of the season, Bernal made eight tackles in 80 minutes and won one of them."
- Fix (+1 word): "Start at Elche on 23 August, Barça's first league match of the season, where Bernal made eight tackles in 80 minutes and won one of them."
- Alternative (−1 word): "At Elche on 23 August, Barça's first league match of the season, Bernal made eight tackles in 80 minutes and won one of them."

**Q2. The new chart 08 intro overclaims "in the squad" (line 95).**
- It reads: "Rodri is the safest and most prolific passer in the squad".
- Two players outside the six-player set beat him on both counts in `data.json`:
  - Frenkie de Jong (298 minutes): 118.09 accurate passes per 90 against Rodri's 106.89, and 6.34 possessions lost per 90 against 7.09.
  - Brian Fariñas (145 minutes): 4.97 possessions lost per 90.
- The claim holds only within the 450-minute set. The squad/set distinction is the one the article is careful about everywhere else ("a Barça squad set, not a league percentile").
- "Against the other regular midfielders" also slightly mislabels the set, which includes Eric García.
- Fix (word-neutral): "Within the six-man set, Rodri is the safest and most prolific passer and Bernal the most frequent duel winner."

**Q3. Chart 12 footnote wording (`12-year-on-year.png`), minor.**
- The new compressed footnote ends "Rodri's row crosses leagues: context only".
- It is his whole panel, not a row, that crosses leagues. Line 142 of the article correctly says "his panel".
- Fix: "Rodri's panel crosses leagues: context only."
- Otherwise chart 12 is correct:
  - The rings and dots sit on their rows.
  - The labels clear the rings.
  - The footnote fits without clipping.
  - The Elche note is present.
  - Credit and footer are correct.

## Carried minor observations (no action required)

- Caption 2 (line 38) and the radar itself still list tackles among Bernal's leads with no Elche note. The paragraph just before the chart (line 35) now carries the caveat, so a reader sees it first. This is acceptable.
- Line 158 keeps "more headers per 90". It is qualified by per 90 and backed by "8 of his 9 aerials", so it is fine in the body.
- The opening now ends "Barça won 6-0." after the cut. The transition into "Three days later... the roles flipped" still works.

## Could not be verified

- That 23 August was LaLiga matchday 1. The data starts there.
- The Aston Villa half-time score, 1-0. I relied on the trace comment, which points to `raw/ucl2627-season-ratings-lastmatches.json` event 16938783, and did not open that file.
- The data provider's definition of a won tackle.
- The original sources behind the relayed quotes.
