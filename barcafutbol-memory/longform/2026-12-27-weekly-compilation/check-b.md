# Check B: analysis, quotes and visuals (draft.md as of 26 Dec 2026, 23:39 UTC)

## Fresh pull (zen-studio/sofascore-scraper)
- Team 2817: run mLxbAf3aRRK90tKtq, dataset cckwi4s5HnJeFnQpG. Manager Flick; standings for all 20 teams (played, goals for, points, xG for and against) and season goals 71, conceded 18, big chances against 43, shots against 134, xG 59.3164: no differences from raw/.
- Match 16462558: run YhMNSn3mneaDwRkbj, dataset 2Nt6aRx1CJmoEobuw. 2-1; xG 2.56/0.57, big chances 6/1, shots 13/10, on target 7/5, xGOT 2.32/0.87, woodwork 0/2, possession 57/43, shots in box 9/5: no differences from the transcribed file.

## Articles and quotes
- 5 of 5 fetched. Title, author, outlet and date all match (La Vanguardia 26 Dec 23:34 CET, a Saturday).
- 8 of 8 long source quotes are exact substrings (checks/b/quotes.py, quotes.txt). The short repeat "Every single battle" is not (error 1).
- 6 of 6 translations faithful.
- Paraphrases are fair except Balde (error 5).

## Analysis
- Core claim holds: LaLiga goals conceded 1.14 to 0.50 (-56%), xG against 1.09 to 0.88 (-19%), big chances 2.5 to 2.0 (-20%), shots 7.0 to 9.0 (+29%). Small sample flagged twice.
- "Best defensive month of the season" holds on goals per match, all competitions: Aug 0.67, Sep 1.20, Oct 1.67, Nov 1.00, Dec 0.50. August is 3 matches.
- Red card v Real Sociedad at 38' confirmed. Goal chase arithmetic, the ten teams below 24 goals, Rodri's six-match sums and the kick-off times confirmed.

## Visuals
- Both charts match prose, alt text and captions. No clipping or overlap. Credit present, dim data line present, provider not in titles, subtitles or legends. Data line is very faint but legible at full size.

## House rules
- Pass: no provider name, em-dash, bullet list, chart walk-through or banned handle in the text. No spelling errors found.

## Open errors
1. Misquote: "Every single battle". Source: "every single midfield battle".
2. Rodri v City: "He was standing where the pass was going" is not supported. He made 1 interception and 1 tackle; 11 recoveries does not show where he stood.
3. Raphinha: 24 is "a third of everything Barça have scored" only in LaLiga (24 of 71). In all competitions the team has 94.
4. Close: Paris (20 Oct) came before the 2 December change, so it is not evidence about "a defence like this one". The one Champions League match since is City, 2-1.
5. Batlle on Balde: he calls an exit "likely" and has "big concerns" about the price. "Expects to be sold for less" is too strong.
6. Like for like: two of the four since 2 December were Celta (17th) and Málaga (20th). Not said.
7. "So the defence has improved, by about a fifth" ignores shots against rising 29%. It is true of chance quality only.
8. "The record will need an injury crisis or a long run in Europe to survive" is stated as certain, from 18 matches.

## Unverifiable
- 121 (2011-12), 116 (2016-17) and 70 (2022-23) are checked against El Periódico only. El País also gives 121 and 116.
- Raphinha's 24 LaLiga goals: checked against the saved 23 Dec profile file, not re-pulled.
- Season big chances and shots against were not rebuilt match by match for the first 14 games.
