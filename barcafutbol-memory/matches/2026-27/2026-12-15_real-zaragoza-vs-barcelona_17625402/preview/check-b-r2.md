# Check B, round 2 (analysis, visuals, Dev's rules): Real Zaragoza v FC Barcelona preview

Checker B re-ran the full check after preview/fixes-r1.md, on the current .md, .html, thread.md and all 18 PNGs. Every chart was reopened, including the re-rendered 03, 06, 13, 14, x-03 and x-14. There was no new Apify pull, because the round-1 re-pull matched raw exactly and nothing in the fixes touches the data. I did not edit the article and did not commit anything.

## Round-1 errors: status

| # | Round-1 error | Status |
|---|---|---|
| E1 | Khelnow XI listed only 8 players | **Resolved.** Khelnow is gone from the article and the thread (0 mentions). ClaroSports' XI is now 11 names a side, given without positions and labelled as a search summary. |
| E2 | Gabriel Jesus "best finishing rate in the squad" | **Resolved.** Now reads "the highest goals per 90 of the eleven Barça players pulled for this preview". Checked: 5/340×90 = 1.32 is the top figure among the 11. |
| E3 | Duel charts introduced the same way | **Resolved.** Chart 14 opens on a fact (Cancelo dribbled past 10 times), chart 13 on a question, chart 12 on a fragment ("Two of ten."). No two consecutive charts in the piece now share an introduction. |
| E4 | "Read the two goal columns together." | **Resolved.** The sentence is deleted and the figures are stated directly. |
| E5 | Thread stated the venue as fact | **Resolved.** Post 5 now reads "In Zaragoza, Tuesday, 21:00 in Spain (20:00 UTC)". |

## Round-1 warnings: status

- **W1, goal-timing framing: resolved.** Barça's 5 of 18 conceded in minutes 1-15 is now acknowledged, with a reason the late block matters more (Zaragoza score 1 in 1-15). Barça's figure is marked "in LaLiga".
- **W2, cross-league caveats: resolved.** Caveats now appear for form ("each side against its own level of opposition"), possession ("Each figure is against its own league…"), goal timing ("in LaLiga"), the closing section ("each in their own league"), and thread posts 1 and 2.
- **W3, Rubén Díez: resolved.** The text now says the losses include failed crosses, that there is no pressure data, and calls him "a risk-taker, not a player who folds when pressed". The prescription "You crowd Rubén Díez" still imagines counters near halfway, but as an instruction to the coach, which is acceptable.
- **W4, "does not lose" heading: resolved.** It now reads "Against A Side Unbeaten Since August".
- **W5, stock heading: resolved.** It now reads "Before The 75th Minute: How Barça Take The Tie Away From Zaragoza".
- **W6, standfirst ambiguity: resolved.** It now says "ten straight wins in all competitions".
- **W7, chart 14 subtitle: resolved.** It now says "6 goals (2 penalties) and 5 assists; wide right in his last two league games", which matches the chart 06 data.
- **W8, chart 06 title: resolved.** "With more and less of the ball", with a new subtitle. The distances check out: 48.4 − 38.6 = 9.8 and 54.2 − 41.9 = 12.3.
- **W9, Khelnow: resolved.** It is dropped.
- **W10, ClaroSports positions: resolved.** Names are listed only, with no positions.
- **W11, availability: partly resolved.** The prose now says "No one else… carries an injury flag" and notes that reports differ on Cubarsí's Golden Boy trip, linked to the same Barça Universal URL that carries it (sweep #3). Chart 10 still says "available" (see W-R2-1).
- **W12, em-dashes:** unchanged. This is a style note only.

## New in round 2

### ERRORS

**E-R2-1. Broken pronoun reference after the possession caveat.**
- **Where:** "How Zaragoza Play", the paragraph after "On Tuesday they will."
- **Text:** "Still, one of them will have less of the ball than usual, and the evidence of how Zaragoza cope when it does is a single game."
- **Problem:** In round 1, "when it does" referred to "Something has to give". That sentence was rewritten, so "it" now has no antecedent and the sentence does not parse.
- **Fix:** "…and the evidence of how Zaragoza cope when they do is a single game", or "…when it is them".

### WARNINGS

- **W-R2-1. Chart 10 contradicts the softened prose.** The chart's subtitle says "the rest of the 32-man list is available", its legend says "Available", and its alt text says "the other 25 available". The prose now carefully says only "carries no injury flag". Suggest changing the chart to "no injury flag" wording (subtitle, legend and alt text), or accepting it as is.
- **W-R2-2. Cancelo as Barça's left-back is now unsupported.** ClaroSports' positions are gone, so nothing in the data or the cited sources places Cancelo at left-back. Gerard Martín (listed as a defender, 1,137 minutes) could also play there. The prose ("the left-back candidate with the minutes") and chart 14's title ("Jardí v Barça's left-back") rest on the writer's reading. Consider "Cancelo, if he plays on the left" or similar.
- **W-R2-3. Chart 12 subtitle calls Gerard Martín "a LaLiga centre-back".** The data lists him only as D, and the prose calls him a defender. This is minor.
- **W-R2-4. "So Sans is not a target man." follows Martín's 19 of 30.** The conclusion comes from Sans's own 2 of 10, not from Martín's record. Moving "So" next to the Sans figure, or dropping it, reads more cleanly.
- **W-R2-5. Two charts share an introduction pattern, but not consecutively.** Chart 04 ("Twelve. That is how many…") and chart 12 ("Two of ten. That is Pau Sans's record…") use the same fragment-then-"That is" construction. They are far apart, so this does not break the rule; it is noted for variety.
- **W-R2-6. "each side against its own level of opposition" is attached to the Zaragoza sentence only.** It reads slightly oddly there; it would sit better as its own clause after both sides' records.

## Full re-check summary (passed)

- **Numbers:** every number added or changed in round 2 was re-checked against raw and chart-data:
  - 5 of 18 conceded in minutes 1-15, and 6 after the 75th
  - Jesus top of the 11 pulled players on goals per 90
  - Cancelo 10 dribbled past in 702 minutes, Balde 132 minutes
  - Sans 2 of 10 aerial duels won, Martín 19 of 30
  - Díez 14.0 possession lost and 2.59 key passes per 90
  - the 9.8 and 12.3 average-position shifts
  - 86 meetings since 1969
  - ClaroSports' names, which match sweep #14 and #37
- **Charts:**
  - All 18 have the credit line "Dev Das · BarcaFutbol · @HackrLife" exactly.
  - "Data: Sofascore" is in #3a3a3a (RGB 58,58,58), bottom left on the #0d1117 background. Sofascore is never in a title, subtitle or legend, and there are no logos.
  - The X charts are all 3600x2025.
  - Nothing is clipped or overlapping.
  - Subtitles name the right season, competition and match.
  - Pitch sides are correct (lineup order: Sangalli listed first, Escudero last).
  - The x-03 subtitle "Top three of 40 on every attacking measure shown" is true (ranks 1, 1, 1, 1, 1, 2, 3).
- **Dev's rules:**
  - Sofascore appears 0 times in the .md and .html, and Khelnow 0 times.
  - There are no phrases that narrate a chart.
  - Headings are specific to this match.
  - Every required preview section is present. The predicted line-up is labelled with its outlet (ClaroSports) and says no XI is confirmed.
  - There is no score prediction and no betting.
  - There are no direct quotes. All press items are attributed paraphrases with links.
  - The cross-league caveat is stated wherever leagues are compared.
  - The piece is 2,295 words in the HTML count, inside the 2,000 to 2,500 target, with 14 charts and 14 figures.
  - Spelling and grammar across the piece and the thread are clean apart from E-R2-1.
- **Thread:**
  - 5 posts of 359, 358, 328, 324 and 296 characters, all at or under 500 and matching the stated counts.
  - No we, us or our, and no exclamation marks.
  - One emoji (🧵).
  - 3 hashtags, on the last post only.
  - The venue is no longer stated.

## Could not be verified (unchanged)

- Every press item is a snippet only: the cup format, the Ibercaja Estadio, the Herrera and Ibai Gómez paraphrases, the Barrachina and Tachi injuries, ClaroSports' XI, and Cubarsí's Golden Boy trip. Each link needs checking on the page before publishing.
- The referee is still not appointed.

OPEN ERRORS: 1
