# Check, final round (independent): Barcelona 2-1 Manchester City, event 16938782

Independent round-2 checker covering data, analysis and copy, 9 Dec 2026. I checked final.md and the Ghost HTML. Nothing was edited and nothing was committed.

## Result: FAIL, 4 open errors

All four are wording or attribution problems. No number is wrong.

## Counts

- **Items checked:** 236
  - 13 round-1 fixes
  - 167 numbers, names, minutes and ratings in the prose and front matter
  - 20 alt texts and 20 captions
  - the Gemini diff, sentence by sentence
  - the HTML and the charts
- **PASS:** 232
- **OPEN ERRORS:** 4

## 1. Round-1 fixes: PASS

Every round-1 fix is in final.md as specified:

- **A1/E1, E7:** the headline reads "Barça … longest spell of the second half".
- **A2:** "five-pass move".
- **A3/E5:** "about seven metres outside the area" appears twice. I recomputed it: (84.3 − 77.7) × 1.05 = 6.9 m.
- **A4:**
  - The body and alt text say "deepest of the starting midfielders".
  - The chart 07 subtitle was re-rendered: "Rodri the deepest starting midfielder".
- **E2, E3, E4, E6, E9:** applied.
- **E8:** all chart walk-throughs are gone.
- **Advisories:** "Nearly five minutes" (298 s) and the alt text "16 shots, 13 of them inside City's box".
- **Chart 07 labels:** Ndiaye and Nunes now sit to the right of their own markers.
- **Chart 20:** uses hyphens throughout.
- **Removed claim:** "Rodri against the club he left" is gone.

I opened charts 07 and 20. They are the only PNGs re-rendered in this round, by modification time.

## 2. Data, from raw/ only, with my own Python: PASS

Every figure matches:

- **Match details** (meta): score, half-time score, formations, venue, and Tuesday kick-off.
- **Statistics:** all three periods. Pass accuracy is 491/556 and 339/402.
- **Incidents:**
  - goals at 34', 73' and 78'
  - cards at 16' and 30'
  - substitutions at 50', 66' ×3, 70', 84' ×2 and 89'
  - five passes plus the goal in the winning move
  - Raphinha's pass to shot is 27.9 m
- **Shot map:**
  - From 66': City 4 shots, 0.3933 xG; Barça 2 shots, 0.3616 xG.
  - Fermín's goal was Barça's 8th shot.
  - Gordon 0.127 and Ndiaye 0.183 were each side's biggest non-goal chance.
  - Haaland 0.3586 xG from 2 shots, both on target.
- **Momentum:**
  - First half: 46 readings, 33 positive.
  - 73'-78': 6 negative readings in a row, the longest run of the second half. 79' is +28 and 70' is +30.
- **Lineups:** every player stat matches, including:
  - Olmo: xA 0.434, 2 big chances created, 46/50 passes, error leading to a shot 1 (team total 2)
  - Adeyemi: 8 progressive carries, 321.8 m and 179.5 m carried, 5/10 dribbles, rating 7.5 (joint 2nd), possession lost 15
  - Fermín: 7 tackles and 8 duels won in 84 minutes (7.5 and 8.6 per 90)
  - Benches: 0.3041 v 0.0095
  - Semenyo: 10/10 passes
  - Bouaddi: 5 duels won, 2 lost, 3 tackles
  - Joan García: 5 saves, 4 from inside the box, 0.4879 goals prevented
- **Average positions:**
  - Rodri 44.4; Olmo 52.6, left of centre (y 60.1); Fermín 53.5 (y 49.7)
  - Adeyemi on the right, Gordon on the left, Raphinha at y 41.8
  - Haaland 67.4, the highest on the pitch
- **Heatmaps:** 793 and 638 points; 22.6 and 22.4 in the final third; 34.4 and 29.6 in the own third.
- **Missing players** (lineups): Lamine Yamal, Pedri, de Jong.
- **Next fixture:** Málaga v Barça, Saturday 12 Dec.

## 3. Gemini diff (draft.md, trace comments stripped, v final.md): FAIL, E1 and E2

- The number tokens, headings, alt texts and captions are unchanged.
- E1 and E2 below are sentences Gemini changed into claims the data does not support.
- Every other rewrite is style only.

## 4. Copy: FAIL, E3 and E4

These checks passed:

- **HTML:** the Ghost HTML text equals final.md (121 of 121 blocks). It has 20 figures and no h1.
- **"Sofascore":** absent from the text, headings, captions and alt text. It appears only in the chart credit.
- **Quotation marks:** none around speech. The only ones are scare quotes on "big chance".
- **Walk-throughs:** no "the chart shows" and no chart walk-throughs.
- **Chart intros:** no two consecutive charts are introduced the same way.
- **Headings:** all specific to this match.
- **Headline:** uses "Barça".
- **Spelling and accents:** OK.

## OPEN ERRORS (exact string replacements; each string occurs exactly once in final.md, .ghost.html and .html)

**E1. Gemini overreach.** An average position is one figure for the whole match. It cannot show that a shape "never settled" over time.

- Old: `yet their average positions never settled into a single pivot`
- New: `yet their average positions do not show a single pivot`

**E2. Gemini overreach and repetition.** "One blemish" implies Olmo had only one flaw, but he also lost 3 of 3 aerial duels and lost possession 7 times. "Blemish" is also already used for Raphinha on line 148.

- Old: `In fairness, his night had one blemish:`
- New: `In fairness, he also had a bad moment:`

**E3. Attribution is inaccurate.** Maresca spoke at his press conference and on Amazon Prime, and EFE reported it. He did not give EFE an interview (sweep.md item 10).

- Old: `Maresca told the Spanish agency EFE that`
- New: `Maresca said afterwards, as reported by the Spanish agency EFE, that`

**E4. Attribution is inaccurate.** sweep.md item 19 is a Goal article, and nothing shows Olmo gave Goal an interview.

- Old: `Olmo told Goal afterwards that`
- New: `Olmo said afterwards, as reported by Goal, that`
