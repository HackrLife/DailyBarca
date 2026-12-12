# Check B: analysis, visuals, structure, language

Málaga CF 0-6 FC Barcelona, LaLiga 26/27 round 16, 12 Dec 2026, event 16462535. Piece: review/draft.md. Checked independently of Checker A. The piece was not edited.

## Re-pull

- The Apify tool was available. Actor zen-studio/sofascore-scraper ran with the brief's input (cap of $1.00).
- **Run ID:** sC09RCTTbvg4C2xbD (SUCCEEDED in 2.7 s). **Dataset ID:** EdaNMbTqZq6zDaVnP.
- **Identity:** id 16462535, homeScore 0, awayScore 6, statusType finished.
- **ALL-period diff** against raw/review/statistics-incidents-lineups.json: **0 differences** across all 46 statistic keys. These include possession 20/80, xG 1.00/4.41, xGOT 0.41/4.18, big chances 3/7, shots 7/21, passes 214/897, tackles 26/15 and goals prevented -1.8241/0.4149. 1ST and 2ND periods (xG 0.29/2.38 and 0.71/2.04, passes 113/471) also match the piece.

## Summary

| Area | Result |
|---|---|
| 1. Analysis and self-audit | FAIL (5 errors) |
| 2. Structure and rotation | PASS on rotation, FAIL on one heading and on intro variety |
| 3. Dev's rules | FAIL (the piece walks the reader through charts in 6 places). PASS on Sofascore in text, bullets and attribution |
| 4. Visuals | FAIL (4 chart errors) |
| 5. Language, names, length | FAIL (one unaccented caption, 2 grammar fixes, short on words) |

## 1. Analysis

**Verified correct:**
- Every player figure quoted, checked against lineups: Adeyemi 9.6 / 5 key passes / 0.52 xA / 6 of 9 dribbles / 8 progressive carries / 9 duels; Martín 6 key passes / 0.44 xA / 11 balls lost; Olmo 141 touches / 113 of 116 / 3 tackles / 8 of 11 duels / 5 shots; Fermín 2 of 11 duels / 10 lost / 1.22 xG; Gordon 0.06 xG / 4 tackles / 7 of 11; Rodri 78 of 81, 2 of 2 tackles; Cubarsí 110 of 112; Koundé 94 of 98; Herrero 8 of 23, 5 saves, 4.4, -1.82; Berrocal 6 tackles (the most); Balde 8.7 and 6 of 8; Jesus 4 shots / 0.91 xG; Cancelo 3 key passes.
- Shot map facts: Niño's 0.56 xG shot hit the post in the 63rd minute. Málaga made 0.715 xG between the 63rd and 78th minutes. Four of their seven shots came from fast breaks. Adeyemi had a 0.65 xG shot blocked off the line in the 83rd minute.
- Momentum: 92 points, 83 Barça, 2 Málaga readings in the first half and 7 after it, peaking in the 64th minute.
- Goals minus xG: 6 - 4.41 = +1.59. The goals-prevented figure is consistent with it, because 6 - 4.18 xGOT = 1.82.
- Bench pairs: the raw-total pairs are right, and two of five pairs favour the substitute on a per-90 basis as well.

**ERRORS**
1. **The goals-prevented explanation contradicts itself.** The final section says goals prevented "compares each shot on target with how often an average goalkeeper stops it, and Barça's shots on target were good ones". Goals prevented is xGOT faced minus goals conceded, so shot quality is already in the figure. Good shots cannot excuse a negative number. Earlier, the piece correctly called the -1.82 "a column on his side of the ledger".
   Replace with: "The audit on him: goals prevented already allows for how well each shot was struck, and Barça's 4.18 xG on target against six goals still leaves him 1.82 short. Over 12 shots on target in one match that number is noisy. It is not a verdict on a single save."
2. **Wrong scoreline in "The Spell".** The sentence reads "the next question is whether a 0-1 changes the night". The score was 0-3 at the time, so a Málaga goal makes it 1-3.
   Fix: "whether a 1-3 changes the night".
3. **Fermín described as an inside forward.** The piece says "Fermín and Raphinha played as the two inside forwards, which is why both finished the night with goals inside the box". Fermín's average X is 57.7, level with Olmo (55.0) and Rodri (48.8). The forwards are Raphinha (64.4), Adeyemi (67.4), Gordon (70.6) and Jesus (70.3). Raphinha's goal was a penalty, so the "which is why" claim is overreach.
   Fix: "Fermín started from midfield, his average position barely past halfway, and arrived late. Raphinha sat higher, between the lines."
4. **The Fermín and Gordon audit is not like for like.** The piece marks Fermín down for losing the ball 10 times in 58 minutes, then presents Gordon as the man the result punishes. Gordon lost it 14 times in the same 58 minutes; Adeyemi lost it 13 times. Either drop ball losses as Fermín's mark or give Gordon the same audit.
   Suggested addition after Gordon's line: "He also lost the ball 14 times, more than Fermín, so the audit cuts both ways."
5. **Dribbles were a tie.** The piece says "each the highest in the Barça side". Balde also completed six dribbles.
   Fix: "Six of nine dribbles completed (joint highest with Balde), eight progressive carries and nine duels won, the most in the Barça side."

**NOTES (judgement calls, not blocking)**
- "Rodri, Koundé and Rodri again moved the ball across the edge of the box". The raw x values are 31.2, 21.6 and 25.4, which is roughly 23 to 33 m from goal and well outside the area (16.5 m). The goal card text says the same. Consider "across the front of the area, 25 metres out".
- "Six of the seven big chances were scored because six of them were close enough to be scored" is circular. Consider cutting it.
- "A side that makes three big chances away from the scoreline usually scores one of them": "away from the scoreline" is unclear. Consider "A side that makes three big chances usually scores at least one."
- "Against a side with a striker in form, that spell is probably a goal" is defensible: 1 - product(1 - xG) is about 63%. The "striker in form" clause adds nothing.
- "whose goals-prevented figure reads worse than any other on the night" has only one comparison, Joan García. Consider "worse than Joan García's +0.41".
- The bench chart compares raw totals. The prose flags this. A per-90 note would strengthen it: Jesus 2.59 against Gordon 0.34 per 90.
- "A Bench That Scored the Second Half": the bench scored two of the three second-half goals and assisted the third. Defensible, but "Shaped" is more exact than "Scored".
- "a Segunda side" (Real Zaragoza) is not in the raw data. Verify the division before publishing.
- "Jesus, who has spent this season behind Raphinha in the queue" rests on the Jesus quote (sweep P1, SNIPPET). It is fine as context, but it is unsourced in the text.

## 2. Structure and rotation

- **THE LEDGER: PASS.** The piece opens on the scoreline, then covers the xG race, shot map, momentum, shape, bench and players flattered or punished, and closes on whether the result was deserved.
- **Rotation: PASS.** THE LEDGER is not among the last four structures (UNSUNG, CALLBACK, QUESTION, MOMENT). The opening ("Start with what the scoreline says") differs from City's present-tense scene. The first chart is the xG card, not a score card or match statistics card.
- **Headings: mostly PASS.** They are specific to this match and use title case per house style.
  - **ERROR:** "Twenty-Nine Minutes to Settle It: The First-Half Column". Nothing supports 29: the goals came at 15, 33 and 45+4, and 15' to 45+4 is 34 minutes. Fix: "Thirty-Four Minutes to Settle It: The First-Half Column", or "Three Before the Break: The First-Half Column".
- **Intro variety: FAIL.**
  - Goal cards 06, 07 and 08 are three consecutive charts introduced the same way (narrate the goal, then the card), and so are 09, 10 and 11. Vary at least the middle card of each run. For example, introduce 07 with a number ("0.52 xG, 0.88 on target") and 10 with a question ("Four minutes later, who found Jesus?").
  - Intro comments that do not match the prose. Chart 14 is tagged "one moment in close-up" but the prose leads with a number (26 tackles to 15). Chart 19 is tagged "what usually happens" but the prose is a contrast with Fermín ("Olmo is the opposite case"). Fix the comments or the prose.
- **NOTE:** "ledger" appears 7 times, and the piece announces its own method in "So read the ledger line by line" and "The consequence first again". The second phrase is meta and should be cut.

## 3. Dev's rules

- **"Sofascore" in body, captions and alt text: PASS** (0 hits). It appears only in the "Data:" footers on the charts, as the brief requires.
- **No bullet lists: PASS. Analyst-plus-fan voice: PASS.**
- **ERRORS: lines that walk the reader through a chart (rule: never do this).** Each needs rewording to state the football fact:
  1. "The xG line has three steps before the break and the gaps between them are short." This is also wrong against the chart, where the penalty step is plotted after the HT line. Use: "Three goals inside 34 minutes, and Málaga 0.29 xG at the other end."
  2. "...the one axis on the team radar where they come out ahead." Use: "...the one count of the night they won."
  3. "He did not do it alone, and the creators chart widens the frame." Use: "He did not do it alone."
  4. "Fermín is the highest dot, with 1.22 xG from five shots. Adeyemi is the only player high on both axes." Use: "Fermín had the most xG on the pitch, 1.22 from five shots. Adeyemi was the only player above 0.3 for both xG and xA."
  5. "Gavi's 16 minutes are too few to read in per-90 form, and the matrix says so." Use: "Gavi's 16 minutes are too few to read in per-90 form."
  6. "Inside that frame Adeyemi is first or near it in almost every slice." Use: "Against his team-mates he is first or close to it on almost every measure." Also soften "The pizza is a ranking..." to "These are rankings...".
- **NOTE:** "The match statistics confirm the volume." This borders on chart narration. Consider cutting it and letting "Eight hundred and ninety-seven passes to 214" lead.
- **Quotes (SNIPPET status): flag.**
  - The Flick quote "Karim today, his speed is unbelievable" is attributed (Movistar via AP), but it comes from search text and has not been fetched. Keep it only if Checker A or a fetch confirms it.
  - The La Prensa / EFE line is a headline in translation, but the piece presents it as "Flick's own line". Consider "Flick was quoted by EFE as saying, in translation, that Barça are 'putting pressure on Madrid and Atlético, but the road is long'".

## 4. Visuals

I opened all 20 PNGs. All of them have the right match in the subtitle, "Data: Sofascore" small and dark grey at bottom left, and the credit "Dev Das · BarcaFutbol · @HackrLife" at bottom right. None has Sofascore in a title, subtitle or legend. Barça is claret and Málaga blue throughout the team charts. Flanks on the goal cards are correct: Gerard Martín is on the left (cards 06, 07, 09, 11), Koundé and Olmo are on the right (06, 07), and Adeyemi is on the right in card 10. Shot map directions and average-position flanks are correct.

**ERRORS**
1. **02-xg-race.png: penalty plotted after half-time.** Raphinha's 45+4' penalty is plotted at minute 49, after the HT line, so the chart shows only two first-half goals. Fix: place first-half stoppage time at 45.x, before the HT line, as the momentum and goal-timeline charts already do. Then the footnote "stoppage time placed at its clock minute" also needs changing.
2. **09-goal-jesus-76.png subtitle is wrong.** It reads "Cancelo's cross from the left, Jesus at the near post". Jesus shot from y=57.9, about 5.4 m to the right of centre, beyond the far post line, while Cancelo crossed from the left (y=17.1). Fix: "Cancelo's cross from the left, Jesus at the far post".
3. **Assisters drawn in blue on Barça goal cards.** The assisters on cards 07 (Gerard Martín), 09 (Cancelo), 10 (Adeyemi) and 11 (Balde) have their dot, label and dashed pass in blue. Blue is Málaga's colour in every other chart, so a Barça player reads as a Málaga player. Fix: use a light claret or pink tint (for example #e8467c) or white for the assister.
4. **05-goal-timeline.png subtitle conflicts with the prose.** The subtitle says "three in the last 13 minutes"; the prose says "three in the last 15 minutes". Fix the subtitle to "Three before half-time, three in the last 15 minutes".

**NOTES**
- **08-goal-raphinha-pen.png:** "shot from 12 m" is a coordinate artefact (x=11.5 gives 12.1 m). A penalty is taken from 11 m. Use "from the spot".
- **12-average-positions.png:** the "Rodri" label sits above his marker and runs into the "Fermín" label ("Rodri Fermín"). The "Balde" label is detached from marker 3. On the Málaga side, "Lorenzo" and "Merino" touch, and "Chupete" sits away from marker 9. Nudge the labels.
- **04-momentum.png:** the "HT" text touches the end of the "Raphinha 45+4'" label.
- **07-goal-fermin-33.png:** the Olmo-to-Rodri arrowhead lands under the "Rodri" label, and the Rodri-to-Martín arrowhead is hidden behind the "Gerard Martín" label.
- **19-midfield-matrix.png:** shading is "higher = darker claret" in every column, so the worst value in "Poss. lost p90" (Fermín 15.5) gets the strongest highlight. Consider inverting that column.
- **20-score-card.png:** "Málaga 0-6 Barcelona" appears in the title, the subtitle line and the big score. There is also a large empty band between the score and the stats. Cosmetic.
- **06-goal-fermin-15.png:** the card text repeats "across the edge of the box" (see the Analysis note above).

## 5. Language, names, length

**ERRORS**
1. **Caption without its accent:** "*Goal 6, Karim Adeyemi 85'. Malaga 0-6 Barcelona..." should read "Málaga 0-6 Barcelona". This is the only unaccented caption; I checked all 20.
2. "Those three then had a hand in three of the last three goals." Fix: "Those three then had a hand in each of the last three goals."
3. "...still finished 1.82 goals worse than an average keeper would have been expected to concede." Fix: "...still conceded 1.82 goals more than an average keeper would have been expected to."
4. **Word count:** the body prose (excluding headings, captions, standfirst and alt text) is **2,084 words**. With headings, captions and standfirst it is about 2,470. Both are below the brief's target of 2,500 to 3,000, although house style says "roughly 2,200". There is room to add about 400 to 500 words. Good candidates are a short paragraph on the second-half xG (2.04 to 0.71) and a little more on Joan García and the fast-break risk.

**NOTES**
- The headline "Barca win 0-6 at Málaga" uses unaccented "Barca", which is fine per house style. The order "win 0-6" reads oddly; house examples put the winner's score first, so "Barca win 6-0 at Málaga" reads better. The same applies to the meta_title.
- All other names and accents are correct: Fermín López, Gerard Martín, Koundé, Cubarsí, João Cancelo, Joan García, Adrián Niño, Óscar González, Eric García, La Rosaleda, Atlético.
- No other spelling errors found.
