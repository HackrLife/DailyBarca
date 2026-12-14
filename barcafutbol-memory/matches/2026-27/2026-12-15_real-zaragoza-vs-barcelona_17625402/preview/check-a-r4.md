# CHECK A, round 4 (data): Real Zaragoza v FC Barcelona preview

Checker A checked the two text-only edits in preview/fixes-r3.md. Raw is the authority, and all code is my own, in `preview/checks/checker-a/`.

## What was re-run

- **c2 to c5 (raw-side recomputes):** output byte-identical to round 1 (`c*.r4.out`).
- **c1:** the same values as round 1. The only diff is the key order of one printed dict ("current season matches by comp": Primera Federación 16, Copa del Rey 2). That comes from Python's set ordering, not from the data. Raw file mtimes are unchanged (all 2026-12-13 23:36 to 23:42).
- **c7 (round-2 wording figures):** byte-identical to round 3.
- **c6 (thread lengths and hashtags, Sofascore scan, HTML against md number comparison):** same results as round 3 (`c6.r4.out`).
- **PNGs:** all 18 checksums are identical to round 3 (`png-md5-r3.txt`), so the charts are unchanged, as stated.

## The two edits

1. **"Gerard Martín, also in ClaroSports' predicted side, has won 19 of his 30 aerial duels in LaLiga."** Correct.
   - Raw `players-profile-attributes-characteristics-seasonStatistics-offset9-8.json:items[id=1094827].seasonStatistics`: season "LaLiga 26/27", aerialDuelsWon 19, aerialLost 11 (19 + 11 = 30), aerialDuelsWonPercentage 63.33.
   - It matches chart 12 ("19 of 30 (63.3%)") and its alt text.
   - The follow-on line "Sans's threat is on the ground, not in the air" carries no number. It is consistent with Sans's 2 of 10 aerials (aerialDuelsWon 2, aerialLost 8) and his 5.23 box touches and 2.77 fouls won per 90.
2. **"Force those risks near halfway and the counter is on…"** No number changed. The surrounding figures are still correct: Díez 2.59 key passes per 90 (28/973×90) and 14.0 losses per 90 (151/973×90 = 13.97).

Both edits are present in draft.md, the HTML and the published .md, once each.

## Still confirmed

- **Every number:** every number in the HTML, .md, draft.md and thread matches raw. The HTML and draft body text agree; the only number differences are the md-only headline, standfirst and alt text, the same as in earlier rounds.
- **Round 3 items:** Escudero 12.4, Sangalli 9.8 and the Cancelo/Balde position wording are all still in place.
- **Khelnow and Sofascore:** Khelnow appears 0 times in the HTML, .md and draft.md. Sofascore is not named in the copy, captions or alt text.
- **Thread:** unchanged. Posts are 359/358/328/324/296 characters, all ≤500, with 3 hashtags on the last post only and no data-source line.

## ERRORS

None.

## WARNINGS (carried over, no action required)

- W1: The stale internal note in chart-data/14 (`side`: "meets Barça's left-back") is unpublished.
- W2: The HTML has no headline or standfirst.
- W3: Rank direction is proven only for goals scored and conceded.
- W4: "Data: Sofascore" is printed in chart footers. This is a house-style call.
- W5: The definition of possession lost is not in raw.
- W6: Raw contradicts itself on team saves, penalties and xG. The copy uses none of these.

OPEN ERRORS: 0
