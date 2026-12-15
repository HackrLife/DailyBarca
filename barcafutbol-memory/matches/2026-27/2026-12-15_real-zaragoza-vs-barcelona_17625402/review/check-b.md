# Check B: analysis, visuals, structure, style
Real Zaragoza 0-3 FC Barcelona, Copa del Rey 26/27 R32, event 17625402. Checked 2026-12-15 against review/draft.md, review/charts/01-18, raw/review/*.json, review/sweep.md, matches/STRUCTURES.csv. Draft not edited.

## Step 1. Fresh re-pull
Apify run **Vy9KfhaRUNbHK8gsW**, dataset **SyK4ub61O1rA0ng2W** (zen-studio/sofascore-scraper, matchIds ["17625402"], maxItems 1, sections details/statistics/incidents, maxTotalChargeUsd 1.0). SUCCEEDED, 1 item.
Read fields id, homeScore, awayScore, statistics, incidents.

| # | Check | Result |
|---|---|---|
| 1 | Score 0-3 (HT 0-3) | PASS, same as the stored data |
| 2 | ALL statistics (36 items) vs raw/review/statistics.json | PASS, no differences |
| 3 | 1ST statistics (36 items) | PASS, no differences |
| 4 | 2ND statistics (36 items) | PASS, no differences |
| 5 | Goals 7' Jesus, 12' Adeyemi, 42' Jesus (set piece), all assist1 Cancelo, all bodyPart head; pass sequences and coordinates | PASS, same |
| 6 | Cards: red Cancelo 66' (reason "Argument"); yellows Saidu 10, D. González 43, Tobajas 48, Balde 63, Vadillo 69, Ibai Gómez (bench) | PASS, same |
| 7 | Subs 46 Goren/Olmo, Gordon/Adeyemi, Monzón/Ademo, Vadillo/Sans; 60 Díez/Tobajas, Espiau/Pinilla; 74 G. Martín/Gavi; 76 Jardí/Cuenca; 82 Campos/Fariñas; 83 Fermín/Balde | PASS, same |

## Step 2. Analysis
| # | Check | Result |
|---|---|---|
| 8 | Pizza paragraph: 6 team-mates over 65 touches, 5 over 38 opp-half passes, team-high creative figures | PASS |
| 9 | Creators paragraph: 3/3 big chances, 5/5 accurate crosses, 4 of 9 key passes, Fariñas 0/4, Balde 0/2 | PASS |
| 10 | Scatter paragraph numbers (Jesus 3 shots, 3 on target; Gordon 3; Saidu 4) | PASS (wording fails rule, see E3) |
| 11 | Average-position paragraph (coordinates) | PASS |
| 12 | "it is why the first two goals followed the same route ... before the block could slide back over" | FAIL, causal claim and Zaragoza block movement not in the data (E10) |
| 13 | Heatmap share 65% v 49% | PASS |
| 14 | "a team from the division below" | FAIL. Zaragoza play in Primera Federación 26/27 (raw/teams-standings-lastMatches.json), two divisions below (E2) |
| 15 | Radar and stats numbers (66/34, 87/44, 93.3/81.7, 6/3, 3/1, 10/3, 14/9) | PASS |
| 16 | Offsides 8 (Cancelo 4); clearances 27/21 | PASS on numbers. "nearly all of them, 20" is 20 of 27 (74%), overstated (E4) |
| 17 | Half-time subs sentence | FAIL, ambiguous: reads as if Olmo scored the second goal (E21) |
| 18 | Goal 1: six players, switch in three passes, cross ~7 m from byline | PASS. "about two metres" conflicts with the chart's "shot from 5 m" (E13) |
| 19 | Goal 2 sequence and ~7 m | PASS |
| 20 | Goal 3: set piece from the right, ~27 m, ~8 m; aerial duels Zaragoza 5/8 | PASS on numbers. "The headers were not won by height. They were won by the quality and timing of the delivery" is overreach (E11) |
| 21 | No xG: no model value implied anywhere; xG paragraph and "No xG is published" on cards | PASS |
| 22 | Momentum: 37 of 46 first-half points Barça, 25 of 25 Zaragoza 63-87, peak 65' | PASS. "it made sure Barça could not end it" is a causal claim about the red (E8) |
| 23 | Two-halves numbers | PASS. "Without Cancelo ... Barça stopped crossing altogether": second-half totals include 21 minutes with Cancelo on, and Barça made 2 crosses, not none (E5) |
| 24 | "the drop in crossing is too sharp to be only game management. Without the player who made every big chance, there were no more" | FAIL. Banned overreach, and the big chances stopped at half-time while Cancelo was still on (E6). "Flick's half-time changes may well have been made with Real Sociedad on Saturday in mind" guesses at why Flick did something (E7) |
| 25 | Shot paragraph: 8 of 14 outside the box, 3 on target, 10 after HT, 8 from 66', 1 big chance missed, 3 saves, 7 of 9 inside, 4 headers | PASS |
| 26 | Ratings, back line, midfield numbers; Goren aged 17 | PASS. "They were the reason the second half stayed at 0-3" is causal overreach (E12) |
| 27 | Closing: "once he was gone the crossing stopped and the big chances stopped with it" | FAIL. Big chances were 0 for the whole second half, including Cancelo's 21 minutes (E9). "Cancelo got them there almost on his own" overstates it, since Jesus scored two (E27). "against a side that defended deep" does not fit 49% of Zaragoza's touches in Barça's half (E28) |
| 28 | Press items stated as fact: Málaga "four days earlier" (Málaga was 12 Dec, three days); "because Lamine Yamal and Roony Bardghji are injured" is the sweeper's context, not a report of Flick's reason (E1); draw "on Friday" from an RFEF snippet stated as fact (E25). The red-card report, VAR, Bernal and Flick quotes are attributed. | FAIL (E1, E25) |
| 29 | Opening scene: "for the first seven minutes ... He is high on the left" uses whole-match average positions as a first-seven-minutes observation | FAIL, invented scene detail (E26) |

## Step 3. Visuals (all 18 PNGs opened)
| # | Chart | Result |
|---|---|---|
| 30 | 01 pizza: values and percentile bands match the alt text; title and subtitle name the match | PASS |
| 31 | 02 creators | PASS |
| 32 | 03 scatter: Cancelo far right, Saidu top left, labels readable | PASS |
| 33 | 04 average positions: Cancelo left, Adeyemi right, Fariñas inside on the right | PASS on content. FAIL on layout: the Bernal marker covers the "Jesus" label and the Koundé marker clips "Goren" (E18). The alt text "Fariñas just inside him" understates the gap, since he is well behind Adeyemi (E19) |
| 34 | 05 heatmaps | FAIL. The subtitle "Zaragoza's touches sat deep" contradicts the 49% share in the opposition half and a hot zone high on the right; the alt text has the same problem (E17) |
| 35 | 06 radar: Zaragoza ahead only on interceptions and total shots | PASS |
| 36 | 07 match statistics | FAIL. The subtitle "Barça made all three big chances" is wrong: there were four big chances and Zaragoza made one (E16) |
| 37 | 08 goal timeline, red line at 66, substitution rail | PASS |
| 38 | 09 goal 1: Cancelo left, Adeyemi right | FAIL. The card says "about two metres" while the footer says "shot from 5 m"; the subtitle says "four passes", but the switch is three. The ball goes into the attacker's right side of the goal, so the alt text "goalkeeper's right" is the wrong way round (E13, E15) |
| 39 | 10 goal 2 | PASS |
| 40 | 11 goal 3: Cancelo on the right, ~27 m, ~8 m | PASS. The alt text "low to the goalkeeper's left" is reversed, because the ball goes into the attacker's left side (E14) |
| 41 | 12 momentum: red line at 66, 63-87 all Zaragoza | PASS. Minor: the Adeyemi 12' marker floats above a small bar (cosmetic, not counted) |
| 42 | 13 two halves | PASS |
| 43 | 14 shot map: 9 v 14, gold rings | PASS. The alt text "nine shots all close to Zaragoza's goal" is loose, since two were outside the box (E20) |
| 44 | 15-17 ratings, back line, midfield | PASS |
| 45 | 18 score card (not in body) | PASS. The match name appears in both the title and the subtitle line, which is redundant but not an error |
| 46 | Credit "Dev Das · BarcaFutbol · @HackrLife" on all 18 | PASS |
| 47 | Small dark-grey "Data: Sofascore" bottom left on all 18; Sofascore never in a title, subtitle or legend | PASS |

## Step 4. Dev's rules, structure, style
| # | Check | Result |
|---|---|---|
| 48 | Draft never names Sofascore (body, headings, captions, alt text, standfirst, src comments) | PASS |
| 49 | No chart walkthroughs | FAIL: "Cancelo sits alone on the creating side" (E3), "Two numbers in the full list deserve a mention" (E4) |
| 50 | Headings specific to the match | FAIL: "The Players Around the Main Event" is stock (E23); the other five are specific |
| 51 | No em-dashes or en-dashes | PASS |
| 52 | No bullet lists in the body (YAML tags only) | PASS |
| 53 | Structure ONE PLAYER'S EVENING: Cancelo close-up opening, pizza first, creators bar and creator-finisher scatter, team picture (positions, heatmaps, radar, stats), goals, close on where Cancelo goes next | PASS |
| 54 | Rotation: not in the previous five structures (QUESTION, MOMENT, LEDGER, CALLBACK, UNSUNG); opening differs from the previous review (LEDGER: what the scoreline says); first chart is a pizza (previous: xG card) | PASS. Note: the opening is a present-tense scene like THE MOMENT two reviews ago, which is allowed. Hygiene: STRUCTURES.csv ends with a duplicated header row, and this review is not yet appended |
| 55 | Consecutive charts introduced differently | FAIL: 13 and 14 are both introduced by a question with a fragment answer ("How different were the two halves?" / "Very." then "Where did ... lead?" / "Mostly from distance.") (E22) |
| 56 | Spelling and consistency | FAIL: the title and H1 use "Barca" while the body uses "Barça" (E24) |
| 57 | Leftover writer notes | PASS. Only `<!-- src -->` comments remain, which are fine for checking but must be stripped before publishing |

**58 items checked. 30 FAIL lines raised across them, folded into the errors below.**

## OPEN ERRORS: 28

E1. Para "This was a role Flick had only just found for him": "Reports after the match say Flick first used Cancelo as a winger off the bench at Málaga four days earlier, and that he started him there on Tuesday because Lamine Yamal and Roony Bardghji are injured." -> "Reports after the match say Flick first used Cancelo as a winger off the bench at Málaga three days earlier, and he started him there on Tuesday with Lamine Yamal and Roony Bardghji injured."

E2. "the pattern is familiar for a top-flight side away at a team from the division below, with one twist." -> "the pattern is familiar for a top-flight side away at a team two divisions below, with one twist."

E3. "Cancelo sits alone on the creating side: four key passes and not a single shot." -> "Cancelo was all creation: four key passes and not a single shot."

E4. "Two numbers in the full list deserve a mention." -> "Two other numbers matter." AND "a lot for a side with two-thirds of the ball, and nearly all of them, 20, came after half-time." -> "a lot for a side with two-thirds of the ball, and 20 of them came after half-time."

E5. "Without Cancelo, and for 24 minutes without an 11th man, Barça stopped crossing altogether, and Zaragoza started." -> "After the break, with Cancelo for 21 minutes and then a man down, Barça all but stopped crossing, and Zaragoza started."

E6. "But the momentum started turning before the red, and the drop in crossing is too sharp to be only game management. Without the player who made every big chance, there were no more." -> "But the momentum started turning before the red, and the big chances had already stopped at half-time, while Cancelo was still on the pitch."

E7. "and Flick's half-time changes may well have been made with Real Sociedad on Saturday in mind." -> "and Real Sociedad come to Barcelona on Saturday."

E8. "The red did not start Zaragoza's best spell, but it made sure Barça could not end it." -> "The red did not start Zaragoza's best spell, and Barça did not have the better of a minute again until the 88th."

E9. "Every big chance and every completed cross came from one player, and once he was gone the crossing stopped and the big chances stopped with it." -> "Every big chance and every completed cross came from one player. All three big chances came before half-time, and after it Barça attempted two crosses in 45 minutes."

E10. "and it is why the first two goals followed the same route. Barça drew Zaragoza's block towards the right, moved the ball across the pitch in a few passes, and found Cancelo in space on the left before the block could slide back over." -> "and the first two goals followed the same route: the ball started on the right, crossed the pitch in three passes and reached Cancelo on the left."

E11. "The headers were not won by height. They were won by the quality and timing of the delivery." -> "None of the three scorers is a target man, and all three goals came from Cancelo's delivery."

E12. "They were the reason the second half stayed at 0-3, along with Joan García's three saves." -> "The second half stayed at 0-3 with those two in front of Joan García, who made three saves."

E13. Goal 1 distance (the data puts Jesus 1.8 m from the line, about 5 m from goal; the chart prints "shot from 5 m"): opening paragraph "Gabriel Jesus heads it in from about two metres." -> "Gabriel Jesus heads it in from about five metres, inside the six-yard box."; goal paragraph "and Jesus met it about two metres out." -> "and Jesus met it about five metres from goal."; chart 09 alt text "headed in by Jesus from about two metres, low to the goalkeeper's right" -> "headed in by Jesus from about five metres, low into the right-hand side of the goal"; chart 09 card text "for Jesus to head in from about two metres." -> "for Jesus to head in from about five metres." (regenerate the PNG).

E14. Chart 11 alt text "and Jesus heads in from about eight metres, low to the goalkeeper's left" -> "and Jesus heads in from about eight metres, low into the left-hand side of the goal".

E15. Chart 09 subtitle "Right side to left side in four passes, Cancelo's cross, Jesus's head" -> "Right side to left side in three passes, Cancelo's cross, Jesus's head" (regenerate).

E16. Chart 07 subtitle "Zaragoza shot more; Barça made all three big chances" -> "Zaragoza shot more; Barça made three of the four big chances" (regenerate).

E17. Chart 05 subtitle "Barça camped in Zaragoza's half; Zaragoza's touches sat deep" -> "Barça camped in Zaragoza's half; Zaragoza's touches split almost evenly" (regenerate); alt text "Zaragoza's touches spread through their own half with less presence high up the pitch" -> "Zaragoza's touches spread across the pitch, about half of them in Barcelona's half".

E18. Chart 04: nudge the Bernal (22) marker off the "Jesus" label and the Koundé (23) marker off the "Goren" label, then regenerate. No text change.

E19. Chart 04 alt text "Adeyemi high on the right with Fariñas just inside him" -> "Adeyemi high on the right with Fariñas inside and behind him".

E20. Chart 14 alt text "Barcelona's nine shots all close to Zaragoza's goal" -> "Barcelona's nine shots, seven of them inside Zaragoza's box".

E21. "taking off Adeyemi and Dani Olmo, the scorer of the second goal and one of the midfield three, for Gordon and Orian Goren." -> "taking off Adeyemi, the scorer of the second goal, and Dani Olmo, one of the midfield three, for Gordon and Orian Goren."

E22. Repeated chart lead-in (13 and 14): "Where did Zaragoza's late pressure actually lead?" -> "Zaragoza's late pressure produced shots, but mostly from distance." AND "Mostly from distance. Eight of Zaragoza's 14 shots" -> "Eight of Zaragoza's 14 shots".

E23. Heading "## The Players Around the Main Event" -> "## Fariñas's 113 Touches and the Ten Who Held On".

E24. Title (front matter) and H1: "Barca beat Zaragoza 3-0 to reach the Copa last 16." -> "Barça beat Zaragoza 3-0 to reach the Copa last 16." (both occurrences).

E25. "How many cup matches he misses is up to the competition committee, and the round-of-16 draw is on Friday." -> "How many cup matches he misses is up to the competition committee, and the federation says the round-of-16 draw is on Friday."

E26. "Watch João Cancelo for the first seven minutes at the Estadio Ibercaja and you would not guess he is a full-back. He is high on the left, in Zaragoza's half, with Alejandro Balde behind him." -> "Watch João Cancelo at the Estadio Ibercaja and you would not guess he is a full-back. He plays high on the left, in Zaragoza's half, with Alejandro Balde behind him."

E27. "Cancelo got them there almost on his own, and then left them to finish it without him." -> "Cancelo made every goal that got them there, and then left them to finish it without him."

E28. "gave Barça three big chances and three goals in 42 minutes against a side that defended deep." -> "gave Barça three big chances and three goals in 42 minutes against a third-tier side."

Non-draft note: matches/STRUCTURES.csv ends with a duplicated header row; remove it when this review's row is appended.
