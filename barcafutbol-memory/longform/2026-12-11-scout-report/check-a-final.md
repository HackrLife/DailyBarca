# Check A, final pass (data): Thom van Bergen scout report

Checker A, independent of the writer. 11 Dec 2026. Target: the shipping file `thom-van-bergen-scout-report.html`, regenerated from final.md after the Gemini reconcile (six accepted wording changes, listed in reconcile.md).

Method:
- `checks/checker-a/recompute.py` re-run from `raw/` only; raw is unchanged since round 1.
- `checks/checker-a/chartdata_r2.py` re-run: 337 chart-data fields, 0 mismatches.
- `checks/checker-a/drift.py` run twice:
  - final.md v HTML: no drift, 313 numbers identical in order.
  - draft.md (pre-Gemini) v HTML: the only differences are the six accepted sentences. Every number is unchanged in value and order.
- Full HTML text read line by line (dump: `checks/checker-a/final_text.txt`). Every number token was checked against the items below.
- Text edits made after round 2 were also checked:
  - "4.60 shots per 90"
  - the heatmap "brightest zone after the centre circle"
  - the kick-off line
  - "Four things in the data argue against him."
  - "Meanwhile he has put together…"
  - the chart 09 alt text
- Figures: all 13 PNGs still carry the 10 Dec 23:59 build that was opened and read in round 2. The img/alt/caption markup in the HTML is identical to final.md and to the verified draft.

Rows marked **Changed (n)** are the six reconcile sentences, checked in full for meaning and scope.

Raw shorthand as in check-a.md.

## A. Headline, standfirst, opening

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 1 | 5.48 recoveries per 90 (standfirst) | .md subtitle | TS Groningen, ballRecovery 81 ×90/1330 | 5.481 | PASS |
| 2 | Raphinha turns 30 "on Monday" | P1, close | SQ dateOfBirthTimestamp → 1996-12-14 | 14 Dec 2026 = Monday | PASS |
| 3 | 21 LaLiga goals | P1 | LL 831005 goals | 21 | PASS |
| 4 | 1,117 minutes | P1 | LL minutesPlayed | 1117 | PASS |
| 5 | four penalties | P1 | LL penaltyGoals | 4 | PASS |
| 6 | 15.45 xG | P1 | LL expectedGoals 15.4488 | 15.45 | PASS |
| 7 | 59 league goals by Barça players | P1 | LL sum of goals, 25 players | 59 | PASS |
| 8 | "more than a third" | P1 | 21/59 | 35.6% | PASS |
| 9 | "top scorer by a distance" | P1 | LL | 21 v Lamine Yamal 12 | PASS |
| 10 | Raphinha LW + ST tag | P2 | SQ positionsDetailed | ["LW","ST"] | PASS |
| 11 | 22-year-old "is expected to lead the line" v Feyenoord, day before birthday; "On Sunday" | P2, close | CR lastMatches: 2026-12-13 13:30Z Groningen v Feyenoord R16 notstarted | 13 Dec 2026 = Sunday | PASS |
| 12a | **Changed (1):** "Nobody has linked Thom van Bergen with Barcelona, and this piece does not either. Instead, it asks…" | text | sweep.md "Barça link: none found" | rhythm only, same claim | PASS |
| 12 | Hansi Flick | P3 | SQ manager "Hans-Dieter Flick" | match | PASS |

## B. The Need (+ chart 01)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 13 | Four players listed as strikers | text, chart 01 | SQ positionsDetailed ∋ ST | Abdelkarim, Jesus, Gistau, Raphinha = 4 | PASS |
| 14 | Jesus 29 | text, chart 01 | SQ DOB 1997-04-03 | 29 on 11 Dec | PASS |
| 15 | Jesus contract to June 2029 | text | SQ contractUntilTimestamp | 2029-06-30 | PASS |
| 16 | Jesus 308 LaLiga minutes | text, charts 01/06/10 | LL 794839 | 308 | PASS |
| 17 | 3 starts of 9 appearances | text | LL matchesStarted/appearances | 3 / 9 | PASS |
| 18 | Other two are 18 | text, chart 01 | SQ DOB 2008-01-01, 2008-03-08 | 18, 18 | PASS |
| 19 | Abdelkarim 17 league minutes | text, chart 01 | LL 1961596 | 17 | PASS |
| 20 | Thigh injury, out until 10 January | text | MAL away.missingPlayers | Thigh Injury, 2027-01-10 | PASS |
| 21 | Gistau none | text, chart 01 | LL (absent) | 0 min | PASS |
| 22 | "started three league games" | text | LL | 3 | PASS |
| 22a | Chart 01 recoloured: Raphinha label "1,117" | PNG | LL | 1,117 | PASS |
| 23 | Caption: others 325 min, 3 goals | chart 01 caption | 308+17+0; 3+0+0 | 325; 3 | PASS |
| 24 | Jesus 1.88 league xG | text, chart 01 | LL 1.8793 | 1.88 | PASS |
| 25 | Jesus profile, one strength High pressing | text | SL 794839 strengths | ["High pressing"] | PASS |
| 26 | Chart 01 bars: 1,117/308/17/0; 21/3/0/0; 15.45/1.88/0.00/0.00; ages 29/29/18/18 | PNG | LL, SQ | match | PASS |

## C. The Screen (+ charts 02, 03)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 27 | 90 top-flight clubs | text, chart 02 | TS | 90 | PASS |
| 28 | 133 strikers 600+ min | text, charts 02/03/05/07/11 | TS | 133 | PASS |
| 29 | By league 26/18/27/21/19/22 | draft comment | TS + feeder-leagues-teams | Ere 26, POR 18, BEL 27, AUT 21, SUI 19, DEN 22 | PASS |
| 30 | 77 cleared bar (xG ≥ 0.40 or npG ≥ 0.50 per 90) | text, chart 02 | TS | 77 | PASS |
| 31 | Ages checked only for those 77 | text, chart 02 | AGE (26+25+26) | 77 IDs = exactly the 77 bar-clearers | PASS |
| 32 | 34 aged 18-23 | text, charts 02/13 | AGE age field | 34 | PASS |
| 33 | Five shortlisted, one pick | text, chart 02 | — | 5 / 1 | PASS |
| 34 | "the same per-match data, down to how far a player runs, exists for all six" | text | TS kilometersCoveredPer90 | 133/133 have it | PASS |
| 35 | Only striker with ≥0.60 xG & ≥3.50 rec per 90 | text | TS | ["Thom van Bergen"] | PASS |
| 36 | 5.48 recoveries | text, captions | 81×90/1330 | 5.481 | PASS |
| 37 | Rank 2nd of 133 | text | TS | 2 (Brüls 1st) | PASS |
| 38 | Pool median 2.47; "more than double" | text | TS | 2.467; ratio 2.22 | PASS |
| 39 | 26 Eredivisie strikers | text | TS | 26 | PASS |
| 40 | **Changed (2):** "of the 26 Eredivisie strikers in the pool, he ranks first for ball recoveries, first for possession won in the final third, and third for xG per 90" | text | TS, Eredivisie subset | 1, 1, 3 among the 26. The set is explicitly the 26 Eredivisie strikers (not the 133, where he is 2nd for recoveries, and not the 34 under-24s, where he is 7th for xG). Scope clear and correct | PASS |
| 41 | **Changed (3):** "The one striker above him for recoveries in the full pool, Beveren's Christian Brüls, produces 0.04 xG per 90" | text | TS bel-o10 (SK Beveren, Pro League) | Brüls is the only one above VB on recoveries/90 in the 133 (5.506 v 5.481); xG 0.044 | PASS |
| 42 | Chart 03 caption: "5.48 ball recoveries and 0.75 xG per 90" | caption | TS | 5.481 / 0.753 | PASS |
| 43 | Chart 03 caption "sits alone in the top right"; alt "isolated in the top right, the only striker high on both axes" | caption, alt | TS | only striker with xG ≥ 0.60 and rec ≥ 3.50; nobody else above both medians that far right | PASS (R1 error fixed) |
| 44 | Chart 03 points: VB (5.48,0.75), Diakité (2.54,1.10), Tresoldi (2.55,0.91), Ngoura (3.28,0.79), Stepanov (2.82,0.65); medians 2.47 / 0.43 | PNG | TS | match | PASS |
| 45 | Chart 02 funnel 133/77/34/5/1, "90 clubs read" | PNG | TS, AGE | match | PASS |

## D. Who He Is (+ chart 04)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 46 | Born 6 Jan 2004, 22, turns 23 next month | text | SL dateOfBirth | 2004-01-06; 22; 6 Jan 2027 | PASS |
| 47 | 180cm | text | SL height | 180 | PASS |
| 48 | Right-footed | text | SL preferredFoot | Right | PASS |
| 49 | ST and AM | text | SL positions | ["ST","AM"] | PASS |
| 50 | Contract 30 June 2028 | text (x2) | SL contractUntil | 2028-06-30 | PASS |
| 51 | €7.2m | text, charts 12/13 | SL marketValue | 7,200,000 | PASS |
| 52 | Strengths Positioning, Anchor play, High pressing; weakness Ball control | text | SL | match | PASS |
| 53 | Eerste Divisie nine goals in 2,473 min, three seasons ago | text | CR 23/24 Eerste Divisie | 9 / 2473 | PASS |
| 54 | Two Eredivisie seasons of 34 apps | text | CR 24/25, 25/26 | 34, 34 | PASS |
| 55 | 10 goals, three assists, 15 starts, 1,330 min | text | SL seasonStatistics | 10/3/15/1330 | PASS |
| 56 | Team stats = profile season stats (league-only check) | — | TS v SL | min, xG, goals, rec, shots identical | PASS |
| 57 | 7.56 rating | text, charts | SL rating | 7.56 | PASS |
| 58 | Rating 3rd in pool | text | TS | 3 | PASS |
| 59 | Rating 1st among 34 under-24s | text | TS + AGE | 1 | PASS |
| 60 | Groningen W4 D5 L6 in his 15 games | text | CR seasonRatings scores | 4-5-6 | PASS |
| 61 | Scored 32, conceded 33 | text (x3) | CR | 32 / 33 | PASS |
| 62 | "scored 31.3% of those goals" | text | 10/32 | 31.25 → 31.3 (half-up) | PASS (R1 error fixed) |
| 63 | Involved in 40.6% | text | 13/32 | 40.625 → 40.6 | PASS |
| 64 | Four games at 8.5+ | caption, chart 04 | CR | R2 8.9, R7 8.8, R12 8.5, R14 8.6 | PASS |
| 65 | 8.9 in 4-1 at ADO | text, chart 04 | CR R2 away 4-1 W | match | PASS |
| 66 | 8.5 in 4-3 loss at AZ | text, caption | CR R12 away 3-4 L | match | PASS |
| 67 | 6.5 in 5-1 loss at PSV | text | CR R3 away 1-5 | match | PASS |
| 68 | 6.8 at Telstar last week | text | CR R15 2026-12-04, 1-1 | match | PASS |
| 69 | Chart 04: all 15 ratings, opponents, H/A and scores | PNG | CR | all 15 match (7.7, 8.9, 6.5, 6.8, 7.8, 6.9, 8.8, 7.3, 7.5, 7.5, 7.1, 8.5, 6.7, 8.6, 6.8) | PASS |
| 70 | Chart 04 "side that has won four", avg 7.56, 15 apps, 1,330 min | PNG | CR, SL | match | PASS |

## E. How He Plays (+ charts 05, 06, 07)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 71 | Shots/90 98th pct | text | TS (68×90/1330 = 4.602) | 98.48 → 98 | PASS |
| 72 | xG/90 92nd | text | TS | 92.42 | PASS |
| 73 | Poss. won final third 99th | text | TS | 99.24 | PASS |
| 74 | Recoveries 99th | text | TS | 99.24 | PASS |
| 75 | Ground duels 91st (52.9%) | text, chart 11 | TS | 90.91; 52.90 | PASS |
| 76 | Band: 1st shots, 1st recoveries, 1st poss. won | text | TS + AGE | 1, 1, 1 | PASS |
| 77 | Ten of twelve slices ≥70th; aerials 20th | caption | TS | only keyPasses 53.8 and aerial 20.5 below 70 | PASS |
| 78 | Pizza values: 0.61, 0.75, 4.60, 7.04, 0.14, 1.29, 79.7, 1.42, 5.48, 52.9, 30.5, 7.56; colour bands (key passes blue 50-69, aerial grey <50, rest ≥70) | PNG | TS | all match | PASS |
| 79 | All ten goals inside the box | text, chart 08 | SL goalsFromInside 10 / Outside 0 | match | PASS |
| 80 | 30.4% of heatmap points in own half (876 points) | text | HM VB, count-weighted x<50 | 266/876 = 30.37% | PASS |
| 80a | "the brightest zone after the centre circle is in the left half-space short of the box" | text | HM VB, Gaussian-smoothed density (σ=6) | peaks: centre circle 57.4; next is the left half-space (x68,y66) at 55.3; then the right half-space (x66,y36) at 51.4 | PASS |
| 80b | Caption 06: touches run back to both half-spaces and centre circle; Jesus fewer touches and leans left | caption | HM | VB peaks both half-spaces; Jesus top peak (x70,y66) = left side; 181 v 876 points | PASS |
| 80c | Kick-off audit: "conceded 33 in his games; after each one they kick off" | text | CR | 33 | PASS |
| 81 | Jesus 181 points, 22.7% | text | HM 794839 | 181; 22.65% | PASS |
| 82 | Heatmap: brightest zone left half-space short of box; centre-circle hot spot; penalty-spot hot spot; Jesus fewer touches, similar left lean | PNG, caption | HM | consistent with PNG | PASS |
| 83 | Chart 06 subtitle: VB 15 matches; Jesus 9 matches, 308 min | PNG | HM matches, LL | 15; 9; 308 | PASS |
| 84 | 10.61 km per 90 | text | SL kilometersCoveredPer90 10.614 | 10.61 | PASS |
| 85 | 16.7 sprints | text | SL numberOfSprintsPer90 16.699 | 16.7 | PASS |
| 86 | **Changed (4):** "10.61km per 90 with 16.7 sprints, the 84th and 90th percentiles of the pool respectively" | text | TS (all 133 tracked) | km 84.09 → 84th, sprints 90.15 → 90th; the order matches "respectively" | PASS |
| 87 | 1,245 tracked minutes of 1,330 | caption, chart 07 | 146.83 / 10.614 × 90 | 1245.0 | PASS |
| 88 | Chart 07: VB (10.61, 16.70) upper right; medians 10.07 / 11.85 | PNG | TS | match | PASS |
| 89 | "4.60 shots per 90" | text | TS | 4.602 | PASS |
| 90 | Top speed 34.41 km/h | text | SL topSpeed | 34.41 | PASS |
| 91 | Fouled 38 times, about two and a half times per 90 | text | SL wasFouled | 38; 2.57/90 | PASS |

## F. The Finishing Question (+ charts 08, 09)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 92 | Ten goals from 11.13 xG | text, caption, chart 08 | SL 11.1283 | 11.13 | PASS |
| 93 | 31 of 68 on target | caption, chart 08 | SL | 31 / 68 | PASS |
| 94 | 51 from inside the box; 17 outside | caption, text, chart 08 | SL | 51 / 17 | PASS |
| 95 | Off target 20, blocked 17 (chart 08) | PNG | SL | 20 / 17 (31+20+17 = 68) | PASS |
| 96 | 12.23 xG on target | text, chart 08 | SL 12.2324 | 12.23 | PASS |
| 97 | Non-pen goals 9; two penalties, one scored | chart 08 | SL | 9; 2 taken, 1 scored | PASS |
| 98 | 4 left, 6 right, 0 headed | text | SL | 4/6/0 | PASS |
| 99 | Hit woodwork twice | text | SL hitWoodwork | 2 | PASS |
| 100 | 0.16 xG per shot | text | 11.1283/68 | 0.164 | PASS |
| 101 | Three in four inside box | text | 51/68 | 75.0% | PASS |
| 102 | xG/90 0.30 → 0.52 → 0.75 | caption, chart 09 | CR Eredivisie 24/25, 25/26, 26/27 | 0.300, 0.519, 0.753 | PASS |
| 103 | Goals below xG all three seasons, 8.17 in 25/26; caption "2024/25 to 2026/27" | caption, chart 09 | CR | 3.30, 8.17, 1.13 | PASS |
| 103b | Chart 09 alt "…across his last three Eredivisie seasons, 2024/25 to 2026/27" | alt | CR | 24/25, 25/26, 26/27 | PASS |
| 103a | Chart 09 title "HIS LAST THREE EREDIVISIE SEASONS"; note "2022/23 (12 apps, 361 min, no xG) not shown" | PNG | CR 22/23 Eredivisie | 12 apps, 361 min, xG null | PASS |
| 104 | Chart 09 npG/90 0.18/0.27/0.61, shots/90 1.52/3.08/4.60, minutes 2,489/2,977/1,330, "to 4 Dec 2026" | PNG | CR | match | PASS |
| 105 | Last season nine goals from 17.17 xG | text | CR 25/26 17.1672 | match | PASS |
| 106 | "his last three Eredivisie seasons" 24 goals from 36.60 xG | text | CR 5+9+10; 8.3016+17.1672+11.1283 | 24; 36.597 | PASS |
| 107 | 12.60 left on the pitch | text | — | 12.597 | PASS |
| 108 | 13 big chances missed | text | SL | 13 | PASS |
| 109 | "the 13th-highest rate of 133 per 90" (0.88) | text | TS | 13th highest (12 higher, no tie at 0.880) | PASS |
| 110 | Gap 8.17 → 1.13; chances per 90 up "almost half" | text | CR | 0.519 → 0.753 = +45% | PASS |

## G. The Barça Fit (+ chart 10)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 111 | Raphinha 1.37 npG/90 | text, chart 10 | LL (21-4)×90/1117 | 1.370 | PASS |
| 112 | Raphinha "1.24 xG per 90" | text | LL 15.4488×90/1117 | 1.2448 → 1.24 | PASS (R1 error fixed) |
| 113 | VB 0.61 and 0.75 | text | TS | 0.609 / 0.753 | PASS |
| 114 | Raphinha 1.45 recoveries/90 | text, chart 10 | LL 18×90/1117 | 1.450 | PASS |
| 115 | Jesus 2.05 poss. won final third, best of three | text, chart 10 | LL 7×90/308 | 2.045 > 1.421 > 0.564 | PASS |
| 116 | VB 1.42 | text | TS 21×90/1330 | 1.421 | PASS |
| 117 | Shots 4.60 v Jesus 2.63 | text, chart 10 | TS; LL 9×90/308 | 4.602 / 2.630 | PASS |
| 118 | Box touches 7.04 v 5.55 | text, chart 10 | TS 104; LL 19 | 7.038 / 5.552 | PASS |
| 119 | Conceded 33 in his 15 games | text | CR | 33 | PASS |
| 120 | Chart 10 Raphinha xG per 90 printed "1.24" | PNG | LL | 1.24 | PASS (R1 error fixed) |
| 121 | Chart 10 all other values (0.61/0.88/1.37; 0.75/0.55; 4.60/2.63/4.11; 0.14/0.13/0.22; 1.29/1.46/2.26; 7.04/5.55/6.45; 1.42/2.05/0.56; 5.48/3.51/1.45; 30.5/0.0/44.4; 79.7/84.9/85.5); legend minutes 1,330/308/1,117; footer "Jesus 0 of 4, Raphinha 4 of 9" | PNG | TS, LL | match | PASS |
| 122 | Caption: VB ahead on shots, box touches, recoveries; Raphinha ahead on goals, xG, creation | caption | as above | consistent | PASS |

## H. The Risks (+ chart 11)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 123 | 18 of 59 aerials, 30.5% | text, caption | SL 18 won, 41 lost; 30.508 | match | PASS |
| 124 | Aerials 20th pct | caption, verdict | TS | 20.45 | PASS |
| 125 | Pool median aerial 41.0% | text | TS | 41.03 | PASS |
| 126 | 3.45 unsuccessful touches/90, 29th pct | text, chart 11 | TS 51 | 3.451; 28.79 (inv.) | PASS |
| 127 | Dispossessed 1.56/90, 28th | text, chart 11 | TS 23 | 1.556; 28.03 (inv.) | PASS |
| 128 | Big chances missed 0.88/90, 9th pct inverted | caption, chart 11 | TS | 0.880; 9.09 | PASS |
| 128b | Risks lead-in "Four things in the data argue against him." | text | — | aerials, first touch, home/away split, sample = 4 sub-paragraphs | PASS |
| 128a | Chart 11 subtitle "Five numbers to worry about, with ground duels and key passes for contrast"; caption "Pool: 133 strikers, 600+ league minutes, six leagues"; alt "ground duels (91st) for contrast" | PNG, caption, alt | TS | 7 rows − 2 contrast rows = 5; 90.9 → 91st | PASS |
| 129 | Chart 11 also: possession lost 12.45 / 41st; key passes 1.29 / 54th; ground 52.9% / 91st; "other 132 strikers" | PNG | TS | 12.451/40.9; 1.286/53.8; 90.9 | PASS |
| 130 | Home 7 goals, 6.55 xG, 705 min | text | SL splits.home | 7 / 6.5477 / 705 | PASS |
| 131 | Away 3 goals, 4.58 xG, 625 min | text | SL splits.away | 3 / 4.5806 / 625 | PASS |
| 131a | "The chances drop away from home, and the finishing drops further" | text | SL splits | xG/90 home 0.836, away 0.660 (−21%); goals per xG home 1.07, away 0.65 (−39%) | PASS |
| 132 | 1,330 largest of five shortlisted | text | TS 1330/672/961/766/1025 | match | PASS |
| 133 | "132 other strikers" | text | 133-1 | 132 | PASS |

## I. The Other Four (+ charts 12, 13)

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 134 | Diakité, Sturm Graz, 1.07 npG/90, 1.10 xG/90 | text, chart 12 | TS aut-o35 (8 np goals, 8.183 xG, 672 min) | 1.071 / 1.096 | PASS |
| 135 | Both top of the pool | text | TS | 100.0 / 100.0 | PASS |
| 136 | 672 minutes | text, chart 12 | TS | 672 | PASS |
| 137 | Ground duels 26th pct | text | TS | 25.76 | PASS |
| 138 | Contract June 2027 | text | SL 1188191 | 2027-06-30 | PASS |
| 139 | Ngoura, Cercle Brugge, 21, 193cm | text | SL 1394411 | 21 / 193 | PASS |
| 140 | Ngoura 0.79 xG/90 | text, chart 12 | TS | 0.792 | PASS |
| 141 | Ngoura pass accuracy 27th pct | text | TS | 27.27 | PASS |
| 142 | Stepanov, Utrecht, youngest at 19 | text | SL 1489193 | 19 (others 21-22) | PASS |
| 143 | Stepanov 0.82 npG/90 from 2.23 shots | text, chart 12 | TS | 0.822 / 2.232 | PASS |
| 144 | Tresoldi, Club Brugge, 0.91 xG/90, 53.7% aerials | text, chart 12 | TS | 0.909 / 53.66 | PASS |
| 145 | Tresoldi €38m; VB €7.2m | caption, chart 12/13 | SL | 38,000,000 / 7,200,000 | PASS |
| 146 | **Changed (5):** "Across the wider under-24 screen, six strikers generate more xG per 90 than Van Bergen" | text | TS + AGE | Among the 34 aged 18–23: Diakité 1.096, Konaté 0.926, Tresoldi 0.909, Meerdink 0.873, Ferri 0.794, Ngoura 0.792 > 0.753 = 6. Under-24s below the bar were not age-checked, but all are under 0.40 xG/90, so none can exceed 0.753. The count holds for every under-24 in the 133 | PASS |
| 147 | **Changed (5) cont.:** "two of them, Diakité and Ngoura, carry lower estimated market values" | text | AGE marketValue | €4.9m and €3.7m < €7.2m; Konaté €10.9m, Ferri €10.9m, Meerdink €13.5m, Tresoldi €38m | PASS |
| 148 | 672 min = seven and a half games; **changed (6):** "as likely to be a hot streak as a true baseline" (1.10 xG rate) | text | 672/90; TS | 7.47; 1.096 | PASS (wording only, same meaning) |
| 149 | Chart 12: every cell (ages 22/22/21/19/22; minutes; npG, xG, shots, xA, poss. won, recoveries, aerial %, value €m for all five) | PNG | TS, SL | all 50 cells match (e.g. Diakité rec 2.54 = 2.5446; Tresoldi xA 0.07 = 0.0652) | PASS |
| 150 | Chart 12 "aged 19-22"; leagues per player | PNG | SL, TS | match | PASS |
| 151 | Caption 12: Diakité most output, Tresoldi best aerials, VB most pressing | caption | TS | consistent | PASS |
| 151a | Caption 13 "34 strikers aged 18 to 23 from the pool, December 2026" | caption | AGE | 34 | PASS |
| 152 | Chart 13: 34 points; labelled Diakité 4.9/1.10, Ngoura 3.7/0.79, VB 7.2/0.75, Stepanov 9.5/0.65, Pepi 31/0.70, Tresoldi 38/0.91; median line 0.431 | PNG | TS + AGE | match | PASS |

## J. Close

| # | Claim | Where | Raw | Recomputed | Result |
|---|---|---|---|---|---|
| 153 | "Meanwhile he has put together the best-rated league season of his career." | text | CR league ratings 22/23 6.65, 23/24 (Eerste) 7.02, 24/25 6.86, 25/26 6.76, 26/27 7.56 | 7.56 highest | PASS |
| 154 | "His estimated market value is under a fifth of Tresoldi's" | text | 7.2/38 | 18.9% | PASS |
| 154a | Contract to June 2028 → "with one year left" next summer | text | SL contractUntil 2028-06-30 | summer 2027 → 1 year left | PASS |
| 154b | Close: "most interesting cheap striker in these six leagues" | text | — | scope matches the screen | PASS |
| 155 | Aerials 20th pct; 1.13 gap; 15 games | text | as above | match | PASS |

## K. Quotes, drift, provider name, figures

| # | Item | Result |
|---|---|---|
| 166 | Quotes | None in the HTML; no `<a>` links. The FCUpdate quote stays cut. PASS |
| 167 | HTML = final.md | No drift; 313 numbers identical in order. PASS |
| 168 | HTML v verified draft | Only the six reconcile sentences differ; the number sequence is identical. PASS |
| 169 | "Sofascore" in HTML text | 0 occurrences. On the charts it appears only as "Data: Sofascore" (13 PNGs). PASS |
| 170 | Figures (13 img src, alt, captions) | Identical to final.md and the verified draft; PNG files unchanged since the round-2 read. PASS |

## L. Chart-data JSON v raw (`chartdata_r2.py`, 337 fields, 0 mismatches)

| # | Files | Result |
|---|---|---|
| 171–183 | 01 to 13 (one item per file, fields as in check-a-r2.md §L) | PASS ×13 |

## Totals

- Items checked: **186** (168 in A–J + 5 in K + 13 in L)
- Passed: **186**
- Errors: **0**

## The six reconcile changes

| # | Sentence | Verdict |
|---|---|---|
| 1 | "Nobody has linked … Barcelona, and this piece does not either. Instead, it asks…" | Wording only. PASS |
| 2 | "of the 26 Eredivisie strikers in the pool, he ranks first for ball recoveries, first for possession won in the final third, and third for xG per 90" | Scoped to the **26 Eredivisie strikers**, as the sentence says, and correct there (1/1/3). It does not refer to the 34 under-24s (where he is 1st, 1st and **7th** for xG) or the 133 (2nd for recoveries). The preceding sentence already gives "second of 133", so nothing conflicts. PASS |
| 3 | "The one striker above him for recoveries in the full pool, Beveren's Christian Brüls" | Correct: only Brüls is higher in the 133 (5.506 v 5.481). PASS |
| 4 | "the 84th and 90th percentiles of the pool respectively" | km 84.09 and sprints 90.15, in the right order. PASS |
| 5 | "Across the wider under-24 screen, six strikers generate more xG per 90 than Van Bergen, and two of them, Diakité and Ngoura, carry lower estimated market values" | 6 and 2 confirmed. "Under-24 screen" means the 34 aged 18–23. Because every unchecked under-24 is below 0.40 xG/90, the count is also true for all under-24s in the 133. PASS |
| 6 | "as likely to be a hot streak as a true baseline" | Wording only; no figure changes. PASS |

## OPEN ERRORS

None.
