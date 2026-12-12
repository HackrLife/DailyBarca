# Check B: analysis, fairness, sourcing, language

Weekly compilation, 13 Dec 2026. Checker B, working independently of Checker A. The piece was not edited.

Files read: clean.md, draft.md (trace comments), sweep.md, notes.md, datapoints.txt, and last week's final.md (for format). Raw spot checks: Málaga 0-6 Barça (16462535, raw/review/) and Barça 2-1 City (16938782, raw/).

## Items checked

1. Analysis. Does each "BarcaFutbol number" follow from the data, test the article's argument, compare like with like, and avoid treating one match as a trend?
2. Fair use and sourcing. Title, author, outlet and link for each pick. Summaries in our own words. Quotes exact and correctly attributed. Article statistics attributed to the article. No SNIPPET item presented as read. No claim about an article that sweep.md does not support.
3. Rules. No "Sofascore". No @DKostanjsak, @NealGardner_ or @RobyPoto. No betting. Varied outlets. About 2,000 words. Headline and standfirst (300 characters or fewer) fit the content.
4. Spelling, grammar, accents and consistency.

## PASS/FAIL

| # | Check | Result |
|---|---|---|
| 1a | Numbers match raw data (spot-checked: scores, scorers and assists, subs, Gavi on for Raphinha at 74', Martín 6 key passes, Olmo 141 touches and 113/116, City xG 1.34 v 0.82, shots 16 v 8, duels 44/85 and 2/10, half splits, Málaga xG 1.00 with 3 big chances, standings, 5-game elite record 3-0-2 and 9-9, La Rosaleda, City equaliser from a set piece) | PASS |
| 1b | Claims follow from the numbers, with no overreach | FAIL (E2, E3, E4) |
| 1c | Comparisons like for like | FAIL (E1) |
| 1d | Each data point adds to or tests the argument | PASS. Every pick has a number that tests it, and the Martín and half-split numbers push back on the articles honestly. |
| 2a | Title, author, outlet and link for all 5 picks. Esteemed Kompany has no byline and the piece says so. GOAL's date is not shown and the piece says so. | PASS |
| 2b | Quotes exact (all 14 quoted strings are verbatim substrings of sweep.md, including the curly apostrophe in "didn’t") and correctly attributed | PASS |
| 2c | Article statistics attributed to the article (O'Hanlon's projections, Shah's goals-against figures) | PASS |
| 2d | No SNIPPET item used (the Guardian, Tactical Football and the Málaga post-match pieces were all left out) | PASS |
| 2e | No claim about an article that sweep.md does not support | FAIL (E5, E6) |
| 2f | Summaries in our own words | PASS with notes (N1). Several sentences track the sweep summaries closely. |
| 3a | No "Sofascore", none of the three banned handles, no betting | PASS |
| 3b | Varied outlets: ESPN, GOAL, Mundo Deportivo, Barca Blaugranes, Esteemed Kompany/Yahoo | PASS |
| 3c | Length: 1,921 words in total, about 1,890 in the body | PASS |
| 3d | Standfirst length: 194 characters | PASS |
| 3e | Headline fits the content | FAIL (E7) |
| 4 | Accents and names (Fermín, Martín, Koundé, Málaga, Barça, Atlético, La Rosaleda) | PASS. No unaccented variants in our own text. "Barca" and "Julian Alvarez" appear only inside quotes or the outlet name, as printed. |
| 4b | Grammar and consistency | PASS with one inconsistency (E8) |

## ERRORS (must fix)

**E1. Goals-against comparison misleads once games played are counted (Shah section).**
Current text: "Good but not excellent is exactly what the table says. After Málaga, Barça have conceded 18 goals in 17 league games. Real Madrid have conceded 14, and Athletic Club and Espanyol 16 each, all having played fewer matches."
The raw standings give Barça 18 in 17 (1.06 a game), Real Madrid 14 in 16 (0.88), and Athletic Club and Espanyol 16 in 15 (1.07). Per game, Barça concede fewer than Athletic and Espanyol. Only Madrid are better. Stating the games played does not fix the problem, because the sentence still invites the reader to rank on totals.
Suggested correction: "Good but not excellent is what the table says. After Málaga, Barça have conceded 18 goals in 17 league games, just over one a game. That is level with Athletic Club and Espanyol (16 in 15) and well behind Real Madrid (14 in 16). Second-best in the league, and still a goal a game."

**E2. One match is treated as proof (Polo section).**
Current text: "Saturday doesn't prove Polo right. City does. Saturday only shows the pairing was no one-off."
A single match cannot prove a selection argument. This is exactly the one-match-as-trend problem.
Suggested correction: "Saturday doesn't prove Polo right, and neither does one night against City. Together they show the pairing was no one-off."

**E3. An unmeasured mechanism is stated as fact (Elgammal section).**
Current text: "His push forward pulled City across and made space for others. Duel and pass counts cannot measure that."
Our data cannot show this, and the paragraph admits as much. Stating it as fact rescues the article's claim without evidence. (The average positions do show Martín higher up the pitch than Koundé, about 42 against 37 on the length axis, so his push forward is visible. What it caused is not.)
Suggested correction: "His average position was higher than Koundé's, so the push forward was real. If it pulled City across and made space for others, duel and pass counts cannot show it." Also change "against a side that let him run" to "against a weaker side".

**E4. "That is a better team, not a lucky one" overstates the evidence (O'Hanlon section).**
Over the match, City's shots on target were worth 1.49 expected goals, and Joan García made 5 saves. Elgammal himself says "García's saves outweighed his part in the equaliser". The next two sentences (woodwork twice) already undercut the claim.
Suggested correction: "That is the better team on the night, though not a comfortable one: City hit the woodwork twice and Joan García had to make 5 saves."

**E5. A claim is attributed to O'Hanlon that sweep.md does not support.**
Current text: "says that in two of those games Barça were not unlucky but 'outplayed'".
The sweep supports only "outplayed" by PSG and Madrid. The contrast "not unlucky" is ours and is presented as his.
Suggested correction: "and says Barça were 'outplayed' in two of them, by PSG and Real Madrid."

**E6. A gender is assigned to an unbylined writer (Esteemed Kompany section).**
The piece has no individual byline, yet our text says "made the point for him" and "the City writer is right about his own team".
Suggested correction: "being one of the three who made the writer's point" and "So the City writer is right about their own team."

**E7. The headline contradicts the body.**
Headline: "The Week Barça Answered the Big-Team Question". The body says the opposite. "A goal difference of zero against the best is a warning, not a reply." "The asterisk has not gone away. It has shrunk." "The knockout rounds will tell us."
Suggested correction: use notes.md alternative 2, "Yes, but against whom? The week's best Barça writing". Or, closer to last week's format: "Barça beat City and Málaga in one week. The five best reads on the big-team question" (notes.md alternative 1).

**E8. Balde is described as a signing (Shah section).**
Current text: "The signings Shah praised then did the rest. Cancelo set up Jesus's first goal, Adeyemi his second, and Balde found Adeyemi for the sixth."
Balde is a La Masia player, not a summer signing.
Suggested correction: "The signings and academy players Shah praised then did the rest. Cancelo set up Jesus's first goal, Adeyemi his second, and Balde, from La Masia, found Adeyemi for the sixth."

## NOTES (should consider)

- **N1. Sentences that track sweep.md closely.** The sweep summaries are our own words, not article text, so these are not lifted text. Still, several sentences follow them almost line by line and should be reworded so the piece reads as our own reading:
  - Esteemed Kompany: "City's best spell, the writer notes, came when they stopped trying to out-pass Barça and started pressing and winning duels. Maresca, the piece suggests, should build around that." The sweep has "City's best spell came from pressing and winning duels, and Maresca should build around that."
  - Shah: the works/needs-work ledger follows the sweep's list in the same order and with nearly the same wording ("more rotation to cut the injury count, more caution in the closing minutes…"). "Presumably the money was freed up, but he doesn't say so" is almost word for word the sweep's own flag.
  - Elgammal: "Most of their danger came from dead balls, including the equaliser, and Maresca's changes after the break made them a better side" follows the sweep's "most of City's threat came from set pieces, including the equaliser. Maresca's substitutions improved City after the break."
- **N2. "City were the better side after the break" (Esteemed Kompany section).** This rests on a 0.69 v 0.55 expected-goals edge, level shots (6 v 6), 43% possession and 54% of duels. "City had the better of the second half" would be safer.
- **N3. "it draws the shapes instead of describing the mood" (GOAL).** This implies diagrams. The sweep says only "structured tactical breakdown". If the page has no graphics, use "it maps the shapes".
- **N4. Translation of Polo's first quote.** "quality players matter most when the stakes are highest" is stronger than the original, which says they "son importantes cuando la exigencia es total". Suggested: "every quality player counts when the demands are total, and these two have quality to spare".
- **N5. Two Garcías.** Elgammal's quote "García's saves" means Joan García, and Eric García appears later. Consider "(Joan) García" outside the quote marks, or name Joan García in the lead-in.
- **N6. Section title "The View From the Other Dressing Room".** The source is a fan site, not the club or its players. "The View From the Away End" would be more accurate.
- **N7. "Rodri, a former City midfielder".** This is sourced from sweep #2 (Ogden), which is not a pick. That is fine as common knowledge, but it is not a claim from the Esteemed Kompany article, and the piece does not present it as one.
- **N8. "The trouble starts when the talent evens out"** comes straight before the quote "once the talent starts to even out", so the phrase appears twice in a row. Consider "The trouble starts against equals."
- **N9. Elite-set framing.** The five-game record mixes the Champions League and LaLiga, which is acceptable because the opponents are named. The choice of "elite" set is ours, as notes.md says. Fine as written.
- **N10. "Data: Sofascore" credit.** notes.md says this is added at layout. The rule is that the text never names the provider, so check this against house practice before publishing.
- Verified OK: the Martín assist for Fermín's 33' header, Gavi on for Raphinha at 74' (16 minutes), Rodri off at 46', Fermín, Gordon and Eric García off at 58', the same XI (11/11), Málaga 20th with 16 played and 0 wins, the next match Real Zaragoza v Barça on 15 Dec at 20:00 UTC (Tuesday, which is Wednesday morning in Sydney), the City equaliser from a set piece (shotmap), PSG 4-2 away and Madrid 1-2 at home five days apart.
