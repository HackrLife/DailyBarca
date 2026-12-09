# Check, round 2 (independent: data, analysis, visuals, copy). Fermín López profile
Round-2 checker, 9 Dec 2026. I did not edit the article and did not commit anything. I did not use the writer's scripts, derived.json, chart-lib or checks/. My own Python read only `raw/` and the City match `raw/` folder (meta.json, incidents.json, lineups.json, team-2817-postmatch-lastMatches+nextMatches+squad.json). I opened all 12 PNGs.

## Counts
- **Numbers, names, dates, minutes, ratings, per-90 figures, ranks and percentiles:** 186 checked across the headline, standfirst, 8 headings, body, 12 captions, 12 alt texts, 12 chart-data JSONs and 12 PNGs. **186 PASS**, 0 numeric FAIL.
- **Press-sourced claims:** 11 checked against sweep.md. 10 PASS, 1 FAIL (E3).
- **Analysis and wording:** 3 FAIL (E1, E2, E4).
- **Round-1 open errors:** 2 from check A and 11 from check B. All 13 fixed. One fix was incomplete in alt text and a caption (E4).
- **House rules:** PASS. Details below.
- **HTML and .md body text against final.md:** identical. Comparison script found 81 blocks each and 0 differences, including all 12 image paths and alt texts.

## 1. Round-1 fixes
| Round-1 item | Status |
|---|---|
| A1 / B5: pizza colour wording | PASS. Now reads "The rest is more ordinary." |
| A2: comparison-set wording and the players not pulled | PASS in the prose, chart 06/10/12 subtitles and caption 06. Not carried into alt text 10 and 12 or caption 12 (see E4). |
| B1: "Barça's" in headline, .md title and meta_description | PASS |
| B2: xG+xA described as a recovery to the 24/25 level of 0.71 | PASS. I get 0.713. |
| B3: near tie in attacking-third regains | PASS. Pedri 0.861, Adeyemi 0.857, Olmo 0.857, Fermín 0.867, from 9 regains. |
| B4: Alavés steal wording | PASS |
| B5: chart walk-throughs | PASS. None left ("Start with", "Follow", "brightest patch", "the chart shows": 0 hits). |
| B6: named outlets for press claims | PASS. See section 3 and E3. |
| B7: headings | PASS |
| B8: "very probably kinder" | PASS. Cut. |
| B9: chart 12 title, grey points and key | PASS |
| B10: chart 07 normalisation note | PASS |
| B11: event ID in caption 08 | PASS. Removed. |
| Advisory: "Camp Nou" | Removed |

## 2. Data pass (own Python, raw only)
**Season and career**
- LaLiga 26/27: 13 appearances (11 starts), 934 min, 8 G, 6 A, G+A per 90 1.349, rating 7.60. xG 4.615 and xA 2.562, so G−xG +3.38 and A−xA +3.44.
- Shooting: 30 shots, 16 on target, conversion 26.67%. All 8 goals from inside the box, 4 with the left foot and 4 with the right.
- Discipline: 4 yellows, 1 red, 1 error leading to a goal. Also 17 dispossessed, 24 fouls, 44.8% duels won.
- Four LaLiga seasons:
  - G+A per 90: 0.496 / 0.789 / 0.751 / 1.349. The rise is +79.6%.
  - xG+xA per 90: 0.549 / 0.713 / 0.574 / 0.692.
  - 25/26: −0.98 and +4.53, conversion 8.82%. 26.7% is 3.02 times that.
  - 23/24: 8 G in 1,451 min.
- Champions League 5 (3), 324 min, 1 G, 2 A, 7.06. Nations League 5 (2), 226 min, 0 G, 0 A, 6.62. Barça LaLiga plus Champions League: 9 G, 8 A, 1,258 min.
- Card facts: age 23, AM and MC, contract to 2031-06-30, €113m, shirt 7, strengths include "Long balls".

**Ratings**
All 13 ratings match, with their dates and home/away. Elche 8.6 on 23 Aug is the earliest date. Also: Valencia 8.9, Alavés 9.6, Atlético away 8.3 (8 Nov, 1-2), Sevilla 6.2, Levante 6.6, Real Madrid at home 6.4 (1-2), Villarreal at home 22 Nov, Celta at home 5 Dec.

**Heatmap**
722 points, weight 815, 13 matches. Right / centre / left lanes: 50.43 / 31.90 / 17.67. Final / middle / own third: 40.12 / 47.36 / 12.52. Right lane in the final third: 15.83.

**Squad set (n=9, at least 450 min; Gavi 261 and De Jong 298 excluded)**
Every rank and per-90 figure in the prose and in charts 06, 07, 10 and 12 matches:
- Goals 0.771 (3rd), assists 0.578 (3rd), possession won in attacking third 0.867 (2nd).
- xG 0.445, xA 0.247 and big chances 0.964: all 4th.
- Shots 2.891 and final-third passes 13.972: both 6th.
- Possession lost 13.876, 3rd, behind Lamine 22.6 and Adeyemi 15.6.
- Pass accuracy 85.8%, 6th.
- Recoveries: Fermín 2.794, Pedri 7.826, Rodri 6.224.
- Fermín against Olmo: all 10 rows match, and xG per shot is 0.154 against 0.088.

**Home and away**
467 min each, 7 and 6 games. G+A per 90 1.156 against 1.542. Rating 7.56 against 7.65. Key passes 2.31 / 2.70, shots 3.08 / 2.70, passing 87.3 / 84.1, long balls 84.6% (11/13) against 33.3% (4/12).

**Attributes**
All 20 values in chart 11 match profile.json.

**Alavés (16421091)**
- Coordinates: 8' at (91.7, 72.6) on the left, 23' at (96.2, 30.4) on the right with xG 0.053 and the assist from Lamine, 41' interception at (54, 45) then the assist to Raphinha, 45+1 pass to Cancelo who assisted Lamine.
- HT 4-0, FT 6-1. Mariano scored on 84'. Sivera was in goal for all six Barça goals.

**City (16938782)**
- 34' Fermín goal with his head. 73' Haaland. 78' Raphinha, assisted by Olmo.
- Fermín was withdrawn on 84' (Balde on). His rating was 7.3, over 84 minutes.
- Fermín and Olmo both started.

**Ban**
Barça played Deportivo (29 Nov, 1-5) and Atlético (2 Dec, 2-1) in LaLiga without him. Sabah on 25 Nov is the only game between Villarreal and Celta in his match list.

**Charts**
All 12 have the correct orientation. Chart 02 has attack upward with the right lane on the right. Chart 08 has attack left to right with low y at the bottom.

## 3. Analysis and press attribution
- Every comparison is like for like (LaLiga 26/27, per 90), and the comparison set is stated. No numbers come from the press.
- These claims are attributed to a named outlet and appear in sweep.md:
  - Injury: Ara and the club (F1).
  - Quote: Catalunya Ràdio via 3Cat (Q1).
  - Shirt number: the club list (R1).
  - Interview: Ara (Q2/Q3).
  - Role: SPORT via Barça Universal (R4).
  - Red-card circumstances: Goal (Q6).
  - Selection debate: Fichajes.net and El Gol Digital (R2).
  - Flick quote: Grada3 (Q7).
- **FAIL E3:** the rejected appeal is credited to "SI and Comuniate". The Comuniate item in sweep F4 is the pre-decision "Barça to appeal… can he be spared" piece. Only the SI URL reports that the sanction was confirmed.
- **FAIL E1:** "Pedri and Rodri create little of either". Pedri's xA per 90 is 0.242, level with Fermín's 0.247 (5th against 4th of nine), and the piece calls Fermín's figure a half-creator profile. Chart 12 shows them side by side.
- **FAIL E2:** "The discipline is the part that truly cost Barcelona" and "It cost us two league games". Barça won both games he missed, 5-1 at Deportivo and 2-1 against Atlético. What the ban cost was his availability, not results.

## 4. House rules
- "Sofascore" appears 0 times in final.md, the html and the .md, including captions and alt text.
- All 12 PNGs carry "Dev Das · BarcaFutbol · @HackrLife" at bottom right and a small dark-grey "Data: Sofascore" at bottom left. Sofascore is never in a title, subtitle or legend.
- No chart walk-throughs. Every chart has a different lead-in, so no two consecutive charts are introduced the same way.
- "Barça's" is spelt with ç in the headline, .md title and meta_description.
- Accents are correct throughout (Fermín, Atlético, Alavés, Ràdio, Òscar, João, Díaz, Barça). No spelling or grammar errors found.

## 5. HTML and .md against final.md
The body text is identical. The HTML is a body-only fragment, so the headline and standfirst need to go into the CMS title and excerpt fields, as noted in round 1.

## OPEN ERRORS (exact replacements)
1. **E1:** replace "Pedri and Rodri create little of either, as controllers should." with **"Rodri creates little of either, as a controller should, and Pedri barely shoots (0.06 xG per 90), though his 0.24 xA per 90 is level with Fermín's."**
2. **E2:** replace "The discipline is the part that truly cost Barcelona." with **"The discipline is the part that cost him."** Replace "It cost us two league games." with **"It cost him two league games, both of which Barcelona won without him."**
3. **E3:** replace "according to SI and Comuniate" with **"according to SI"**.
4. **E4 (rest of round-1 A2):**
   - Alt text 10: replace "Barcelona's nine attackers and midfielders with 450+ LaLiga minutes" with **"nine Barcelona attacking and central players with 450+ LaLiga minutes"**.
   - Alt text 12: make the same replacement.
   - Caption 12: replace "Barcelona players with 450+ LaLiga minutes" with **"nine Barcelona attacking and central players with 450+ LaLiga minutes"**.
   - Apply all three in final.md, the html and the .md.
