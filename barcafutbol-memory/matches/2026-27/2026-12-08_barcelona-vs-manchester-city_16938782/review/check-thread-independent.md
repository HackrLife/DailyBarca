# Independent check: THREAD_READY.md (Barcelona 2-1 Man City, event 16938782)

Source: ../raw/*.json only (meta, meta-extra, statistics, lineups, incidents, shotmap, momentum, averagePositions, team-2817-postmatch-lastMatches+nextMatches+squad). Own Python. Writer check files not used.

## Data items checked (all PASS)

| Item | Raw value | Result |
|---|---|---|
| Score 2-1, HT 1-0, home Barça | meta | PASS |
| Goals 34' Fermín (header, situation regular, no assist1), 73' Haaland (header, set-piece, no assist1), 78' Raphinha (assist1 Olmo, left foot) | incidents + shotmap | PASS |
| Goal xG 0.2779 / 0.2458 / 0.2652 -> 0.28 / 0.25 / 0.27 | shotmap | PASS |
| "4 minutes 58 seconds" | incidents have no seconds on goals; shotmap timeSeconds 4353 (Haaland) -> 4651 (Raphinha) = 298 s | PASS (source is shotmap timeSeconds) |
| xG 1.34 v 0.82; shots 16 v 8; on target 6 v 6; big chances 4 v 3; possession 58% | statistics ALL | PASS |
| 1st half xG 0.79 v 0.13; 2nd half 0.55 v 0.69 | statistics 1ST/2ND | PASS |
| Aerials City 8/10 (full match; 2nd half 3/4) | statistics | PASS (see error 2 on wording) |
| Woodwork City 2 (Enzo Fernández 1, Khusanov 1), Barça 0 | statistics + lineups hitWoodwork | PASS |
| GK: García 5 saves, GP 0.4879, 7.4; Donnarumma GP -0.228 | lineups | PASS |
| 66' subs Semenyo>Doku, Lewis>Nunes, Cherki>Enzo (City, Maresca) | incidents, meta | PASS |
| From 66': City 4 shots (67', 73', 88', 90+2') xG 0.3933; Barça 2 (Raphinha 68', 78') xG 0.3616. No shot falls in minute 66 (last before is Ndiaye 65', 3897 s), so inclusive/exclusive of 66 gives the same result | shotmap | PASS |
| Momentum 73..78 = -11,-19,-17,-35,-15,-21 (6 readings, all negative = City; positive = home confirmed by Barça-positive spell around Fermín goal). Longest 2nd-half City run (6). 72' = +1, 79' = +28 | momentum | PASS |
| Winner build-up: 6 actions Rodri pass, Adeyemi pass, Raphinha pass, Adeyemi pass, Olmo pass (isAssist), Raphinha goal | incidents footballPassingNetworkAction | PASS (see error 3 on "switched") |
| Raphinha 90 min, 7 shots, xG 0.5534, rating 8.0 (top; POTM) | lineups/shotmap/meta | PASS |
| Olmo xA 0.434, 2 big chances created | lineups | PASS |
| Adeyemi 8 progressive carries, 5/10 contests won, 7.5 | lineups | PASS |
| Haaland 2 shots, 2 on target, 1 goal, 7.5 | lineups | PASS |
| Next: Málaga CF v FC Barcelona, LaLiga, startTimestamp 1797096600 = Sat 2026-12-12 17:30 UTC | nextMatches | PASS |
| Missing: Lamine Yamal, Pedri, Frenkie de Jong all type "missing" | lineups home missingPlayers | PASS |
| Shape: Barça 4-3-3; avg Y: Koundé 21.5, Adeyemi 25.3 (right), Raphinha 41.8, Fermín 49.7, Rodri 46.4, Olmo 60.1, Gordon 80.0 (left); Gordon off 70' for Bernal | averagePositions, incidents | PASS for named roles; see error 5 |

## Rules (all PASS)
Lengths (Python len): 325, 266, 340, 310, 294, 354, 297 (all <=500). No "!". Emoji: 1 (🧵 on post 1). Hashtags: 3, post 7 only. No we/us/our. No "Sofascore"/"Data:" in posts.

## Charts (all PASS)
All four 3600x2025 (16:9). Credit "Dev Das · BarcaFutbol · @HackrLife" bottom right; "Data: Sofascore" small dark grey bottom left; Sofascore not in title/subtitle/legend; no clipping.
- x-20 score card: 2-1, HT 1-0, scorers/minutes, 1.34 / 16 / 4 / 58% match raw.
- x-04 xG race: end labels 1.34/0.82; Fermín goal marker at cumulative 0.68 (= raw sum to 34'); goals at 34/73/78.
- x-12 shot map: 8 City shots, goals labelled correctly, all three goals inside the box (x 94.3, 89.3, City 3.0).
- x-02 momentum: sign convention right (Barça up), 73'-78' bars all City, 66' and 70' sub lines correct.

## OPEN ERRORS (exact replacements)

1. Post 1, overreach. "Against the run of play" overstates a 5-minute momentum window in a match Barça led on xG 1.34 v 0.82; City had no shot between the equaliser and the winner.
   Replace: `Barça scored against the run of play, not on top of it.` -> `Barça scored while City were on top.` (post becomes 306 chars)

2. Post 2, ambiguous pairing. The 8/10 aerials figure is full-match but sits in a second-half sentence (2nd half alone was 3/4).
   Replace: `won 8 of the 10 aerial duels.` -> `won 8 of the 10 aerial duels across the match.` (283 chars)

3. Post 3, wording not supported. Rodri's pass goes from y 55 (central) to y 13.6 (right); that is centre to wing, not a switch of flank.
   Replace: `Rodri switched it to Adeyemi on the right` -> `Rodri found Adeyemi on the right` (331 chars)

4. Post 4, "control" is asserted from momentum alone. Make it state the measure.
   Replace: `Barça did not win back control before the winner.` -> `Barça did not get one positive momentum reading between 73' and the winner.` (336 chars)

5. Post 7, speculation plus omission. "That may be the shape he has for a while" is a forecast the data cannot support, and the shape description leaves out Gordon (started on the left, off at 70' for Bernal, so the shape at the winner was different).
   Replace: `Flick won this with Olmo beside Rodri and Fermín, Adeyemi on the right and Raphinha through the middle, and that may be the shape he has for a while.` -> `Flick won this with Olmo beside Rodri and Fermín, Adeyemi on the right, Gordon on the left until 70' and Raphinha through the middle.` (281 chars)

Advisory (not blocking): Post 4 header "The minute that settled it." does not say which minute; consider `The 12 minutes that settled it.`
