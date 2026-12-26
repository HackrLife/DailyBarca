# Check A, round 2 (data), 27 Dec 2026 compilation

Scripts: checks/a/a1.py to a5.py. Fresh pull: run 5xMVIuLvZxJminPio, dataset c4ghKHdVd4MaJBBfF, saved in raw/fresh-statistics-3-matches-TRANSCRIBED.json.

**Result: 66 items checked (the 61 from round 1 plus 5 new), 65 pass, 1 fail. No number, chart or label needs changing.**

## Open error
1. **FAIL. "So the chances Barça allow have become a little fewer and a little worse, by somewhere between a tenth and a fifth".**
   - "A little fewer" contradicts the paragraph above: shots against went up from 7.0 to 9.0 (+29%). Only big chances fell.
   - xG is down 9%, which is just under a tenth, so it is not "between a tenth and a fifth". (That wording came from my round 1 fix.)
   - Fix: "So Barça are giving up about a fifth fewer big chances and about a tenth less in expected goals, while the scoreboard says the defence has improved by more than half."

## Fresh pull against datapoints.json (opponents, ALL period)

| Match | xG used | xG now | Big chances used / now | Shots used / now |
|---|---|---|---|---|
| Celta (away) | 1.2728 | 1.24 | 3 / 3 | 8 / 8 |
| Málaga (home) | 1.1063 | 1.11 | 3 / 3 | 7 / 7 |
| Real Sociedad (away) | 0.9031 | 0.94 | 1 / 1 | 11 / 11 |
| Atlético (away, Checker B's fresh pull) | 0.5734 | 0.57 | 1 / 1 | 10 / 10 |

Big chances and shots against did not change. xG moved again for Celta (-0.03) and Real Sociedad (+0.04), and the two nearly cancel.

| Per match | First 14 | Last 4 | Change |
|---|---|---|---|
| xG against | 1.06 | 0.96 | -9% |
| Big chances against | 2.5 | 2.0 | -20% |
| Shots against | 7.0 | 9.0 | +29% |

**Rounding.** The two-decimal match values sum to 3.86, or exactly 0.965, which would round up to 0.97. The unrounded figure is lower: the season total (18.70), the first-14 player sum (14.8524), and the exact Atlético and Málaga values put the last four at 0.9624 to 0.9631 a match. So 0.96 stands. This assumes the first-14 match values have not been revised since the mid-December pull. Do not swap the two-decimal values into datapoints.py, because the chart would then print 0.97.

## New or changed text

| Item | Recomputed | Result |
|---|---|---|
| "lowest rate of goals conceded in any month this season" | Dec 0.50; Aug 0.67, Nov 1.00, Sep 1.20, Oct 1.67 | pass |
| Celta and Málaga in the bottom four | 17th and 20th of 20 | pass |
| "a third of everything Barça have scored in the competition" | 24/71 = 33.8% | pass |
| Paris 4-2 came before the change | 20 Oct, before 2 Dec | pass |
| 2-1 win over City, "the only European test since" | 8 Dec; the only Champions League match from 2 Dec on | pass |
| "Every single midfield battle" | matches the saved quote | pass |
| xG 1.06 to 0.96: prose, alt text, chart 1, -9% | as above | pass |
| "between a tenth and a fifth", "a little fewer" | -9%, -20%, shots +29% | **fail** |

## Rest of the draft
- All other round 1 passes were re-run or re-read against the new draft and still hold.
- Chart 1: 1.14/0.50/−56%, 1.06/0.96/−9%, 2.5/2.0/−20%, 7.0/9.0/+29%. Matches the prose and alt text; the xG bars are redrawn.
- Chart 2: 71 after 18; 3.94 to 150, 3.30 to 137, 2.55 to 122. Matches the prose and alt text.
- Rodri's league home matches (including Celta and Real Sociedad) sum to his season home split for passes: 678 of 720.
- clean.md matches draft.md. No em-dashes, provider name or "according to" in the text.

## Not verified
- The Balde "blocks January exit" headline: no saved copy.
- Article claims other than Segurola's were not re-fetched by me; Checker B reports all five fetched.
