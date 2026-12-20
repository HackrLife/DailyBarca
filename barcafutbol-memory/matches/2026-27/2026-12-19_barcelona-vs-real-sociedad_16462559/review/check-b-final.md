# Checker B, final pass (analysis, house rules, visuals): Barcelona 3-0 Real Sociedad (event 16462559)

Checked: `review/final.md` (whole piece, diffed line by line against `verified-pre-gemini.md`), `reconcile.md`, `check-b-r2.md`, `sweep.md`, charts 08, 12 and 16 (opened), and `raw/*.json` `["items"][0]`. Every number in the body, alt text and captions was recomputed from raw.

## Round-2 errors: status

| # | Round-2 error | Status in final |
|---|---|---|
| 1 | Raphinha pre-red xG not like for like | Fixed (line 60: three shots, 0.95 xG; 2.07 total checks: 1.122 + 0.952) |
| 2 | "did not change anything until half-time" | Fixed (line 71: "waited until half-time to make a substitution") |
| 3 | "Barça did not sit back" | Fixed (line 76: "did not stop attacking") |
| 4 | Standfirst overclaim | Fixed in frontmatter and body ("with Real Madrid still to play") |
| 5 | Radar intro subject | Fixed (line 120, Real Sociedad named) |
| 6 | Offside reading as fact | Fixed (line 141, "suggesting") |
| 7 | Line 155 walk-through and contradiction | Fixed (line 155) |
| 8 | Bench intro read as usual-vs-this | Fixed in the verified draft, but the Gemini pass rewrote it into an ambiguous sentence. See new error 1 |
| 9 | Chart 08 labels | Fixed. Shirt numbers sit in the markers and the roster key is in the chart footer. Nothing overlaps: 20 and 17 touch but both are readable. Sides, formation and positions match raw (Adeyemi 14 furthest forward on the right, 18 and 24 on the left, 16 level with 24, 5 behind) |
| 10 | "Close to exactly" | Fixed ("Almost exactly.") |
| 11 | "made a big chance" | Fixed ("created a big chance") |
| 12 | Chart 12 "0.9" | Fixed. The axis reads "2.85 v 0.90", and the other labels match raw (pass accuracy 683/736 = 92.8, 403/452 = 89.2) |
| 13 | Chart 16 overlap | Fixed. The 33' blocked square is lifted clear of the 5' FK goal and still sits at x 0.056 in Raphinha's band |
| 14 | "long balls when the press came" | Fixed in the verified draft, but Gemini changed "way through" to "route through", so the drift is back. See new error 3 |

The chart 08 alt text still matches the chart: Adeyemi furthest forward, Rodri level with Eric García (x 43.8 v 42.1) and about ten metres ahead of Cubarsí (9.2 units, about 9.7 m), Eric García wide left, the Gerard Martín note, and Sučić (58.3) and Oyarzabal (53.3) just past halfway. The caption is accurate. The roster key is in the image footer, not the md caption, which is fine.

## Analysis: verified against raw

All of these match raw: momentum 28/37 and 4/16, the low of -76 at 79', and the second half 24/46. Pre-red shots 11 for 2.258 against 4 for 0.415. From 38' to half-time, 4 for 0.277 against 2 for 0.112. Adeyemi's four shots are all before 38'. The second half: 5 for 0.321 against 5 for 0.376, possession 59%, accurate passes 343 to 232, long balls 32 attempted against 18 before the break, final-third entries 46/12 then 18/29, and tackles 3 to 11. Remiro -1.084 and xGOT 1.92 (the sum of the seven on-target xGOT values is 1.915). Livaković 3 saves, 0.4336, 27 minutes. Goalkeepers combined 0.033 + 0.434 = 0.47. Big chances 1st half 0/2nd half 1 for La Real. Rodri 104/108, 120 touches, 4 lost, 10/11 long balls, 57/59, 3 key passes, 0.787 xA, 3-0 duels, rating 10. Team xA is 1.60, and Gerard Martín's 0.237 is second. Eric García 101 touches, second. Fermín 3/4 and Olmo 5/8 duels. Pedri 37/39. Cubarsí 74/75 with six clearances. Koundé 4 interceptions. Offsides 5, 4 of them in the 2nd half. Cancelo: one shot on target out of three, and 1 duel won against 6 lost. Espart 25/25. Sučić 6 shots, 4 on target, 0.477, 6.9, the best away rating. Guedes one big chance created. Average positions for line 65 and line 83. Every quote and reported item is in sweep.md.

There is no new overreach in the analysis apart from error 2 below.

## House rules

**Structure.** THE THREE ACTS. The scene-setter carries 01. Act One has 05, 06, 03 and 16. Act Two has 02 and 08. Act Three has 10, 07, 04, 11, 09 and 12. The Players has 13, 18, 14, 15 and 17. The close is on Act One. All six headings are specific to this match. Pass.

**Banned items.** Searched by pattern: no em-dashes or en-dashes, no "Sofascore" in the text, meta, headings, alt text or captions (it appears only in the chart images' source credit), no "the chart shows", no "tells you", and no body bullet lists (the frontmatter tag list is YAML). No chart walk-through. No one-line emphasis sentences (the one-sentence paragraphs are chart intros, plus line 148, a data sentence; see advisory). "Barca" in the headline and "Joan Garcia" in Flick's quote are kept as briefed.

**Chart intros (18 body charts, final order).**

| # | Chart | Intro | Type |
|---|---|---|---|
| 1 | 01 momentum | "Of the first 37 minutes, 28 tilted Barça's way" | number first |
| 2 | 05 goal 1' | "The sequence is worth seeing whole, because the man who supplied it is the reason this review exists." | close-up then widen |
| 3 | 06 goal 5' | "from a spot the model rates a 0.04 chance... 0.02" | number first |
| 4 | 03 xG race | "Was 2-0 a fair reflection of what unfolded before the red card?" | plain question |
| 5 | 16 Adeyemi v Raphinha | "Within that total, the finishing cancelled itself out." | consequence first |
| 6 | 02 goal timeline | "both sides had used six substitutes, one of them forced on each side" | number first |
| 7 | 08 average positions | "Where were they all standing, across the night?" | plain question |
| 8 | 10 halves | Flick's "increíble" tested | quote tested |
| 9 | 07 goal 51' | "That chance was worth 0.02 xG. Two of Barça's three goals..." | number first |
| 10 | 04 shot map | "A game with this many chances finished 3-0 rather than closer partly because of one goalkeeper." | consequence first |
| 11 | 11 xG card | "how much of the night did Barça actually control?" | plain question |
| 12 | 09 match stats | "The rest of the full-time count runs along the same lines" | close-up then widen |
| 13 | 12 radar | "Real Sociedad had an extra man... would usually lead on most measures" | usual-vs-this |
| 14 | 13 Rodri pizza | "Start with one number: 104 of 108" | number first |
| 15 | 18 midfield | "What did the rest of the midfield contribute alongside him?" | plain question |
| 16 | 14 creators | "Raphinha led everyone on the pitch with four key passes...; Rodri followed with three." | number first |
| 17 | 15 creator-finisher | "Usually the creators and the finishers in a side are different players" | usual-vs-this |
| 18 | 17 bench | "Between the red card and the goalkeeper's injury, more of the night fell on the bench." | consequence first (after fix 1) |

No two consecutive charts share an intro type. Error 1's fix keeps #18 as consequence first.

## Error list (4)

All four came in with the Gemini polish. They are not in `verified-pre-gemini.md`.

1. **Line 157: the bench intro is ambiguous (round-2 #8 regressed).** "Between the red card and the goalkeeper's injury" reads as the time span from 38' to 63'. In that window the bench made one change (Cancelo at 46'), so the sentence says the opposite of what it means.
   Replace `Between the red card and the goalkeeper's injury, more of the night fell on the bench.` with `The red card and the goalkeeper's injury put more of the night on the bench.`

2. **Line 92: overclaim.** "went long whenever the way through was shut" makes it universal. The data show more long balls (32 attempted against 18 before the break), not a rule. Replace `and went long whenever the way through was shut.` with `and went long when the way through was shut.`

3. **Line 172: wording drifts again (round-2 #14 regressed).** "route through" no longer matches Act Three's "way through". Replace `the long ball when the route through was shut` with `the long ball when the way through was shut`.

4. **Lines 46 and 58: "logged" survives, although reconcile.md says it was reverted.** This is Gemini's bookkeeping register, and the reconcile log records it as changed to "had"/"made". Make the copy match the log.
   - Line 58: replace `Barça logged 46 final-third entries` with `Barça had 46 final-third entries`.
   - Line 46: replace `He did not, logging the first entry in a ledger that ends badly for him.` with `He did not, and that was the first entry in a ledger that ends badly for him.`

## Advisory (not counted)

- `final.md` has no `<!-- src: ... -->` comments. They were present in `verified-pre-gemini.md` and were not re-inserted after the Gemini pass. If the house keeps source comments in the final copy (round-2 fix 7 said "keep the src comment"), re-insert them from the verified draft. The paragraph positions are unchanged.
- Line 83, "Mostly where they started.": average positions cannot show starting positions (carried over from round 2). Consider `Mostly where the 4-3-3 put them.`
- Line 30, "five straight wins behind them": this is true (the form field caps at five), but the sweep calls it the twelfth straight win in all competitions.
- Line 120, "the hallmarks of a side without the ball": the verified draft had "the measures of". A 51-49 duel share is hardly a hallmark. Consider reverting.
- Line 148 is a one-sentence paragraph after chart 14. It carries data, so it is not an emphasis line, but it could be merged into line 143 if the house rule is read strictly.
