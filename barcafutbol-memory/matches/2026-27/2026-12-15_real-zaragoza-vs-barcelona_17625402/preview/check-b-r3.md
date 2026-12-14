# Check B, round 3 (analysis, visuals, Dev's rules, grammar): Real Zaragoza v FC Barcelona preview

Checker B re-ran the full check after preview/fixes-r2.md. It covered the current .md, .html and thread.md, and all 18 PNGs. Every chart was reopened, including the re-rendered 10, 12, 14 and x-14. There was no new Apify pull: none of the fixes touch the data, and round 1's re-pull matched raw exactly. I did not edit the article and did not commit anything.

## Round-2 items: status

| Item | Status |
|---|---|
| **E-R2-1** "when it does" (no antecedent) | **Resolved.** Now "how Zaragoza cope when they do", which parses. |
| W-R2-1 Chart 10 "available" | **Resolved.** The subtitle now reads "no injury flag for the rest of the 32-man list", both legend entries say "No injury flag · …", and the alt text says "with no injury flag in the data". The chart matches the prose. |
| W-R2-2 Cancelo as left-back | **Resolved.** The prose now says Cancelo is listed at both right-back and left-back. I checked raw positionNames: Cancelo is ['Right-back','Left-back'] and Balde is ['Left-back']. The heading, chart 14 and x-14 now read "Jardí v A (Barça) Full-Back". Note that Gerard Martín is also listed as Left-back, which fits "whoever plays left-back". |
| W-R2-3 Chart 12 "centre-back" | **Resolved.** It now says "a LaLiga defender". |
| W-R2-4 "So Sans is not a target man" | **Resolved.** The conclusion now follows Sans's own 2 of 10. |
| W-R2-5 repeated "That is" opener | **Resolved.** The chart 12 intro no longer uses it, and only chart 04 keeps "Twelve. That is how many…". |
| W-R2-6 form caveat attached to Zaragoza only | **Resolved.** "Each run came against its own level of opposition", followed by the opposition for each side. Both are accurate: Barça's last ten were LaLiga and Champions League, Zaragoza's were 8 league games plus 2 Copa. |
| Escudero distance | 54.249 − 41.897 = 12.35, so "12.4, about 13" is correct, and Sangalli's 9.8 is also correct. |

## New in round 3

### ERRORS

**E-R3-1. "Crosses into Sans are unlikely to work" overreaches and turns the duel into a contest.**
- **Where:** "Three Duels", the sentence after chart 12: "Gerard Martín, also in ClaroSports' predicted side, has won 19 of 30. Crosses into Sans are unlikely to work; Martín's job is to stay on his feet near the area."
- **Problem 1:** It predicts the outcome of crosses from 10 third-tier aerial duels set against a LaLiga defender's 30.
- **Problem 2:** The section's own caveat says "Read each pair as two profiles, not a contest", and chart 12's note says "read each panel on its own". This sentence does the opposite, and it is new in this round.
- **Fix:** Drop the prediction, or make it a profile statement. For example: "Gerard Martín, also in ClaroSports' predicted side, has won 19 of his 30 aerial duels in LaLiga. Sans's threat is on the ground, not in the air; Martín's job is to stay on his feet near the area."
- **Same sentence, wording:** "has won 19 of 30" also lacks its noun, because "aerial duels" last appeared before the chart. Adding "aerial duels" fixes both.

### WARNINGS

- **W-R3-1. "Make every one of those risky near halfway" is awkward.** This is carried over unchanged from round 2, in "Before The 75th Minute". It means "make him take those risks near halfway". Consider "Force those risks near halfway and the counter is on…". This is style only, not grammar.
- **W-R3-2. Two charts open with a question, but they are not consecutive.** Chart 03 opens with "What does a third-tier leader look like…?" and chart 13 with "Who wins the middle…?". They are far apart, so the rule holds.

## Full re-check (passed)

- **Chart introductions:**
  - 01: the Ibercaja/format paragraph
  - 02: the "17 matches" line
  - 03: question
  - 06: possession paragraph
  - 05: positions paragraph
  - 04: "Twelve." fragment
  - 07: "Start with the man on the right."
  - 08: "The set is ten teammates…"
  - 10: "The absentee list is long."
  - 09: the rotation reports
  - 11: "The last time these two met…"
  - 14: the Cancelo fact
  - 13: question
  - 12: the Sans statement

  No two consecutive charts are introduced the same way, and no sentence narrates a chart.
- **Headings:** all are specific to this match. Three Duels now reads "Jardí v A Full-Back, Díez v Gavi, Sans v Gerard Martín".
- **Required preview sections:** all are present. The predicted XI is labelled ClaroSports, and the piece says no XI is confirmed.
- **Cross-league caveats:** present on form, possession, goal timing, the duels (prose, subtitles and notes), the close, and thread posts 1 to 3.
- **Overreach:** none other than E-R3-1. There is no score prediction, no betting and no direct quotes, and Khelnow appears 0 times.
- **Counts:** 2,321 words in the HTML count, inside the 2,000 to 2,500 target. There are 14 figures, and Sofascore appears 0 times in the .html and .md.
- **Charts, all 18 reopened:**
  - The credit line "Dev Das · BarcaFutbol · @HackrLife" is exact everywhere.
  - "Data: Sofascore" is in #3a3a3a (58,58,58), bottom left, on every chart, including the four re-rendered ones. There are no logos, and Sofascore is not in any title, subtitle or legend.
  - The X charts are 3600x2025, x-14 included.
  - Nothing is clipped or overlapping.
  - Subtitles name the right season and competition.
  - Chart 06's pitch sides are correct.
- **Thread:** unchanged and still passes.
  - 5 posts of 359, 358, 328, 324 and 296 characters, all at or under 500.
  - No we, us or our, no exclamation marks, and one emoji.
  - 3 hashtags, on the last post only.
  - No venue is stated as fact.
  - Post 3 ("wide right in his last two league games") matches the chart and the data.
- **Spelling and grammar:** the whole piece and the thread were reread. They are clean apart from E-R3-1's missing noun and the W-R3-1 style point.

## Could not be verified (unchanged)

- Every press item is a snippet only: the format, the Ibercaja Estadio, the Herrera and Ibai Gómez paraphrases, the Barrachina and Tachi injuries, ClaroSports' XI, and Cubarsí's Golden Boy trip. Each link needs checking on the page before publishing.
- The referee had still not been appointed at the last pull.

OPEN ERRORS: 1
