# Checker A: Arteta coach profile
Checked 2 Jan 2027 (Sydney) against draft.md as it stood then. Own scripts in checks/checker-a/ (results.py, matches.py, rest.py), reading raw/ only.

## Scope
- chart-data: 994 automated comparisons against raw, 0 mismatches (charts 01-11, 13, 14). Chart 12 (3 goals, 5 substitutions) compared by eye, matches.
- draft.md: every number, name, minute, scorer, assist, substitution, date, score, rank and comparison read line by line against script output (claims not individually counted).
- Quotes: 14, and all 12 linked pages opened today. All 14 match word for word, with the right speaker, outlet and date. None rests on a SNIPPET item.
- art_charts.py: all titles, subtitles and notes read. Four rendered PNGs viewed (03, 08, 10, 12); the other ten were not viewed.

## Errors
1. **"the two biggest wins"** (draft, "Are they actually worse at defending?"; same words in the chart 09 note).
   Raw: four wins by three goals: City 3-0 (Community Shield), Coventry 3-0, Lille 3-0, Bournemouth 4-1. The two picked are joint biggest, not the two biggest. Even in league and Champions League alone there are three.
   Fix, draft: "two of the four three-goal wins, the two heaviest defeats, ...". Chart 09 note: "Two of the four three-goal wins, two heaviest defeats, ...".
2. **Chart 04 title "THE LEFT-BACK PLAYS HIGHER THAN THE MIDFIELDER"**.
   Raw heatmaps: mean height 49.2 (Calafiori) v 49.0 (Rice), level. Calafiori has more in the final third (29.0% v 20.6%) but also more in his own third (30.4% v 25.7%). The draft text is correct; only the title overclaims.
   Fix: "THE LEFT-BACK IS IN THE FINAL THIRD MORE THAN THE MIDFIELDER".

## Minor precision
3. **"They scored after two minutes"**. Raw shot clock: 86 seconds (listed 2'). Fix: "They scored in the second minute".
4. **Chart 02 alt text "with final league position"**. 2026/27 is not finished; its 1st is current. Fix: "with league position".

## Could not verify
- "left La Masia without a competitive match for the first team": only sweep item 76, SNIPPET (Wikipedia and club page). Not a quote. Not in raw.
- Contract to June 2030: sweep item 3, FETCHED; page not re-opened by me. The draft has no link for it.
- "took over in December 2019": sweep section 14 only says his assistant has been there since then (snippet).
- "two of the players most often blamed": sweep items 38 and 72 support criticism of both, not "most often".

## Note, not an error
- The closing tactical advice assumes Konsa starts. In the last two sampled matches (Bournemouth, Fulham) Saliba started and Konsa did not.

## Confirmed: the claims named in the brief
- 10 clean sheets in 17 (14W 2D 1L), 0 in 10 (3W 6D 1L); 8 of 12 league wins by one goal.
- Eight shared starters Anfield/Madrid: Raya, Timber, Konsa, Gabriel, Rice, Madueke, Ødegaard, Tzolis.
- 11 of 16 conceded 31'-60', 3 after; fast-break shots 18 against, 6 for; Brighton, City, Madrid each scored one.
- Errors leading to a shot: 19 in 18 v 22 last season; 4 at Brighton.
- xG against: only Leeds lower (1.077 v 1.084); best xG difference per match in the league.
- Crosses in Europe 21.0 v 8.8; offsides 65 v 24; Champions League places 9th and 2nd.
- Madrid, first half: 14 final-third entries, 70% of duels.
- Madrid goals chart: incidents have Madrid shooting at x=0; the 100-x, 100-y flip is right. Diomande and Cucurella land top left and Valverde and Konaté on the right, matching their own average positions. 
- Final lost to PSG on penalties: confirmed on the ESPN page.
