# Check B, round 2: analysis, sources and prose (weekly compilation, 6 Dec 2026)

Checker B, independent of the writer and of checker A. I re-checked the whole revised draft.md, plus notes.md and fixes.md. I did not edit draft.md and did not commit.

**Verdict: NOT CLEARED. 0 data errors. 3 open errors: 1 analysis and 2 prose. All are one-line fixes, given below. Once they are applied, check B clears.**

## 1. Data diff against my own pull (checkb/, run zIkEQWbilE39Xg3SJ, dataset 7GakPeH4lz0rt1mcI)

- The draft has 45 trace comments, covering 46 values. Of those, 42 were unchanged from round 1 and still match.
- New numbers, all checked against checkb/:
  - Atlético hit the woodwork 2 times (Shots group, items[4] hitWoodwork, away). Matches.
  - Eric García ran 10.67 km, the next highest after Pedri's 12.24 km. Matches: no other Barça player ran more than 10.67 km, and Joan García's distance is null.
  - Raphinha played 34 minutes against Celta. Matches.
  - Lamine scored 1 goal against Atlético. Matches. The Athletic supports "second goal" and "curler".
- **Diff: 46/46 match, 0 mismatches.** Rodri's 95% (76/80) recomputed: correct.

## 2. Round-1 errors

| Error | Status |
|---|---|
| E2–E13 and all four minor points | **Closed.** Applied as specified. Each summary is fair to its article when re-read against the fetched text. |
| E1 | **Closed, with a new problem.** The new wording is my own round-1 suggestion, and it brought in an unsupported claim. See R1. |

## 3. Re-run of the full pass on the revised draft

- **Summaries:** all five are fair to the article they summarise. They are in our own words, with no article text reproduced. Quotes are word for word and attributed to the right speaker and outlet. Bylines, outlets and dates are correct, including Ara on 2 December.
- **Like for like:** the touches comparison is gone. The recoveries comparison (10 against 5) still holds per 90.
- **House rules:**
  - The text never names the data source. No betting. No banned handles.
  - Accents are correct: Barça, Martín, Fermín, Koundé, Atlético, Flick, Cubarsí, Eric García, Julián Álvarez.
  - No "VERIFIED" tags left, and no "It it".
  - Length: 2,004 words without trace comments.
  - All 5 items have a data point.
  - British spelling is consistent.
- **Headline and standfirst:** both fit. The headline is long, but the shorter option is listed in notes.md.
- **notes.md:** consistent with the draft. The date note says Spanish time; The Athletic's 05:12 UTC is 06:12 CET on 3 Dec, so that holds.

## 4. Open errors and exact fixes

**R1 (analysis). The draft says "Thirty-one clearances is not how this team usually defends."** That is a claim about Barça's normal defending. The two-match pull holds no season baseline, so nothing in the data supports it. (My round-1 suggested text introduced it.)
Fix: replace it with "Thirty-one clearances, more than twice Atlético's 14, says how Barça chose to defend." Trace the 14 to `raw/atleti_statistics.json:items[0].statistics[0].groups[5].statisticsItems[4].awayValue`. Checked: 14 matches my pull.

**R2 (prose). In the Ara section, the caveat repeats "Ara's English edition" and starts in lowercase after the full stop.**
Fix: replace `His line, in Ara's English edition: "Better to stop now than later." (from Ara's English edition, which Ara labels an unverified translation of the Catalan)` with `His line: "Better to stop now than later." (Ara's English edition, which Ara labels an unverified translation of the Catalan.)`

**R3 (prose). In the Celta section, "all the while" and "all first half" are redundant together.**
Fix: replace "And all the while Adeyemi ran at Marcos Alonso all first half." with "And Adeyemi ran at Marcos Alonso all first half."
