# Thread check (checker A): Málaga 0-6 Barça, LaLiga 26/27 R16, event 16462535

- Thread: `review/thread-posts.json` (7 posts)
- Script: `review/checka-thread/check.py`, run with `python3 -I check.py`
- Full line-by-line output: `review/checka-thread/check-output.txt`
- Raw authority: `raw/review/meta.json`, `raw/review/statistics-incidents-lineups.json` (SIL), `raw/review/shotmap-momentum-averagePositions-bestPlayers.json` (SHOT), `raw/review/team-2817-postmatch-noSquad.json` (TEAM)

**Result: 154 items checked. 151 PASS, 3 FAIL. All 3 FAILs are in post 6: two cover the same wrong number and one is an overreach.**

## Identity (all PASS: meta.json, SIL)
- Event 16462535, 2026-12-12, Málaga CF (home) v FC Barcelona (away), LaLiga 26/27 round 16, FT 0-6, HT 0-3, at La Rosaleda.
- Flick is Barça's manager. Barça are the away side: isHome is false on every Barça goal and shot.

## Item results by post

### Post 1 (all PASS)
| Claim | Raw | Source |
|---|---|---|
| 4.41 xG, 21 shots, 12 on target | 4.41 / 21 / 12 (shotmap sum 4.41, 21 shots) | SIL ALL, SHOT |
| 7 big chances, 6 scored | 7 / 6 | SIL ALL |
| Málaga 1.00 xG, 2 on target, 3 big chances, none taken | 1.00 (shotmap 1.0005) / 2 / 3 / 0 scored | SIL ALL, SHOT |
| 11 clear at the top after 17 games, Real Madrid 16 played | 48 v 37 pts, 17 v 16 matches, positions 1 and 2 | TEAM standings |

### Post 2 (all PASS)
| Claim | Raw | Source |
|---|---|---|
| 80% possession, 897 passes to 214 | 80 / 897-214 | SIL ALL |
| 41 touches in box to 14 | 41-14 | SIL ALL |
| 2.38 xG to 0.29 at HT, 0-3 | 2.38 / 0.29, HT 0-3 | SIL 1ST, meta |
| Herrero 5 saves, -1.82 goals prevented | 5 / -1.8241 | SIL lineups.home |

### Post 3 (all PASS)
| Goal | Incident minute | Scorer / assist | xG | Inside box (x, y) |
|---|---|---|---|---|
| 1 | 15 | Fermín / Raphinha | 0.5477 → 0.55 | 7.6, 52.8 |
| 2 | 33 | Fermín, header / Gerard Martín | 0.5195 → 0.52 | 4.8, 52.8 |
| 3 | 45+4 | Raphinha, penalty | 0.7884 → 0.79 | 11.5, 50 |
| 4 | 76 | Gabriel Jesus / Cancelo | 0.3777 → 0.38 | 5.5, 57.9 |
| 5 | 80 | Gabriel Jesus / Adeyemi | 0.3038 → 0.30 | 8.4, 51.2 |
| 6 | 85 | Adeyemi / Balde | 0.2999 → 0.30 | 8.2, 33.6 |

For "inside the box" I took x ≤ 15.7 and 20.4 ≤ y ≤ 79.6, which is 16.5 m out of 105 m and 40.3 m out of 68 m. All six goals pass this test using both the incident coordinates and the shotmap coordinates.

**Minute note:** for Jesus's first goal, the shotmap and the passing-network shot event both give minute 77, but the incident gives 76. The thread uses **76**, the official incident minute, which is correct.

### Post 4 (all PASS)
- At 58' Jesus came on for Gordon, Cancelo for Fermín and Balde for Eric García (SIL incidents). The score was 0-3 at the time.
- Between them the three subs had 2 goals (Jesus 2) and 2 assists (Cancelo 1, Balde 1). Each played 32 minutes (SIL lineups.away).
- Jesus: 4 shots and 0.9114 xG (shotmap: 0.096 + 0.378 + 0.304 + 0.134). Balde completed 6 of 8 dribbles. Cancelo had 3 key passes.
- "Changed the second half" is supported. Barça's xG was 0.09 from 46' to 57' and 1.95 from 58' to FT (SHOT).

### Post 5 (all PASS)
- Adeyemi was player of the match with a 9.6 rating (meta and SIL). He had 1 goal, 1 assist, 5 key passes, 0.5224 xA, 6 of 9 dribbles and 8 progressive carries.
- "Other flank" holds. Adeyemi's average y is 19.6 (right, Koundé's side) and Gerard Martín's is 78.6 (left) (SHOT averagePositions).
- Gerard Martín had 6 key passes and assisted the 33' goal, which was Fermín's second.
- Fermín had 2 goals, 5 shots, 1.216 xG and 58 minutes.

### Post 6 (3 FAIL)
| Claim | Raw | Result |
|---|---|---|
| Málaga created **0.72** of their xG between 63' and 78' | Niño 63' 0.5610 + Larrubia 67' 0.0320 + Muñoz 78' 0.0137 + Larrubia 78' 0.1078 = **0.7145 → 0.71**. These four shots make up Málaga's whole second half, and the SIL 2ND xG stat is also **0.71**. | **FAIL** (SHOT, SIL 2ND) |
| of their 1.00 xG | 1.00 | PASS |
| Niño hit the post with a 0.56 chance at 0-3 | shotType "post", 0.561 xG, 63' with the score 0-3 | PASS (SHOT) |
| Joan García 2 saves, +0.41 goals prevented | 2 / 0.4149 | PASS (SIL lineups.away) |
| Málaga 26 tackles, Barça 15 | "Total tackles" 26-15. "Made" is the right verb. Tackles won were 17-9 and the thread does not use that figure. | PASS (SIL ALL) |
| "Against a better side, that spell is a goal" | The chance of at least one goal from those 4 shots is 1 - Π(1 - xG) = **0.63**. That is not certain. | **FAIL**: an absolute counterfactual |

### Post 7 (all PASS)
- Real Zaragoza (home) v FC Barcelona, Copa del Rey round of 32. Start time is 2026-12-15T20:00Z, which is **Tuesday 15 Dec, 21:00 CET** (UTC+1, no daylight saving in December) (TEAM nextMatches[0]).
- Then FC Barcelona (homeTeam) v Real Sociedad in LaLiga R17, 2026-12-19T20:00Z, which is 21:00 CET on Saturday 19 Dec (TEAM nextMatches[1]).
- Lamine Yamal, Pedri, Frenkie de Jong and Christensen are all listed in lineups.away.missingPlayers (SIL).
- The bench had a hand in 3 of the 6 goals: 76' (Jesus and Cancelo), 80' (Jesus) and 85' (Balde) (SIL).

### Rules (all PASS: review/thread-posts.json)
| Post | Characters (len / X-weighted) |
|---|---|
| P1 | 316 / 317 |
| P2 | 303 / 307 |
| P3 | 249 / 249 |
| P4 | 322 / 322 |
| P5 | 291 / 295 |
| P6 | 310 / 310 |
| P7 | 251 / 251 |

- Every post is at or under 500 characters.
- No "!" anywhere, and no we, us or our.
- Only one emoji (🧵) in the whole thread. The → arrows are not emoji.
- Two hashtags (#LaLiga, #CopaDelRey), both in the last post only.
- "Sofascore" does not appear.
- None of @DKostanjsak, @NealGardner_ or @RobyPoto appears.

### Spelling and grammar
No spelling errors found. Accents are consistent: Málaga, Fermín, Gerard Martín, João/Cancelo, Barça.

## ERRORS (must fix)
1. **Post 6: "0.72" is wrong. It should be 0.71.** Málaga's xG between 63' and 78' adds up to 0.7145. It is the same set of shots as their second-half xG, which the raw stats give as 0.71. Suggested wording: "between the 63rd and 78th minutes Málaga created 0.71 of their 1.00 xG", or "all 0.71 of their second-half xG came between the 63rd and 78th minutes".
2. **Post 6: "Against a better side, that spell is a goal" is an absolute counterfactual that the numbers do not support.** Those four shots give roughly a 63% chance of at least one goal, and Barça's goalkeeper and defenders would face different chances against a different opponent. Hedge it, for example: "Against a better side, that spell probably costs a goal."

## NOTES (suggestions, not errors)
- **Post 3:** the shotmap gives Jesus's first goal at 77'. The thread correctly uses the official incident minute, 76'. No change needed, but expect a reader who looks at a shot chart to see 77.
- **Post 2:** "Six goals from 4.41 xG is finishing above the chances." This is correct. It may also be worth knowing that 0.79 of the 4.41 is the penalty, Barça's xGOT was 4.18, and Herrero's -1.82 goals prevented is consistent with the overperformance.
- **Post 4:** "A bench doing that at 0-3 is the depth argument in one half." This stretches a little. The subs came on against a side 0-3 down, after Málaga had already made 3 substitutions (46', 55', 55'). Bench output in a decided game is weak evidence for depth on its own. Consider "makes the depth argument" or "is a fair case for the depth".
- **Post 6:** the 26-15 tackle gap mostly reflects possession (Barça had 80%). In a "footnote" about Málaga's threat it reads like evidence of pressure. Consider dropping it or framing it as a by-product of possession.
- **Post 7:** the raw nextMatches slugs disagree with the homeTeam fields. The Real Sociedad fixture has slug "real-sociedad-fc-barcelona" but homeTeam "FC Barcelona". Zaragoza has slug "fc-barcelona-real-zaragoza" but homeTeam "Real Zaragoza". lastMatches shows the same pattern (for example, "real-madrid-fc-barcelona" with Barça listed at home). The thread follows the homeTeam field, which agrees with the isHome logic used elsewhere, so it PASSES. It is worth one external confirmation that Real Sociedad on 19 Dec is at the Camp Nou.
- **Post 1:** "after 17 games" is correct. Barça have played one more than Madrid because of the rearranged round 23 match against Atlético on 2 Dec, and the thread's "Real Madrid have played 16" already covers this.
