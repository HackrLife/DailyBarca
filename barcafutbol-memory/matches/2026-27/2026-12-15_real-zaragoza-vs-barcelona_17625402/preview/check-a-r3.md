# CHECK A, round 3 (data): Real Zaragoza v FC Barcelona preview

Checker A ran a full re-check after the writer's round-2 fixes (preview/fixes-r2.md). The raw files are the authority, and all code is my own, in `preview/checks/checker-a/`:
- c1 to c5 re-run: each output is byte-identical to round 1 (`c*.r3.out` against `c*.out`).
- c6 re-run on the thread, HTML and md (`c6.r3.out`).
- c7, the round-2 wording check, re-run (`c7.r3.out`).
- I checked positions separately, from raw positionNames.

**PNGs.** Charts 10, 12, 14 and x-14 were re-rendered; I reopened them and read every printed value. The other 14 PNGs are byte-identical to the round-2 versions I opened and verified (`png-md5-r2.txt` against `png-md5-r3.txt`: only those 4 files differ).

## What was checked

| Category | Items | Result |
|---|---|---|
| Event identity | 9 | OK: 17625402, Real Zaragoza (H) v FC Barcelona, Copa del Rey 26/27 round of 32, Tue 15 Dec 2026 20:00 UTC (21:00 Spain) |
| Tables, form, streaks | about 110 | OK |
| Team ranks, possession, goal timing | about 50 | OK |
| Zaragoza's last three, average positions | about 38 | OK |
| Player figures and per 90s | about 95 | OK |
| Jardí percentiles | 8 | OK |
| Head to head | 20 | OK |
| Barça absentees, squad | 10 | OK |
| All 18 PNGs, printed values against raw | 18 | OK |
| Press paraphrases against sweep.md | 12 | OK |
| Numbers from the press | – | none |
| "Sofascore" in body, headings, captions or alt text | HTML, draft.md, .md | 0 |
| Khelnow | HTML, draft.md, .md, thread posts | 0. The only hit is thread.md's internal header note |
| Thread | 5 posts | 359/358/328/324/296 chars, all ≤500, and they match the declared counts. 3 hashtags, all on post 5. No data-source line |
| HTML against draft.md | full text | Same body and alt text. All the new wording is present in both the HTML and the .md |

### The items you asked about

1. **Escudero 12.4.** Correct. averageX is 54.249057 against Águilas and 41.897436 at Castilla, a difference of 12.3516 units, which rounds to 12.4; ×1.05 = 12.97 m, so "about 13" is right. Sangalli: 9.7910 units rounds to 9.8; ×1.05 = 10.28 m, so "about ten metres" is right. The wrong "12.3" and "12.9 m" no longer appear in the draft or the HTML.
2. **Cancelo "listed at both right-back and left-back".** Correct. Raw positionNames = ["Right-back", "Left-back"] (positions DR, DL). Dribbled past 10 times in 702 LaLiga minutes is also correct. Source: `raw/players-profile-attributes-characteristics-seasonStatistics-offset9-8.json:items[id=138892]`.
3. **Balde "a left-back, has 132 minutes".** Correct. Raw positionNames = ["Left-back"], and minutesPlayed is 132 (LaLiga 26/27). Source: `raw/players-profile-...-offset0-9.json:items[id=997035]`.
4. **Sans 2 of 10 aerials.** Correct: aerialDuelsWon 2, aerialLost 8, aerialDuelsWonPercentage 20. Chart 12 prints "2 of 10 (20.0%)". Source: `offset0-9.json:items[id=1469468]`.
5. **Martín 19 of 30.** Correct: aerialDuelsWon 19, aerialLost 11, 63.3%. Chart 12 prints "19 of 30 (63.3%)". The new subtitle "a LaLiga defender" is consistent with raw positionNames [Centre-back, Left-back].
6. **Chart 10 "no injury flag" wording.** Correct. The subtitle reads "7 out …; no injury flag for the rest of the 32-man list", and the legend reads "No injury flag · …". The squad has 32 entries, and 7 carry an injury flag, matching the 7 in lineups.away.missingPlayers. That leaves 25 with no flag, which matches the alt text ("the other 25 with no injury flag in the data") and the copy ("No one else on the 32-man list carries an injury flag").
7. **The new form caveat.** Correct.
   - Barça's last 10 (31 Oct to 12 Dec) are 7 LaLiga and 3 Champions League matches: 10 wins, 37-9, 2 clean sheets.
   - Zaragoza's last 10 (23 Oct to 12 Dec) are 8 Primera Federación matches plus 2 Copa del Rey matches (Tudelano in round 1, Burgos in round 2): 8 wins and 2 draws, 24-3, 8 clean sheets.
   - "Against third-tier league sides plus two Copa opponents" is accurate.

Also re-checked: "how Zaragoza cope when they do". The heading "Jardí v A Full-Back" and the chart 14/x-14 title "JARDÍ v A BARÇA FULL-BACK" match the copy. The chart 14/x-14 values are unchanged and correct: 0.47, 0.39, 2.90, 2.11, 0.47; 4.87, 1.54, 0.64, 2.31, 1.28; 10 in 702.

## ERRORS

None.

## WARNINGS

- **W1. A stale internal note in chart-data.** chart-data/14-jardi-cancelo.json `side` still says "so he meets Barça's left-back". It is not printed or published, but it no longer matches the copy.
- **W2. The HTML still has no headline or standfirst.** They are only in the md. Their figures are correct.
- **W3. Rank direction is still assumed** for clean sheets, tackles, clearances and defensive contributions ("Rank 1 = most"). It is proven only for goals scored and conceded.
- **W4. "Data: Sofascore" is printed in every chart footer**, including the 4 thread images. The copy is clean. This is a house-style call.
- **W5. The make-up of Díez's possession-lost figure** ("includes failed crosses and ambitious passes") depends on how the stat is defined, which raw does not give. The raw figures are consistent with it.
- **W6. Raw internal inconsistencies, not used in the copy:** team saves (13) against Westerveld's 27; team penaltiesTaken (2) against penaltyGoals (4); team xG 14.77 against 29.48 in the standings.

## Could not be verified

Unchanged:
- Rank direction for stats other than goals scored and conceded.
- Every press item is a search snippet; none was fetched in full.
- Raw has no Zaragoza injury data.
- Burgos line-ups and incidents come from the hand-transcribed [T] file.
- The definition of possession lost.

OPEN ERRORS: 0
