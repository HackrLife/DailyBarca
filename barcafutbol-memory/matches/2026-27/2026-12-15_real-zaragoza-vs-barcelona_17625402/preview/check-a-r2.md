# CHECK A, round 2 (data): Real Zaragoza v FC Barcelona preview

Checker A ran a full re-check after the writer's round-1 fixes (preview/fixes-r1.md). I used my own code in `preview/checks/checker-a/`:
- c1 to c5 re-run against the raw files; each output is byte-identical to round 1 (`c*.r2.out` against `c*.out`).
- c6 re-run on the current thread, HTML and md (`c6.r2.out`).
- New c7 for the round-2 wording (`c7.out`).

The raw files are the authority. I opened all 18 PNGs again: 14 in charts/ and 4 in charts-x/. The 6 re-rendered ones are 03, 06, 13, 14, x-03 and x-14, and their checksums are in `png-md5-r2.txt`.

## What was checked

| Category | Items | Result |
|---|---|---|
| Event identity | 9 | OK: 17625402, Real Zaragoza (H) v FC Barcelona, Copa del Rey 26/27 round of 32, Tue 15 Dec 2026 20:00 UTC = 21:00 Spain |
| Tables, form, streaks (incl. "ten straight wins in all competitions", "unbeaten in 17" = 15 league + 2 Copa) | about 110 | OK |
| Team ranks, possession, goal timing | about 50 | OK. New: Barça conceded **5 of 18 in 1-15** and **6 in 76-90** (LaLiga goalDistributions overall), both correct |
| Zaragoza's last three, average positions | about 38 | **1 rounding error** (E1); everything else OK |
| Player figures and per 90s | about 95 | OK. New: Cancelo **dribbled past 10 in 702** LaLiga minutes; Díez possession lost 151/973×90 = **13.97 → 14.0**; Díez key passes 2.59; Gabriel Jesus 1.32 per 90 is the **highest of the 11 Barça players pulled** (next is Gavi, 0.32); Balde 132 minutes. All correct |
| Jardí percentiles | 8 | OK (unchanged) |
| Head to head | 20 | OK. New: "86 meetings in our record, which goes back to 1969": 86 finished, the first on 1969-12-07, 54-19-13 |
| Barça absentees, squad of 32 | 10 | OK |
| Charts (all 18 PNGs reopened; printed values against raw) | 18 | All numbers OK. The re-rendered subtitles are accurate (see below) |
| Press paraphrases against sweep.md | 12 | OK (see notes) |
| Numbers from the press | – | none |
| "Sofascore" in body, headings, captions, alt text (HTML, draft.md, published .md) | 3 files | 0 mentions |
| Khelnow | 4 files | 0 in the HTML, draft.md, published .md and thread posts. The one hit is thread.md's internal header note ("Khelnow dropped"), not a post |
| Thread | 5 posts | 359/358/328/324/296 chars, all ≤500, and they match the declared counts. 3 hashtags, all on post 5. No data-source line |
| HTML against draft.md | full text | Same body text and alt text. The HTML still has no headline or standfirst (W2) |

Re-rendered chart subtitles checked:
- **03:** "First of 40 for possession, shots and key passes; 34th … 36th …". Correct.
- **x-03:** "Top three of 40 on every attacking measure shown". Correct: ranks are 1, 1, 1, 1, 1, 2, 3.
- **06:** "With more and less of the ball / 71% possession against Águilas, 46% at Castilla; Jardí wide right in both". Correct.
- **13:** "a Barça midfielder with 277 league minutes". Correct.
- **14 and x-14:** "6 goals (2 penalties) and 5 assists; wide right in his last two league games"; panel "Dribbled past 10 times in 702 min". Correct.

## ERRORS

**E1. Escudero's depth difference is rounded wrongly.**
- Location: HTML/draft.md, "How Zaragoza Play" section: "…Sangalli by 9.8 units on the data's 0-100 length scale, about ten metres on a 105-metre pitch, Escudero by **12.3**, about 13."
- Wrong value: 12.3. Correct value: **12.4**. Escudero's averageX is 54.249057 against Águilas and 41.897436 at Castilla, a difference of 12.3516 units, which rounds to 12.4. The writer subtracted the rounded values (54.2 − 41.9). The metres figure is fine: 12.35 × 1.05 = 12.97, so "about 13" stands. Sangalli is also fine: 48.440336 − 38.649351 = 9.79 → 9.8, ×1.05 = 10.28 m → "about ten metres".
- Source: `raw/zaragoza-match-16599873-lineups-averagePositions.json:items[0].averagePositions.home[player.name=Sergio Escudero].averageX` (54.249056603774) and `raw/zaragoza-match-16599841-lineups-averagePositions.json:items[0].averagePositions.away[player.name=Sergio Escudero].averageX` (41.897435897436).
- The draft's trace comment for this sentence still says "12.9 m"; the correct figure is 12.97 m. The comment is not published copy, but it should be updated along with the fix.

## WARNINGS

- **W1. Chart 10's subtitle no longer matches the softened copy.** The PNG says "the rest of the 32-man list is available". The text now says "No one else on the 32-man list carries an injury flag", and its alt text says "the other 25 available". The data supports "no injury flag" and does not show suspensions. Consider aligning the chart with the copy.
- **W2. The HTML still has no headline or standfirst.** These exist only in the md front matter and H1. Their figures were re-checked and are correct: ten straight wins in all competitions, unbeaten in 17, 12 of 31, 36th of 40.
- **W3. The composition of Díez's possession-lost figure is outside the raw data.** "That count includes failed crosses and ambitious passes" relies on how the stat is defined, which raw does not give. Raw is consistent with it: 40 failed crosses and 78 inaccurate passes within 151 possessions lost. "Nothing in the data on how many came under pressure" is accurate.
- **W4. Rank direction is still assumed** for clean sheets, tackles, clearances and defensive contributions (chart 03 note "Rank 1 = most"). It is proven only for goals scored and conceded. Unchanged from round 1.
- **W5. "Data: Sofascore" is printed in the footer of every chart PNG**, including the 4 thread images. The copy itself is clean. This is a house-style call, unchanged from round 1.
- **W6. Raw internal inconsistencies, for the record (not used in the copy).** Team saves are 13 against Westerveld's 27. Team penaltiesTaken is 2 against penaltyGoals 4. Team xG is 14.77 against 29.48 in the standings; the article correctly uses neither.
- Press notes (no action needed):
  - ClaroSports is described as "seen here only as a search summary and without positions", which matches sweep #14/#37. Its 11 Barça and 11 Zaragoza names match the sweep. "Leaves out Jardí" is correct.
  - "Hoy Aragón relayed Ibai Gómez saying … Barrachina and Tachi were injured" matches #27.
  - Cubarsí: Barça Universal says he is due to receive the Golden Boy in Turin on 14 Dec, which is a Monday, and reports differ; this matches #3 and #46. The link is the same Barça Universal URL as the academy-debuts item, which sweep #3 and #8 also share.

## Could not be verified

Unchanged from round 1:
- Rank direction for stats other than goals scored and conceded.
- Every press item is a search snippet; none was fetched in full.
- The raw data has no Zaragoza injury data.
- Burgos line-ups and incidents come from the hand-transcribed [T] file.
- The definition of the Díez possession-lost count (W3).

OPEN ERRORS: 1
