# Checker B, round 2 (analysis and visuals): Barcelona 3-0 Real Sociedad (event 16462559)

Checked: `review/draft.md` (whole piece, against `draft-r2.md` and both round-1 reports), all 19 PNGs in `review/charts/` (each opened, including the re-rendered 08 and 09), `review/sweep.md`, `../../STRUCTURES.csv`, and `raw/*.json` (`items[0]`). Every number was recomputed in Python from raw. No re-pull: the data are identical to run kxWJytMOR8z4wZdoj.

## Round-1 fixes: status

These are applied and correct: the sub count (six each, one forced each), "Close to exactly" and "cancelled itself out", Pedro Martín as context, the Eric García reading, the strikers line deleted, the long-ball contradiction, the third goal on the break at five minutes, Gerard Martín second on xA, the Raphinha "both" claim, the radar metrics, the 12 and 02 alt texts, the 09 subtitle, 04 now introduced consequence first, 09 and 12 moved into Act Three, the close hedged, Gordon inside-left, the "Rodri made three" fragment, "It took 34 seconds", the Matarazzo gloss and its source comment, the "tells the story" line, and the specific close heading. "Barca" and "Joan Garcia" are kept as house style and as the verbatim source, as briefed. Not counted as errors.

Not fully fixed: the chart 08 labels (error 9) and the chart 16 overlap (error 13).

## Analysis: verified

All of these match raw: momentum 28/37 and 4/16, low of -76 at 79'. Pre-red shots 11 for 2.26 xG against 4 for 0.42. From 38' to half-time, 4 for 0.28 against 2 for 0.11. The halves figures. Long balls 18 then 32 attempted. Accurate passes 343 to 232 in the second half. Tackles 6 to 18. Remiro -1.084 and Barça xGOT 1.92. Livaković 3 saves, +0.43, 27 minutes. Shots 20 to 11, 15 inside the box to 4. The player lines for Rodri, Fermín, Olmo, Pedri, Eric García, Cubarsí, Koundé, Cancelo, Espart, Sučić and Guedes. Offsides 5, four of them after half-time. Six subs each. The standings: Barça 51 from 18, 17-0-1, Madrid 40 from 17. Fixtures on 2 Jan and 6 Jan. Every quote is found in sweep.md.

## House rules

**Structure.** THE THREE ACTS. Short scene-setter with 01. Act One has 05, 06, 03 and 16. Act Two has 02 and 08. Act Three has 10, 07, 04, 11, 09 and 12. The Players has 13, 18, 14, 15 and 17. The close is on Act One, with a specific heading. Pass.

**Rotation.** The last four are THE QUESTION, THE MOMENT, THE LEDGER and ONE PLAYER'S EVENING. THE THREE ACTS was last used 2026-11-22, eight reviews back. The opening and first chart are not repeats. Pass.

**Banned items.** There are no em- or en-dashes, no Sofascore in the text, headings, captions or meta, no bullets, no "the chart shows" and no "tells you". There is one walk-through ("sit together among the finishers", error 7).

**Chart intros (18 body charts, in order).**

| # | Chart | Intro | Type |
|---|---|---|---|
| 1 | 01 momentum | "Of the first 37 minutes, 28 tilted Barça's way..." | number first |
| 2 | 05 goal 1' | "The move is worth seeing whole, because the man who supplied it..." | close-up then widen |
| 3 | 06 goal 5' | "...a position the model gives a 0.04 chance... 0.02" | number first |
| 4 | 03 xG race | "Was 2-0 a fair reflection...?" | plain question |
| 5 | 16 Adeyemi v Raphinha | "Inside that total the finishing cancelled itself out..." | consequence first |
| 6 | 02 goal timeline | "...both sides had used six substitutes, one of them forced on each side" | number first |
| 7 | 08 average positions | "Where were they all standing, across the night?" | plain question |
| 8 | 10 halves | Flick's "increíble" tested | quote tested |
| 9 | 07 goal 51' | "A chance worth 0.02 xG. Two of Barça's three goals..." | number first |
| 10 | 04 shot map | "A game with this many chances ended 3-0 rather than closer partly because of one goalkeeper." | consequence first |
| 11 | 11 xG card | "How much of the night did Barça control...?" | plain question |
| 12 | 09 match stats | "The rest of the full-time count follows the same lines..." | close-up then widen |
| 13 | 12 radar | "A side with an extra man... would usually lead almost everywhere..." | usual-vs-this |
| 14 | 13 Rodri pizza | "Start with one number: 104 of 108" | number first |
| 15 | 18 midfield | "What did the rest of the midfield do...?" | plain question |
| 16 | 14 creators | "Raphinha made four key passes...; Rodri made three." | number first |
| 17 | 15 creator-finisher | "Usually the creators and the finishers... are different people" | usual-vs-this |
| 18 | 17 bench | "The bench had to do more than usual, because of the red card..." | consequence first, but "than usual" reads as usual-vs-this right after #17 (error 8) |

Once error 8 is fixed there are no consecutive repeats.

## Charts

All 19 were opened. Each has the correct match subtitle and the credit "Dev Das · BarcaFutbol · @HackrLife" bottom right. "Data: Sofascore" is small and dark grey bottom left on all of them. No clipping.
- **08 (re-rendered):** the data and sides are correct and the alt text matches. The labels are still inconsistent (error 9).
- **09 (re-rendered):** the values are right and the new subtitle is right. Pass.

The other charts match the prose and alt text, apart from errors 13 and 14.

---

## Error list (14)

1. **Act One, line 60: not like for like.** "Inside that total" refers to the pre-red-card 2.26 xG. But Raphinha's "four shots worth 1.20 xG" includes his 69' shot (0.24), which falls in Act Three. Before the red, Raphinha had 3 shots worth 0.95. Adeyemi had 1.12. Together that is 2.07 xG and two goals, so the conclusion still holds on the right numbers.
   Replace `Raphinha, from four shots worth 1.20 xG, scored twice, and one of his goals came from the free kick the model barely rated, so between them the two finishers ended level with the model.` with `Raphinha, from three shots worth 0.95 xG before the red card, scored twice, and one of his goals came from the free kick the model barely rated, so between them the two finishers ended level with the model.`
   Chart 16 and its alt text cover the whole match and can stay.

2. **Act Two, line 71: contradicts the sweep.** Sweep item 3 has Flick saying the team changed shape and dropped deeper after the red card. Replace `Flick did not change anything until half-time, then took off Adeyemi` with `Flick made no substitution until half-time, then took off Adeyemi`.

3. **Act Two, line 78: contradicts Flick and the draft's own Act Three.** Flick described dropping deeper with six back. Replace `Barça did not sit back.` with `Barça did not stop attacking.`

4. **Standfirst (frontmatter and body): overclaim.** Sweep item 16 says Madrid play on Sunday and have a game in hand, so "11 points clear going into 2027" is not established. Replace `How a match played in three acts ended with Barça 11 points clear going into 2027` with `How a match played in three acts left Barça 11 points clear, with Real Madrid still to play`. The close's "11 clear of Real Madrid, who have a game in hand" is correct.

5. **Radar intro, line 121: the subject is ambiguous.** "A side with an extra man" reads as Barça. Replace `A side with an extra man for more than half the match would usually lead almost everywhere once the numbers are scaled against each other. La Real led on only two counts,` with `Real Sociedad had an extra man for more than half the match, and a side in that position would usually lead on most measures once the numbers are scaled against each other. La Real led on only two counts,`.

6. **Players, line 141: a reading stated as fact.** Replace `which says the back line was still stepping up with ten men` with `which suggests the back line was still stepping up with ten men`.

7. **Line 155: walk-through and an internal contradiction.** "sit together among the finishers" reads the dots off the chart. "His four key passes were low-value chances" conflicts with chart 14, which shows Raphinha creating a big chance.
   Replace the whole paragraph text (keep the src comment) with: `Raphinha and Adeyemi were the finishers, 1.20 and 1.12 xG with almost no expected assists, 0.05 and 0.07; Rodri was the reverse, 0.79 xA from no shots. The model gives Raphinha's four key passes only 0.05 xA between them, although one of them made a big chance and another set up Cancelo's goal.`

8. **Line 157: intro type repeats.** "more than usual" makes the bench intro read as usual-vs-this, straight after chart 15's usual-vs-this. Replace `The bench had to do more than usual, because of the red card and the goalkeeper's injury.` with `The red card and the goalkeeper's injury put more of the night on the bench.` That makes it cleanly consequence first.

9. **Chart 08: labels still inconsistent after the re-render.** "Gordon" sits to the right of #17, directly above Fermín's #7, so it can be read as #7's name. "Gorrotxategi" sits to the right of #4. "Raphinha" and "Guedes" sit above their markers, while every other name is below. Put every name directly under its own marker, nudging #7 down or #17 left so "Gordon" clears Fermín, and re-render.

10. **Grammar, line 58.** Replace `Close to exactly.` with `Almost exactly.`

11. **Grammar, line 136.** Replace `and made a big chance from centre-back` with `and created a big chance from centre-back`.

12. **Chart 12 label consistency.** The xG axis label reads `2.85 v 0.9`; the rest of the piece uses `0.90`. Format it as `2.85 v 0.90` and re-render.

13. **Chart 16 overlap (carried over from round 1).** Raphinha's 5' goal circle and the 33' blocked square still touch. Offset the blocked marker vertically or draw it behind, and re-render.

14. **Line 172: wording drifts from the rest of the piece.** The close still says `long balls when the press came`, while Act Three says Barça `went long when the way through was shut`. The data show more long balls, not a press. Replace `long balls when the press came` with `the long ball when the way through was shut`.

## Advisory (not counted)

- Line 30: "five straight wins behind them" is true (the form field caps at five), but the club calls this the twelfth straight win in all competitions. Consider `on a run of 11 straight wins in all competitions`.
- The close's "make the next 52 minutes about control rather than survival" sits awkwardly next to the scene-setter's "still had to survive a hard last quarter of an hour". Consider `about control rather than a chase`.
- Line 83, "The answer is mostly where they started": average positions cannot show starting positions. Consider `The answer is mostly where the 4-3-3 put them.`
