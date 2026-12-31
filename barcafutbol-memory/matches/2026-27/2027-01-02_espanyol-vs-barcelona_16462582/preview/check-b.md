# Checker B: analysis and visuals

Independent re-pull: zen-studio/sofascore-scraper, run CPvRVXIQxpflqmwv3, dataset M05aX4QF0iuNRuhee, SUCCEEDED, 6 items (4 matches, 2 teams), 31 Dec 2026 23:43 UTC.

## What was checked
| Area | Items | Result |
|---|---|---|
| Re-pull v raw/*.json: 4 matches (score, half-time, incidents, statistics, managers) | 8,792 values | 0 differences |
| Re-pull: standings (20 rows, in both team items) | 1,458 values | 0 differences |
| Re-pull: season statistics incl. goalDistributions, both teams | 748 values | 0 differences |
| Re-pull: player season stats, 26 Espanyol + 25 Barça (all named players included) | 7,792 values | 0 differences |
| PNGs opened | 19 (14 article, 5 X) | 19 pass on clipping, legibility, numbers against chart-data, credit and source line; wording notes under Optional |
| Alt texts and captions | 14 + 14 | all match their charts |
| Style bans, em-dashes, lists, credits | full draft without comments | 0 hits |
| Body length | 2,117 words without headings, captions, alt text | in range |
| Analysis and language | all 8 sections, title, standfirst | 13 errors |

Total re-pull values compared: 18,790; follower counts, market values and shirt numbers were left out of the diff.
Not re-pulled: the other matches in the article (Alavés, Athletic, Villarreal, Getafe, Deportivo, the 2026 derbies); those were read from raw only. Press pages were not reopened; quotes were checked against sweep.md section 10 and facts-fetched.md.

## Errors
1. **Contradicted by its own figures.** "The run has been closer than the results suggest almost every time." In three of the seven (Deportivo 0.70-0.23, Getafe 1.46-0.39, Celta 2.59-1.23) Espanyol had the better chances and only drew. Fix: "The results flatter them in some of those games and undersell them in others."
2. **Unlike comparison, not flagged.** "Goals conceded have dropped from 1.40 a game to 0.50..." González's ten games included Real Madrid and Atlético; Sarabia's six opponents sit 6th, 9th, 13th, 15th, 16th and 17th. Only sample size is flagged. Fix, after "Six games is a small sample": "and a kinder one, since González had Real Madrid and Atlético among his ten".
3. **False.** "...the side that sends the bill, usually in the last quarter of an hour." It is 16 of 71 goals, 23 per cent. Fix: "often in the last quarter of an hour".
4. **Unsupported.** "Fermín has ten league goals, most of them the reward for arriving in exactly the kind of gap Boró describes." The data only shows that all ten came from inside the box. Fix: "Fermín has ten league goals, all from inside the box, and that gap is where he likes to arrive."
5. **Causal overreach.** "Barça kept winning without him because Raphinha has turned into the most reliable goalscorer in Spain, 24 in 17 league games." Lamine started 15 of the 18 league games, so the 24 is mostly a with-Lamine figure. Fix: "Barça kept winning without him, and Raphinha, with 24 in 17 league games, is the top scorer in LaLiga." (Mbappé is next on 17, in the 28 Dec league pool.)
6. **Unsupported.** "what it gives up tends to be a man running at the goalkeeper." Big chances are not all one-on-ones; no figure here says so. Fix: "The high line gives up very little, but what it gives up tends to be a good chance." The mask line then needs a new link, e.g. "Joan García may have to face them in a mask."
7. **Factual slip.** "Zaragoza, who set up the goals at Villarreal and Valencia". Valencia had two; the second was a José Copete own goal. Fix: "who set up the winner at Villarreal and the opener at Valencia".
8. **Wrong record, no source.** "Winning has softened that." Sarabia's league record is two wins and four draws, and no source describes the supporters' mood changing. Fix: "An unbeaten run tends to soften that."
9. **Hidden sample.** "in every one of his games for which we have the line-ups" is four of six. Fix: "in all four of his games for which we have the line-ups (of six)".
10. **Contradicts the sources.** "Neither coach had spoken about the derby when this was written". Sarabia mentioned it after Valencia (sweep F3). Fix: "Neither coach had given his pre-derby press conference when this was written". Re-check at publication: both are due on 1 January.
11. **Wrong ground.** "Cornellà finally has its party after nearly twenty years." The last home win was at Montjuïc; the article itself says Espanyol have never beaten Barça in the league at Cornellà. Fix: "Cornellà finally has its first league win over us".
12. **Comma splice.** "[Mundo Deportivo] leans towards Xavi Espart or Alejandro Balde, FútbolFantasy gives João Cancelo a slight edge." Fix: "..., while FútbolFantasy gives...".
13. **English usage.** "on the bench in Lisboa" should be "Lisbon"; "on the week he was appointed" should be "in the week he was appointed".

## Optional
- Late goals at home are stronger than the article says: five of the eight league goals Espanyol have conceded at Cornellà came after the 75th minute (goalDistributions, home). It supports the standfirst directly.
- "Its cost is the ground behind Hinojo": the predicted left wing-back is Santiago. Add "or behind Santiago, if he starts".
- "against a five-man defence the player who beats his marker is worth more than the extra passer" is opinion stated as fact; Lamine also leads the group for key passes. Add "I think" or cut.
- "more comfortable than anyone there expected in October" has no source. Suggest "more comfortable than it looked in October".
- "he wins more in the air than most forwards" is volume per 90; his success rate is 39 per cent, as the Cubarsí section says. Suggest "he wins more headers per game than most strikers".
- Hartman's 43.5 per cent rests on 46 duels. It does rank 88th of 94 league defenders with 600+ minutes, which would support "poor".
- Fortuño's figures cover ten starts, the run is seven games. Say so once.
- Charts 7 and 8 both follow a one-sentence teaser; fold one into a paragraph so consecutive charts are not introduced alike.
- "Mundo Deportivo" links to a FútbolFantasy page. Suggest "Mundo Deportivo, as reported by FútbolFantasy".
- Chart 10: the title's "three" are the replacements, the subtitle's "three with regular minutes" include the banned Gerard Martín. Suggest "Espart tackles most, Cancelo creates more; Balde has only 132 minutes". "Per 90 unless marked" should be "per 90", as nothing is marked.
- Chart 11: white dates on the light grey draw headers are the weakest contrast in the set; use dark text.
