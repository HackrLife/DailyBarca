# Check A (data): Málaga CF 0-6 FC Barcelona, LaLiga 26/27 R16, 12 Dec 2026, event 16462535

Checker A. I did not write the piece. RAW is the only authority. Barcelona = away side (awayValue, lineups.away, isHome false).
Scripts and outputs: review/checka/dump.py (stats + incidents + passing networks), dump2.py (lineup player stats), dump3.py (shotmap, momentum, average positions), dump4.py (table, fixtures), plus inline recomputes (pizza percentiles, xA share, window sums, momentum counts, distances). All 20 PNGs opened and read.

**Items checked: 214** (identity 9; headline/standfirst/meta 12; body figures, minutes, names 118; alt texts 22 statements with ~150 numbers grouped per chart; captions 20; charts 20 x every visible number; quotes 2; credit/Sofascore rule 21).
**Result: 205 PASS, 9 FAIL (7 must-fix errors + 2 attribution/fact fixes).**

---

## 1. Identity (PASS)
| Item | Draft | RAW | Path | |
|---|---|---|---|---|
| Event | 16462535 | 16462535 | meta.json id; team-2817 lastMatches[id] | PASS |
| Date | 12 Dec 2026 | 2026-12-12, KO 17:30 UTC | meta.date/startTimestamp | PASS |
| Teams/home-away | Málaga home, Barça away | homeTeam Málaga CF, awayTeam FC Barcelona | meta | PASS |
| Competition / season / round | LaLiga 26/27, round 16 | LaLiga, LaLiga 26/27, round 16 | meta | PASS |
| Score / HT | 0-6 / 0-3 | 0-6 / 0-3 | meta home/awayScore(Halftime) | PASS |
| Venue | La Rosaleda | La Rosaleda | meta.venue | PASS |
| Formations | 4-4-2 / 4-3-3 | same | meta.home/awayFormation | PASS |
| POTM | Adeyemi 9.6 | Karim Adeyemi 9.6 | meta.playerOfTheMatch | PASS |

## 2. Draft text: PASS/FAIL list
Paths: ST = statistics-incidents-lineups.json:statistics; INC = ...:incidents; LU = ...:lineups; SM/MOM/AP = shotmap-momentum-averagePositions-bestPlayers.json; TBL/NEXT = team-2817-postmatch-noSquad.json.

**Headline/standfirst/meta**
- Six goals from seven big chances: ST ALL bigChanceCreated b=7, bigChanceScored 6. PASS
- Scorers: Fermín 15', 33'; Raphinha pen 45+4'; Jesus 76', 80'; Adeyemi 85' (INC goal). PASS. "Jesus twice off the bench": INC sub 58'. PASS
- 4.41 xG to 1.00 (ST ALL expectedGoals). PASS. Adeyemi 9.6 (LU). PASS. "bench that scored twice" (Jesus 2). PASS
- "15-minute spell": 63'-78' window (SM). PASS

**Intro / table**
- 3 before HT, 3 in last 15 min (76, 80, 85). PASS
- Málaga 20th, 5 pts, 16 games (TBL). PASS. Barça 48 pts, 17 matches, 16W 0D 1L (TBL). PASS. Real Madrid 37 from 16, gap 11, one game fewer. PASS

**Six from seven**
- 7 BC, 6 scored, 1 missed; 21 shots v 7; 4.41 v 1.00. PASS
- +1.59 (6-4.41). PASS. 12 SoT, 4.18 xGOT. PASS
- Herrero 5 saves, goalsPrevented -1.8241 -> "1.82 goals worse". PASS
- Málaga 3 BC, 0 scored, 3 missed, woodwork 1, xGOT 0.41. PASS
- 15 of 21 inside box (ST totalShotsInsideBox b=15); all six goals inside box (SM x <= 11.5, y 33.6-57.9). PASS
- Touches in opp box 41 v 14. PASS

**First half**
- HT xG 2.38 v 0.29 (ST 1ST). PASS
- Goal 1 sequence Rodri, Koundé, Rodri, Martín cross (from the left: network y 25.7 = Martín's flank), Raphinha header (SM bodyPart head, shotType miss) across goal, Fermín. PASS
- Fermín 15' distance hypot(7.6*1.05, 2.8*0.68) = 8.2 m "about eight". PASS
- Goal 2: 33-15 = 18 min. PASS. Olmo/Koundé right (network y 92-96.5), Rodri switch to (10.5, 30.9), Martín pass assist, Fermín head at (4.8, 52.8) = 5.4 m. PASS
- Raphinha pen 45+4 (INC addedTime 4, class penalty), low (SM low-left). PASS. Herrero yellow 45+2 "two minutes earlier". PASS
- 471 v 113 passes, 11 shots v 3 in 1H. PASS
- "The xG line has three steps before the break". **FAIL** (see E2: on chart 02 the 45+4' penalty step and marker are drawn after the HT line, so the chart shows two goal steps before the break)

**The spell**
- 92 momentum readings, 83 favour Barça (raw value < 0; 9 > 0, none zero). PASS
- Of the other nine: 2 first half (42', 43'), 7 after. "Almost all" is generous, see NOTES. PASS (wording)
- Málaga peak at 64' (raw +55). PASS
- Niño 63' post, xg 0.561, fast-break. PASS. Larrubia 67' save (Joan García), "four minutes later". PASS
- **"Between the 63rd and 78th minutes, Málaga created 0.72 of their 1.00 xG". FAIL.** 0.56100 + 0.03204 + 0.10784 + 0.01366 = 0.71455, which rounds to **0.71**. Chart-data 02 itself says 0.7145.
- Joan García 2 saves, goalsPrevented 0.4149 -> 0.41. PASS
- Fast breaks 4 of 7 (3' Chupete, 41' Lorenzo, 63' Niño, 67' Larrubia). PASS
- Tackles 26 v 15. PASS. Possession 20%. PASS

**Shape**
- 4-3-3 / 4-4-2. PASS. Adeyemi AP Y 19.55 (right touchline), X 67.4. PASS. Gordon Y 79.3 left; Cancelo Y 86.8, X 63.6. PASS. Gordon off at 58'; Cancelo on 58' (for Fermín). PASS
- Martín X 43.3, Y 78.6; Koundé X 43.9, Y 20.9. PASS
- 897 v 214 passes. PASS. Cubarsí 110/112, Koundé 94/98. PASS. Herrero 8/23. PASS
- Fouls 15 v 6; yellows Málaga 4 (R. Rodríguez 45, Herrero 45+2, Puga 57, J. Muñoz 82), Barça 0. PASS

**Bench**
- 58' triple: Cancelo for Fermín, Jesus for Gordon, Balde for Eric García. PASS. "Had a hand in three of the last three goals": 76' (Balde, Cancelo, Jesus), 80' (Jesus), 85' (Balde, Cancelo). PASS (phrasing note)
- Goal 76' sequence Cubarsí, Koundé, Martín, Balde carry and pass, Cancelo cross (assist), Jesus at (5.5, 57.9) = 7.9 m. PASS. Official minute 76 (INC; SM says 77). PASS
- Goal 80': 80-76 = 4 min. PASS. Bernal, Olmo, Adeyemi carry, square pass (assist), Jesus at (8.4, 51.2) = 8.9 m. PASS
- Goal 85': Cubarsí, Martín, Balde, Cancelo, Balde carry and pass (assist), Adeyemi left foot at (8.2, 33.6) = 14.1 m "about 14". PASS
- Adeyemi 83' blocked off line, xg 0.649 -> 0.65, "two minutes earlier". PASS
- Subs: 2 goals, 2 assists; the 58' trio's minutesPlayed 32. PASS
- Jesus 4 shots, xG 0.9114 -> 0.91. PASS. Balde 6/8 dribbles, 8.7 (Jesus 8.4, Cancelo 7.4). PASS. Cancelo 3 key passes. PASS
- Fermín 1.24 (1.216 + 0.0247), 58'; Cancelo 0.17 (0.1667), 32'. PASS. Jesus 0.92 (0.9114 + 0.0082) v Gordon 0.22 (0.0594 + 0.1652). PASS
- "more than the starters it replaced in two of five cases" (Balde 0.13 > Eric 0.02; Jesus 0.92 > Gordon 0.22). PASS

**Adeyemi / Martín**
- Quote 1, see section 4. PASS
- Adeyemi 1 goal, 1 assist; 5 key passes; 0.52 xA, the most on the pitch (next: Martín 0.438, Chupete 0.302). PASS
- 6 of 9 dribbles, 8 progressive carries, 9 duels won "each the highest in the Barça side". **FAIL (precision)**: dribbles 6 is tied with Balde (6/8). Carries 8 (next Balde 6) and duels 9 (next Olmo and Balde 8) are outright highest.
- Pizza n = 15 Barça outfield players who played. PASS. Percentiles recomputed (below + 0.5*equal)/15: G+A 86.7, xA 96.7, KP 90.0, dribbles 93.3, carries 96.7, duels 96.7, xG 90.0, BCC 80.0, rating 96.7, all matching chart-data 15. PASS
- Martín 6 KP, xA 0.438 -> 0.44, assist for the 33' header. PASS
- Team key passes 22; 5 + 6 = 11; xA share (0.52238 + 0.438313) / 1.85411 = 51.8% -> 52%. PASS
- Martín possessionLostCtrl 11. PASS
- Fermín 1.22 xG (1.216), 5 shots. PASS. Adeyemi the only player with both xA and xG > 0.3 (Chupete xA 0.302, xG 0.14). PASS

**Flatters/punishes**
- Fermín duels 2 won, 9 lost (2 of 11); poss lost 10; 58'. PASS
- Olmo 141 touches (max across both lineups; next Cubarsí 121), 113/116, 3 tackles, 8 of 11 duels, 5 shots; pass to Adeyemi before the 80' goal. PASS
- Rodri 45', 78/81, 2 tackles both won; Bernal on at 46'. PASS. Gavi 16'. PASS
- Gordon 58', 2 shots, xG 0.0594 -> 0.06, 4 tackles, 7 of 11 duels. PASS
- Berrocal 6 tackles, most on the pitch (next Óscar González and Larrubia 5). PASS
- Herrero rating 4.4, goalsPrevented -1.82 (worst; Joan García +0.41), 5 saves. PASS

**Close**
- 80%, 4.41, 12 SoT, lead by 15'. PASS. "about a goal and a half" (1.59). PASS
- Flick quote 2, see section 4. "carried in the Spanish press" **FAIL (attribution)**: the source is La Prensa (Panama), an EFE wire headline, not Spanish press.
- Next: Real Zaragoza (home) v Barça, Copa del Rey round of 32, 2026-12-15 20:00Z = Tuesday 21:00 CET; Barça v Real Sociedad, LaLiga round 17, 2026-12-19, Saturday. PASS
- Missing: Lamine Yamal, Pedri, Frenkie de Jong, Andreas Christensen (LU.away.missingPlayers). PASS
- "a Segunda side": **FAIL (unsupported; probably wrong)**, see E8.

**Captions**: 19 of 20 PASS. Caption under chart 11 spells "Malaga" without the accent. **FAIL**

**Alt texts (all 20 checked against RAW and chart-data)**: 01, 03, 04, 05, 06, 07, 08, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20 PASS. 02 PASS as a description, but it inherits E2. 09 alt PASS (it does not repeat the chart's "near post" claim).

## 3. Charts (every visible number checked against chart-data and RAW)
Colours: Barça crimson and Málaga blue on every chart, with Barça's data on Barça's side (shot map: Barça attack right; momentum negated so Barça is positive; average positions mirrored correctly: Adeyemi and Koundé right, Gordon, Martín and Cancelo left; scatter: Niño and Chupete blue). Not swapped. PASS.
Every chart carries a small dark-grey "Data: Sofascore" bottom left and "Dev Das · BarcaFutbol · @HackrLife" bottom right. PASS (20/20).

| Chart | Numbers / claims | Result |
|---|---|---|
| 01 xG card | 4.41/1.00, 4.18/0.41, 7/3, 1/3, 21/7, 12/2, 15/4, 0/1; halves 2.38/0.29, 2.04/0.71; +1.59/-1.00; subtitle | PASS |
| 02 xG race | End labels 4.41/1.00 (shot sums 4.413/1.000); 6 goal markers; subtitle 63rd-78th | **FAIL**: the 45+4' penalty (t = 48.88 from timeSeconds 2933) is drawn after the HT line, which contradicts the chart's own footnote "stoppage time placed at its clock minute" and makes Raphinha's goal look like a second-half goal |
| 03 shot map | 21 v 7; six gold-ringed goals inside the box; Barça attacking right | PASS |
| 04 momentum | Bars equal negated raw values; Málaga cluster 61-68, peak 64; goal markers 15, 33, 45+4, 76, 80, 85; subs 55', 58' | PASS |
| 05 goal timeline | Steps and labels; subs 46/55/58/72/74/79 | **FAIL**: subtitle "three in the last 13 minutes". Goals at 76, 80 and 85 fall in the last 15 minutes, and the draft says "last 15 minutes". 13 only works with Jesus at 77 (shotmap), which is not the official minute |
| 06 Fermín 15' | xG 0.55, xGOT 0.74, +0.19, 8 m, 0-1, right foot, assist Raphinha, high-centre; "first of seven big chances" (1H BCC 3 = the three goals) | PASS |
| 07 Fermín 33' | 0.52 / 0.88 / +0.36, 5 m, header, Martín, low-left; "1.07 xG between them" (0.5477 + 0.5195); off at 58' | PASS |
| 08 Raphinha pen | 0.79 / 0.85 / +0.06, left foot, low-left; Herrero booked 45+2 | PASS ("shot from 12 m", see NOTES) |
| 09 Jesus 76' | 0.38 / 0.63 / +0.25, 8 m, right foot, Cancelo; all three subs touched it | **FAIL**: subtitle "Jesus at the near post". Cancelo crossed from the left (network y 17.1); Jesus shot at y 57.9, which is right of centre, i.e. the far side (5.4 m lateral, outside the far post). He was at the far/back post, and the card's own pitch drawing shows him right of centre |
| 10 Jesus 80' | 0.30 / 0.61 / +0.31, 9 m, right foot, Adeyemi assist, low-left | **FAIL**: note line "Three minutes after his first." The official minutes are 76 and 80, so it was four minutes (the draft says four) |
| 11 Adeyemi 85' | 0.30 / 0.19 / -0.11, 14 m, left foot, Balde, low-centre; 0.65 xG two minutes earlier | PASS |
| 12 avg positions | Positions match AP; 4-3-3 / 4-4-2 listed; subtitle | PASS |
| 13 match stats | 80/20, 4.41/1.00, 7/3, 21/7, 12/2, 2/5, 897/214, 41/14, 15/26, 6/15; subtitle | PASS |
| 14 radar | 80/20, 12/2, 4.41/1 (shown as "1", style), 63/26, 15/26, 57/43, 94.3/74.8 (846/897, 160/214); "every axis but one" | PASS |
| 15 pizza | 2, 0.52, 5, 6, 8, 9, 0.95, 1, 9.6; all at or above the 70th percentile (recomputed); n = 15 | PASS |
| 16 creators | xA 0.52, 0.44, 0.17, 0.17, 0.13, 0.12, 0.10, 0.07, 0.06, 0.02; KP 5, 6, 3, 1, 2, 1, 1, 1, 1, 1; BCC; "11 key passes" | PASS |
| 17 scatter | Positions equal LU xA/xG; Fermín 1.216, Adeyemi (0.522, 0.949), Niño 0.561, Chupete (0.302, 0.141) | PASS |
| 18 bench | 0.12/0.02, 0.02/0.13, 0.22/0.92, 1.24/0.17, 0.94/0.01; minutes 45/45, 58/32, 74/16; "two goals and two assists" | PASS |
| 19 midfield p90 | All 45 cells recomputed (raw*90/min; opp-half uses totalOppositionHalfPasses); subtitle 116/3/5 | PASS |
| 20 score card | 0-6, HT 0-3, La Rosaleda, scorers and minutes, 4.41, 21, 7, 80% | PASS |

## 4. Quotes (all SNIPPET status, nothing fetched; must be upgraded or kept clearly attributed)
- Q1 "Karim today, his speed is unbelievable." Verbatim match with sweep F1; speaker Hansi Flick to Movistar, per AP via Fox Sports; link matches. PASS (SNIPPET). The draft's trace cites "SWEEP #1"; the sweep labels it F1.
- Q2 "putting pressure on Madrid and Atlético, but the road is long". Matches the sweep F5 translation of the La Prensa (Panama, EFE) headline «Ponemos presión sobre Madrid y Atlético, pero el camino es largo»; link matches. The text PASSES (SNIPPET, headline, our translation). The draft's trace cites "SWEEP #4", but #4 in the sweep is the Dongqiudi item; the correct reference is F5. Attribution "in the Spanish press" fails (see E7).

## 5. "Sofascore" in article text
- grep: 0 occurrences anywhere in draft.md (body, headings, captions, alt, standfirst, meta). PASS
- Charts: 20/20 carry a small dark-grey "Data: Sofascore" and the Dev Das · BarcaFutbol · @HackrLife credit. PASS

---

## ERRORS (must fix)
1. **Draft, "The Spell" section**: "Málaga created 0.72 of their 1.00 xG" -> **0.71** (0.56100 + 0.03204 + 0.10784 + 0.01366 = 0.71455; SM isHome = true, minutes 63-78).
2. **Chart 02 (xG race) + draft "three steps before the break"**: Raphinha's 45+4' penalty step and goal marker are plotted at 48.9 (timeSeconds), after the HT line, which contradicts the chart's own footnote. Re-plot stoppage-time shots at their clock minute (45+4 -> 45, before the HT line; 90+1 and 90+2 -> 90). The draft line then holds; otherwise it contradicts the chart.
3. **Chart 05 subtitle**: "three in the last 13 minutes" -> **"three in the last 15 minutes"** (76', 80', 85'; official minute 76).
4. **Chart 09 subtitle**: "Jesus at the near post" -> **"Jesus at the far post"** (or drop the post reference). Cross from the left (y 17.1); shot at y 57.9, right of centre.
5. **Chart 10 note line**: "Three minutes after his first." -> **"Four minutes after his first."** (76' -> 80').
6. **Draft, Adeyemi paragraph**: "Six of nine dribbles completed, eight progressive carries and nine duels won, each the highest in the Barça side" -> dribbles are **joint highest with Balde (6)**. Suggested wording: "...the most progressive carries and duels won in the Barça side, and joint-most dribbles with Balde".
7. **Draft, caption for chart 11**: "Malaga 0-6 Barcelona" -> **"Málaga 0-6 Barcelona"**.
8. **Draft, closing paragraph**: "can stop ... a Segunda side". This is not in RAW, and the sweep has Zaragoza's previous fixture at Valdebebas (Real Madrid Castilla's ground), which points to Primera Federación, the third tier. Confirm the division before publishing. Likely fix: "a Primera Federación side", or just "a lower-division side".
9. **Draft, Flick quote 2 attribution**: "carried in the Spanish press" -> the source is a La Prensa (Panama) EFE headline. Use **"carried on the EFE wire"** or "in the Spanish-language press". It is SNIPPET status and our translation.

## NOTES (no change strictly required)
- "Almost all of the other nine came after half-time": it is 7 of 9 (42' and 43' are first-half Málaga readings). "Seven of the other nine" would be exact.
- "Those three then had a hand in three of the last three goals" reads oddly. Suggest "in all three of the last three goals".
- Hidden trace values that do not match RAW (the displayed numbers are still correct): Fermín xG traced as 1.2188 (RAW 1.216) and xA 0.0207 (RAW 0.0247); Gordon xG traced 0.0573 (RAW 0.0594); Jesus xG traced 0.9136 (RAW 0.9114); Adeyemi 85' distance traced 14.0 m (RAW 14.09). Quote traces SWEEP #1 and #4 should read F1 and F5.
- Chart 08 says "shot from 12 m" for a penalty, because the shotmap point x = 11.5 gives 12.1 m. The spot is 11 m. Consider "from the spot" or 11 m.
- Chart 14 shows Málaga xG as "1" where every other chart says "1.00" (style).
- Shot map coordinates put 13 Barça shots inside the box, against the official 15 (totalShotsInsideBox). The draft uses the official figure, which is correct. Just don't derive the count from coordinates.
- The player-level bigChanceCreated values sum to 6 against the team's 7. The missing one is presumably the penalty; the chart 16 labels are correct per player.
- "Jesus ... behind Raphinha in the queue for the centre-forward's shirt" is not data. It is supported only by SNIPPET quotes P1/P2 in the sweep.
- "Cancelo's 0.17 came in 32 as a full-back": he is listed D, but his average position (X 63.6, Y 86.8) is a left winger's. "Full-back" is loose.
- Eric García's average Y (74.7) sits on the left beside Martín (78.6). This doesn't affect any claim, but "Martín at left-back" is an inference.
- Quotes remain SNIPPET. Upgrade them to FETCHED (AP/Fox and prensa.com) before publishing, if possible.
