# Checker A (data), final pass: Barcelona 3-0 Real Sociedad (event 16462559)

I checked `review/final.md`, which is byte-identical to `barcelona-3-0-real-sociedad-match-review.md`. Every figure was recomputed in Python from `raw/*.json` (`items[0]`). Quotes and press claims were checked against `review/sweep.md`. I compared the file with `verified-pre-gemini.md` sentence by sentence.

**Result: about 165 items checked. 0 wrong numbers, 4 Gemini wording errors, 2 earlier precision errors, 1 note on reconcile.md.**

The number check passes. The multiset of every number in the prose is identical before and after Gemini, and so are the proper names. Headings, alt texts and captions are unchanged from the verified version. All round-2 Checker B fixes are in except "made no substitution" (see E3).

## Verification table

| # | Claim (final.md) | Raw source / recompute | Result |
|---|---|---|---|
| 1 | 3-0, HT 2-0, LaLiga 26/27 R17, 19 Dec, Spotify Camp Nou, 4-3-3 v 4-4-2, Matarazzo | details.json | PASS |
| 2 | Rodri 10 rating ("perfect night", "Rodri's 10") | details playerOfTheMatchRating 10; lineups rating 10 | PASS |
| 3 | Raphinha twice before the clock reached six / inside five minutes / two goals in five minutes | shotmap timeSeconds 34 and 286 | PASS |
| 4 | "It took 34 seconds"; "Four minutes later" | 34 s; 286−34 = 252 s | PASS |
| 5 | Red card on 38 minutes, yellow first, then VAR | incidents card red 38, varDecision cardUpgrade 37; sweep item 8 | PASS |
| 6 | 52 minutes plus stoppage with ten | 90−38 | PASS |
| 7 | 11 clear, Real Madrid still to play / game in hand; 51 pts, 18 games, 17 wins | standings: Barça 18, 17-0-1, 51; RM 17 played, 40 | PASS |
| 8 | Missing: Lamine (muscle injury), De Jong, Christensen, Bardghji | lineups missingPlayers; squad injury reasons | PASS |
| 9 | Front three and midfield named | lineups starters | PASS |
| 10 | Top on 48 points, five straight wins | squad pregameForm value 48, position 1, WWWWW | PASS |
| 11 | Momentum: 28 of first 37 minutes; 4 of last 16 (76' to the end) | graphPoints 1–37: 28 > 0; 76–90.5: 4 of 16 | PASS |
| 12 | Momentum alt: low of −76 at 79'; goals at 1, 5, 51 | min value −76 at minute 79 | PASS |
| 13 | Goal 1 move: Olmo back to Cubarsí → Koundé → Adeyemi → Rodri (in the box, right) → Raphinha on the goal line | passing network time 1 (Rodri x92.4 y27.3, isAssist; Raphinha x97 y51) | PASS |
| 14 | Goal 1 xG 0.86, xGOT 0.99, about 3 m | 0.861 / 0.989; x = 3 | PASS |
| 15 | Free kick: left foot, low-left, xG 0.04, xGOT 0.02, about 33 m | 0.035 / 0.024; (24.7, 19.2) → 33.3 m | PASS (see E2 on "driven") |
| 16 | Matarazzo quotes "No estoy nada contento…" and "muy fácil" | sweep item 11 | PASS (SNIPPET) |
| 17 | xG race 2.53 v 0.53 at HT; 2.85 v 0.90 at FT | statistics 1ST/ALL; shotmap sums 2.533/0.527 and 2.855/0.903 | PASS |
| 18 | Before 38': 11 shots for 2.26 v 4 shots for 0.42 | shotmap time < 38: 11 for 2.257; 4 for 0.415 | PASS |
| 19 | First-half final-third entries 46 v 12; 12 of 15 shots inside the box | 1ST finalThirdEntries; totalShotsInsideBox 12; shots 15 | PASS |
| 20 | Adeyemi: 4 shots, 45 min, 1.12 xG, 0.62 chance at 26' saved, no goal | lineups; shotmap 0.619 save | PASS |
| 21 | Raphinha: 3 shots worth 0.95 before the red; combined 2.07 | 0.861+0.035+0.056 = 0.952; +1.122 = 2.074 | PASS |
| 22 | Alt 16: Raphinha 4 shots for 1.20 | lineups 1.1955 | PASS |
| 23 | Average positions: Adeyemi furthest forward on the right; Raphinha central; Gordon inside-left, narrower than Olmo | Adeyemi x68.6 y32.7; Raphinha 63.1/50.2; Gordon 58.5/57.2; Olmo 59.2/63.1 (high y = left, Gerard Martín y85.7) | PASS |
| 24 | Eric García well left of Cubarsí, about 8 m higher; Rodri level with Eric, about 10 m ahead of Cubarsí | 42.1 v 34.6 → 7.8 m; Rodri 43.8 → 9.6 m | PASS |
| 25 | Cancelo held the touchline; Sučić and Oyarzabal around halfway | Cancelo y83.0; Sučić x58.3, Oyarzabal x53.3 | PASS |
| 26 | Gerard Martín foul ("inadvertently"), Archivo VAR quote, Pedro Martín quote | sweep items 8 and 9 | PASS (SNIPPET) |
| 27 | Gorrotxategi off at half-time (injury) | incidents sub 46, injury true | PASS |
| 28 | First substitution at half-time: Adeyemi off, Cancelo on | incidents: first home sub 46 | PASS (see E3) |
| 29 | Six subs each, one forced each | home: 46, 63 (injury), 72, 72, 82, 90; away: 46 (injury), 56, 72, 79, 90, 90 | PASS |
| 30 | Red card to HT: 4 shots for 0.28 (Olmo, Gordon, Fermín ×2) v 2 for 0.11 | 0.091+0.031+0.032+0.123 = 0.277; 0.037+0.075 = 0.112 | PASS |
| 31 | "eight minutes plus five of stoppage time" | injuryTime 45 length 5 | PASS |
| 32 | Flick quote "increíble" (defending against 11) | sweep item 3 (contradiction 9 on wording) | PASS (SNIPPET) |
| 33 | Second half: 59% possession; 343 v 232 accurate passes; shots 5–5; xG 0.32 v 0.38 | 2ND stats | PASS |
| 34 | Final-third entries 12 → 29 (RS) and 46 → 18 (Barça); long balls 18 → 32 | 1ST/2ND finalThirdEntries; accurateLongBalls 10/18, 21/32 attempted | PASS |
| 35 | 2nd-half tackles 11 v 3 | 2ND totalTackle 3/11 | PASS |
| 36 | Flick: dropped deeper, at times six back, defended as a unit | sweep item 3 context (paraphrase) | PASS |
| 37 | Halves alt: 65/35, 59/41; 15–6, 5–5; 46–12, 18–29; 364–196, 372–256; tackles 3–7, 3–11 | statistics 1ST/2ND | PASS |
| 38 | Goal 3 at 51': Raphinha assist, counter, right foot, outside the box, top right, xG 0.02, xGOT 0.07, about 27 m | incidents assist1; shotmap 0.021/0.066, high-right, (23.9, 37) → 26.6 m; club report "swift counterattack" | PASS |
| 39 | "five minutes into his evening" | 3025 s = 50:25, on at 45:00 | PASS |
| 40 | Two of three goals from chances of 0.04 or less | 0.035, 0.021 | PASS |
| 41 | Remiro −1.08 goals prevented; Barça xGOT 1.92 | ALL goalsPrevented −1.08; 1.92 − 3 = −1.08 | PASS |
| 42 | Shots 20 v 11; inside the box 15 v 4; seven of RS's from outside; RS's one big chance came in the 2nd half | ALL stats; 2ND bigChanceCreated away 1 | PASS |
| 43 | Joan García off injured at 63' (Cubarsí knee) → Livaković | incidents 63 injury; sweep item 7 | PASS |
| 44 | Strongest RS spell from 76' | lowest rolling 5- and 10-minute windows both start at 76' | PASS |
| 45 | Sučić 78' chance 0.21, saved by Livaković; Herrera post at 90+5 | shotmap 0.213 save; 90+5 post (5683 s) | PASS |
| 46 | Livaković: 27 min, 3 saves, +0.43 | lineups | PASS |
| 47 | xG card: 2.85/0.90, xGOT 1.92/0.47, big chances 3/1, shots 20/11, on target 7/4; GP +0.47 / −1.08 | ALL stats; 0.0328 + 0.4336 = 0.466 | PASS |
| 48 | Touches in box 42 v 19 | ALL | PASS |
| 49 | "Almost all of that margin was built in the first half" | 1H margin 2.00 > total 1.95 | PASS (advisory A2) |
| 50 | Tackles 6 v 18; match-stats alt values (61/39, 683/403, 64/41, 47/42) | ALL stats | PASS |
| 51 | Radar: Barça ahead on possession, xG, SoT, FTE, pass accuracy (92.8 v 89.2); RS ahead on tackles 18–6 and duels 51–49% | chart-data 12, recomputed | PASS |
| 52 | "La Real led on only two counts" | true on the radar's 7 axes only | FAIL (E5) |
| 53 | Rodri 104/108, 120 touches (most on pitch; next Eric García 101), 4 losses of possession | lineups accuratePass, touches, possessionLostCtrl | PASS |
| 54 | Rodri long balls 10/11, opposition half 57/59, 3 key passes, 1 big chance, assist, xA 0.79 match-high, duels 3/0 | lineups (next-best xA in match: Óskarsson 0.29) | PASS |
| 55 | Pizza set of 10 outfielders with 45+ min; 96.3% | chart-data 13 | PASS |
| 56 | Fermín 63/66, duels 3 of 4; Olmo 68/72, 5 of 8, off at 72' for Pedri; Pedri 37/39 in 18 min | lineups; incidents | PASS |
| 57 | Eric García 101 touches (2nd in team), 80/90, big chance created | lineups | PASS |
| 58 | Cubarsí 74/75, 6 clearances (team-high); Koundé 4 interceptions | lineups | PASS |
| 59 | RS offside 5, four in the 2nd half | offsides ALL 5, 2ND 4 | PASS |
| 60 | Raphinha 4 key passes (most on the pitch); Rodri 3 | lineups (Guedes 3) | PASS |
| 61 | Creators alt: Rodri 0.79 of team 1.60; big chances by Rodri, Raphinha, Eric García | xA sum 1.604; share 49% | PASS |
| 62 | Gerard Martín "second on expected assists", 2 key passes, 0.24 xA, 38 min | 2nd for Barça; 4th in the match | FAIL (E6, precision) |
| 63 | Raphinha 1.20 xG / 0.05 xA; Adeyemi 1.12 / 0.07; Rodri 0.79 xA, no shots | lineups | PASS |
| 64 | Cancelo: one shot on target, the whole 2nd half, lost 6 of 7 duels | shotmap (51 goal, 74 block, 89 miss); duelWon 1, duelLost 6 | PASS |
| 65 | Espart 25/25 after replacing Raphinha; bench alt pairs | lineups; incidents | PASS |
| 66 | Sučić 6 shots, 4 on target, 0.48 xG, 6.9 (RS best); Guedes RS's one big chance | lineups; bestPlayers | PASS |
| 67 | 2.26 v 0.42; "kept 59% of the ball and still found a third goal" | as above | PASS |
| 68 | Gerard Martín: minimum one-match ban awaiting the Competition Committee | sweep item 10 | PASS (SNIPPET) |
| 69 | Joan García broken nose; mask quote; COPE says he is not ruled out | sweep items 6 and 7 | PASS (SNIPPET) |
| 70 | Flick's pre-match hope on Lamine for Espanyol | sweep item 13 (18 Dec press conference) | FAIL (E1, Gemini) |
| 71 | Espanyol away on 2 Jan; Sporting Gijón, Copa R16, four days later | nearEvents 2027-01-02; 2027-01-06 | PASS |
| 72 | "final home game of the year"; "close 2026" | next two fixtures both in 2027 and both away | PASS |

## Errors and exact fixes

**E1. Gemini moved Flick's Lamine comment in time.** Sweep item 13 dates the remark to Flick's pre-match press conference on 18 Dec, the day before the match. Gemini wrote "before kick-off", which reads as match day. The verified text said "before the game".
- Replace: `with Flick hoping before kick-off that Lamine would be available against Espanyol.`
- With: `with Flick saying the day before the match that he hoped Lamine would be available against Espanyol.`

**E2. Gemini added shot power that is not in the data.** The data give only foot, location (low-left), xG and xGOT. "Driven" adds pace. The beIN snippet describes a wide free kick that looked like a cross.
- Replace: `A direct free kick, driven low with his left foot`
- With: `A direct free kick, struck low with his left foot`

**E3. Gemini added intent, and Checker B's round-2 fix 2 is no longer in the text.** The verified wording was "made no substitution until half-time". "Waited until half-time to make a substitution" implies a deliberate hold. The sweep says Flick reorganised the shape after the red card.
- Replace: `Flick waited until half-time to make a substitution, withdrawing Adeyemi and sending on João Cancelo to fill the left side Gerard Martín had vacated.`
- With: `Flick made no substitution until half-time, then withdrew Adeyemi and sent on João Cancelo to fill the left side Gerard Martín had vacated.`

**E4. Gemini turned a tendency into an absolute.** "Whenever" claims every blocked route ended in a long ball. The data show only that long-ball attempts rose (18 to 32) while Barça still completed 343 passes. Checker B's wording was "when".
- Replace: `and went long whenever the way through was shut.`
- With: `and went long when the way through was shut.`

**E5. "Only two counts" is true for the radar, not for the full-time numbers.** This was in the verified draft, but Gemini's added "Instead" makes it read as a general claim. In the ALL statistics, La Real also led on interceptions (7 v 5), aerial duels won (5 v 3), accurate crosses (5 v 2), accurate through balls (3 v 0), fouls (12 v 8) and dribble success (63% v 50%). The claim holds only for the radar's seven axes.
- Replace: `Instead, La Real led on only two counts, tackles and the share of duels won,`
- With: `Instead, La Real led on only two of the seven measures below, tackles and the share of duels won,`

**E6. Gerard Martín is second for Barça, not second overall.** This was in the verified draft. On expected assists he is second for Barça (Rodri 0.79, Gerard Martín 0.237) but fourth in the match, behind Óskarsson (0.290) and Guedes (0.281). The sentence follows Raphinha's "everyone on the pitch" line, so "second" reads as match-wide.
- Replace: `The surprising name sits second on expected assists:`
- With: `The surprising name sits second on Barça's expected assists:`

**E7. reconcile.md and final.md do not agree (not a factual error).** reconcile.md says "posted"/"logged" were changed to "had"/"made". Two instances are still in final.md, and both are Gemini wording:
- `He did not, logging the first entry in a ledger that ends badly for him.` The participle also attaches loosely to Remiro. Use the verified wording: `He did not, and that is the first entry in a ledger that ends badly for him.`
- `Barça logged 46 final-third entries` → `Barça had 46 final-third entries`

## Advisory (not counted)

- **A1.** The momentum alt (01) says "the second half split evenly". That is true by minute count (24 of 47 values positive), but the net value is −149 for Real Sociedad. "Split almost evenly by minute" would be tighter. Not changed by Gemini.
- **A2.** "Almost all of that margin was built in the first half": the first-half xG margin (2.00) is larger than the full-match margin (1.95). "All of that margin" is also accurate. Not changed by Gemini.
- **A3.** Other Gemini changes were checked and introduce nothing the data contradict: "tilted the match", "suddenly faced", "framed it", "strongest spell" (backed by momentum), "kept stepping up" (4 offsides in the 2nd half), "led the team with six clearances", "a match-high 0.79", "only for Livaković to keep it out", "struck the post", "picked out Cancelo", "close 2026", "return away to Espanyol".

## Unverifiable from the raw data

- Every press quote and press claim is SNIPPET in the sweep, never fetched: Matarazzo's quotes, Flick's "increíble" (sweep contradiction 9 flags its wording), the mask quote, Archivo VAR, Pedro Martín, the club's "inadvertently", the minimum one-match ban, COPE on Joan García, the Cubarsí knee, and the Lamine pre-match quote.
- "Rodri, who had kept running" is narrative. The passing network shows only where he received the ball.
- I did not reopen the chart PNGs. Visual-only alt-text details, such as the "goals ringed in gold" on 04, rest on Checker B's round-2 inspection. Every alt-text number was checked against raw.
