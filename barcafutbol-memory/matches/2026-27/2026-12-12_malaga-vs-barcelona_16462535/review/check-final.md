# Final check: Málaga CF 0-6 FC Barcelona, LaLiga 26/27 R16, 12 Dec 2026, event 16462535

This is an independent final check of review/final.md against RAW only (item = items[0]; Barcelona = away side).
Scripts and outputs are in review/checkfinal/:
- load.py: raw loader
- shots.py: shotmap, distances, window sums and the xA share
- mom.py: momentum, average positions and goal sequences
- inline recomputes: team stats, player stats, standings and fixtures, a Poisson-binomial check on the goal count, and the "Málaga led" stat list
- draft_stripped.md and final_norm.md: used for the diffs
- 02-zoom.png: crop of chart 02 at the HT line

**Overall: 3 ERRORS, all minor and quick to fix. Everything else PASSES. There are 12 NOTES.**

## 1. Numbers vs RAW: PASS, with 1 FAIL (E1)

| Area | Checked | Result |
|---|---|---|
| Frontmatter, H1, standfirst, meta | 0-6, seven big chances (BC) and six scored, 4.41 v 1.00, Adeyemi 9.6, bench scored twice (Jesus 2), 15-minute spell (63'-78'), scorers and order | PASS |
| Intro / table | 3 goals before HT, 3 in the last 15 minutes (76, 80, 85); Málaga 20th, 5 pts from 16; Barça 48 pts from 17 (16W 0D 1L); Real Madrid 37 from 16, gap 11 | PASS |
| Six from seven | BC 7/6/1; shots 21 v 7; xG 4.41 v 1.00; +1.59; SoT 12; xGOT 4.18; Herrero 5 saves and goals prevented -1.8241; Málaga BC 3/0/3, woodwork 1, xGOT 0.41; inside box 15 of 21; 6 goals all inside the box; box touches 41 v 14 | PASS |
| First half | HT xG 2.38 v 0.29; goal-1 chain (Rodri, Koundé, Rodri, Martín cross, Raphinha header miss, Fermín right foot, 8.2 m); 33-15=18; goal-2 chain (Olmo/Koundé right, Rodri switch, Martín assist, header, 5.4 m); pen 0.7884 = max xG; 45+4 pen, low-left; Herrero booked 45+2; passes 471 v 113; shots 11 v 3 | PASS |
| Second half | Bernal for Rodri at 46, 60/62; 2ND possession 80, xG 2.04 v 0.71, shots 10 v 4 | PASS |
| The spell | 92 momentum points, 83 Barça (raw < 0), 9 Málaga (42 and 43 in the first half, 7 after); peak 64' (+55); Niño 63' post 0.561 fast break; Larrubia 67' saved by Joan García; window 63'-78' = 0.7145, shown as 0.71; Joan García 2 saves, +0.41; fast breaks 4 of 7 (3', 41', 63', 67'); offsides 7, 5 after HT; P(≥1 goal) in the spell = 63%, so "probably a goal" holds | PASS |
| "26 tackles to Barça's 15, **the one count of the night they won**" | Málaga also led on clearances 16-13, GK saves 5-2, offsides 7-2, woodwork 1-0, tackle-win % 65-60, yellows and fouls | **FAIL (E1)** |
| Shape | 4-3-3 / 4-4-2; Adeyemi AP Y 19.6 (right); Gordon 79.3 (left), off at 58'; Cancelo 86.8 (left); Fermín X 57.7 ("barely past halfway"); Raphinha 64.4; Martín (43.3, 78.6); Koundé (43.9, 20.9) | PASS |
| Volume | 897 v 214; Cubarsí 110/112; Koundé 94/98; Herrero 8/23; fouls 15 v 6; Málaga 4 yellows | PASS |
| Bench | 58' triple (Cancelo for Fermín, Jesus for Gordon, Balde for Eric García); a hand in each of the last three goals; goal-4 chain, official minute 76, 7.9 m; goal-5 chain, 80-76=4, 8.9 m; goal-6 chain, Adeyemi left foot, 14.1 m; 83' block off the line 0.649; subs 2G + 2A; Jesus 4 shots, 0.91; Balde 6/8, 8.7 (> 8.4 and 7.4); Cancelo 3 KP; pairs 0.12/0.02, 0.02/0.13, 0.22/0.92, 1.24/0.17, 0.94/0.01; "two of five" | PASS |
| Adeyemi / Martín | 1G 1A, 5 KP, xA 0.52238 (most on the pitch); dribbles 6/9 joint highest with Balde; carries 8 and duels 9 the most in the Barça side; 9.6; n=15; Martín 6 KP, 0.438, assist at 33'; team KP 22, 5+6=11; xA share 51.8% (52%); Martín lost the ball 11 times; Fermín 1.216 xG from 5 shots, the most on the pitch; Adeyemi the only player above 0.3 for both xG and xA | PASS |
| Flatters / punishes | Fermín duels 2/11, lost the ball 10 times, 58'; Olmo 141 touches (max), 113/116, 3 tackles, 8/11 duels, 5 shots, pass before the 80' goal; Rodri 45', 78/81, 2/2 tackles; Gavi 16'; Gordon 0.0594 xG, 4 tackles, 7/11 duels, lost the ball 14 times (> Fermín); Berrocal 6 tackles (max); Herrero 4.4, -1.82, 5 saves; 6 - 4.18 = 1.82 | PASS |
| Close | 80%, 4.41, 12 SoT, lead at 15'; about a goal and a half (1.59); Zaragoza (A), Copa, Tue 15 Dec; Real Sociedad (H), LaLiga, Sat 19 Dec; Yamal, Pedri, De Jong and Christensen in missingPlayers | PASS |
| Alt texts (20) | Every number in every alt text checked against RAW and chart-data, including radar 94.3/74.8 (846/897, 160/214), FTE 63/26, duels 57/43, pizza values, creators, scatter, bench pairs, midfield minutes and the score card | PASS |
| Captions (20) | All 20 carry "Málaga 0-6 Barcelona" with the accent, and the right goal number and minute | PASS |

## 2. Earlier errors (check-a / check-b): all fixed in text and charts

- A1: window xG now reads 0.71. Fixed.
- A2/B-vis1: chart 02 penalty. The prose line about "three steps" is gone. The penalty is re-plotted at t=45.3, but it still sits a hair right of the HT line at 45.0 (see the 02-zoom crop). This is residual: **E3**.
- A3/B-vis4: chart 05 subtitle now reads "three in the last 15 minutes". Fixed.
- A4/B-vis2: chart 09 now reads "Jesus at the far post". Fixed.
- A5: chart 10 now reads "Four minutes after his first". Fixed.
- A6/B5: dribbles now "joint highest with Balde". Fixed.
- A7/B-lang1: caption 11 now has the accent. Fixed.
- A8: "a Segunda side" removed. Fixed.
- A9: "Spanish press" replaced, but the new "EFE wire" wording overstates the source: **E2**.
- B1: goals-prevented explanation replaced with the suggested text. Fixed.
- B2: the scoreline now reads 1-3. Fixed.
- B3: the Fermín inside-forward claim is removed. Fixed.
- B4: Gordon's balls lost now included. Fixed.
- B heading: now "Three Before the Break". Fixed.
- B chart walk-throughs: all 6 removed. Fixed.
- B-vis3: assisters are now pink/claret on cards 07, 09, 10 and 11. Fixed.
- B grammar: "each of the last three" and "conceded 1.82 goals more" both fixed.
- Chart 08 now reads "shot from 11 m". Fixed.

PNGs opened: 02, 05, 06, 07, 08, 09, 10, 11 (changed), plus spot checks of 01, 03, 04, 12, 14, 16, 18, 19 and 20.
- All have "Data: Sofascore" small at bottom left and the credit at bottom right.
- Colours: Barça claret, Málaga blue.
- Flanks are correct on every goal card.

## 3. Gemini check: PASS

- draft.md with its trace comments stripped is identical to final.md, sentence for sentence.
- The diff of gemini_in.md (the verified text) against final.md shows wording changes only, all listed in reconcile.md:
  - "rooted to", "carved out/buried", "flashed across the face of goal", "pounced"
  - the team-sheets sentence, "It looks like", "chasing shadows", "ease off the throttle"
  - "what catches the eye", "in the bank / thoroughly earned / hang it in a frame"
- No new number, name, minute or claim of fact.

## 4. Rules: PASS (with E2 on attribution)

- No "Sofascore" in the text, captions or alt texts (0 hits).
- No chart walk-throughs. The only "map" and "radar" hits are in captions.
- No bullet lists. The only list is the YAML tags.
- Quote 1 (Movistar via AP, SNIPPET) is attributed cautiously.
- Quote 2: see E2.
- Accents are correct throughout: Málaga, Fermín, Martín, Koundé, Cubarsí, Barça, João, Joan García, Atlético. "Barca" without the accent in the headline is house style.

## 5. Analysis: PASS, with notes

- Comparisons are like for like. The bench pairs are flagged as raw totals, and Gordon's balls lost are set against Fermín's.
- No overreach, except E1 and the notes below.

## ERRORS (exact fixes)

1. **E1, final.md, "The Spell" section.** The line "Málaga also made 26 tackles to Barça's 15, the one count of the night they won." is false: Málaga also led on clearances (16-13), goalkeeper saves (5-2), offsides (7-2), woodwork (1-0) and tackle-win % (65-60).
   Fix: "Málaga also made 26 tackles to Barça's 15, one of the few counts of the night they won."
2. **E2, final.md, closing section.** The line "Flick was quoted on the EFE wire after the game as saying…" goes beyond the source. The sweep (F5) has only a La Prensa (Panama) headline, marked "likely EFE wire", at SNIPPET status.
   Fix: "Flick was quoted in the Spanish-language press after the game as saying, in translation, that Barça are 'putting pressure on Madrid and Atlético, but the road is long'." Alternatively, "in a La Prensa headline after the game…".
3. **E3, chart 02 (xG race).** Raphinha's 45+4' penalty step and marker are drawn at t=45.3, just to the right of the HT line at 45.0. The goal still reads as on or after the break.
   Fix: plot first-half stoppage-time shots at 44.9, or draw the HT line at about 45.9, as chart 04 does (its HT line sits after the 45+4 marker). Then re-render.

## NOTES (recommended, not blocking)

1. "a model would expect something nearer four or five goals from this night most of the time". From the shot-by-shot xG, P(4 or 5 goals) = 49% and P(fewer than 6) = 77%. Tighter wording: "a model would have expected fewer than six about three times in four".
2. "three goals inside 34 minutes" can be read as "by the 34th minute", which is wrong (two goals by then). Suggest "three goals in the 34 minutes from the 15th".
3. "A spell after the hour when Málaga created most of their chances, two of the best of them on the break, at 0-3."
   - "Two of the best" holds only as Niño's top xG (0.56) plus Larrubia's top xGOT (0.34); in xG terms Larrubia's 67' shot was 0.03.
   - The two 78' shots came at 0-4.
   - Consider "the two most dangerous of them on the break, both at 0-3".
4. "Six of the seven big chances were scored because six of them were close enough to be scored." This is circular. It was a check-b note and remains unfixed.
5. "Rodri, Koundé and Rodri again moved the ball across the edge of the box". Those passes were 22-33 m out. "Across the front of the area" would be more exact (same wording on card 06).
6. "Against a side with a striker in form" and "Flick's back line held its nerve and its position" are not data. They are harmless but unsupported.
7. The heading "A Bench That Scored the Second Half" is slightly loose: the bench scored two of the three second-half goals and assisted the third. "Shaped" would be exact.
8. "Count the substitutes' contribution … in 32 minutes" ignores Bernal (45') and Gavi (16'). "The three 58th-minute substitutes" would be exact.
9. "whose goals-prevented figure reads worse than any other on the night": the only other keeper is Joan García (+0.41).
10. Two headings are generic rather than match-specific: "What the Scoreline Flatters, and What It Punishes" and "The Last Line of the Ledger". Consider tying them to the match, for example "Fermín's Goals, Gordon's Graft: What the 0-6 Flatters and Punishes".
11. Style:
    - "It looks like eight hundred and ninety-seven passes to 214" mixes words and digits.
    - The headline's "Barca win 0-6" puts the loser's score first. House examples put the winner's score first ("win 6-0").
    - "thoroughly earned" is a Gemini intensifier.
12. Charts, cosmetic:
    - 12: the "Rodri"/"Fermín" labels touch, and "Balde" is detached from marker 3.
    - 07: arrowheads sit under the labels.
    - 19: "Poss. lost" is shaded with "higher = darker", so Fermín's worst value is the most highlighted.
    - 14: shows "4.41 v 1" instead of "1.00".
    - draft.md (hidden only) still carries stale trace values (Gordon 0.0573, Jesus 0.9136, Fermín 1.2188/0.0207) and quote refs SWEEP #1/#4, which should be F1/F5. These do not affect final.md.
