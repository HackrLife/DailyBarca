# Check A (data), independent — Fermín López profile

Checker A, independent of the writer. Sources: only `raw/` (see raw/runs.md) and, for the City match (event 16938782), `matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/` (meta.json, incidents.json, lineups.json; plus team-2817-postmatch-lastMatches+nextMatches+squad.json for the fixture list). I did not use the writer's check files, derived.json or chart-lib. I wrote my own Python (scratchpad `squad.py` plus inline scripts) that reads the raw JSON directly.

Abbreviations: SCR = raw/season-career-ratings.json; IHR = raw/identity-heatmap-rest.json; PRO = raw/profile.json; SQ = raw/barca-squad-season-stats.json; TSQ = raw/team-2817-squad.json; ALA = raw/match-16421091-incidents.json; CITY = City match raw folder.

Formulas: per 90 = stat / minutesPlayed × 90. Percentile = (other players below Fermín) / 8 × 100. There were no ties. Over- or under-performance = actual minus expected. Lane and depth shares = sum of point `count` in each band / 815 total weight. Thresholds: y<33.3 = right lane, y≥66.7 = left lane, x≥66.7 = final third, x<33.3 = own third. No point falls exactly on a band edge.

**Items checked: 176** (about 128 in the prose, standfirst, headline and captions; about 48 chart labels and values across 12 PNGs and 12 chart-data JSONs). Also checked: the HTML text against final.md.

## Headline, standfirst, opening (City)
| Claim | Result | Source |
|---|---|---|
| 14 G+A, 934 LaLiga min; No. 7 | PASS (goalsAssistsSum 14, minutesPlayed 934, shirtNumber 7) | SCR seasonStatistics; PRO |
| 8 goals, 6 assists; 9.6 v Alavés | PASS | SCR; seasonRatings 16421091 = 9.6 |
| Fermín headed the City opener on 34' | PASS (goal at 34', bodyPart head, score 1-0) | CITY/incidents.json |
| Haaland equalised 73'; Raphinha won it 2-1 on 78' | PASS (Haaland 73' 1-1; Raphinha 78' 2-1, assist Olmo) | CITY/incidents.json |
| Withdrawn 84', rating 7.3 | PASS (sub 84' Balde for Fermín; minutesPlayed 84, rating 7.3) | CITY/incidents.json, lineups.json |
| 8 Dec 2026, Barça 2-1, event 16938782 | PASS | CITY/meta.json |
| Fermín and Olmo both started; Olmo made the winner | PASS (substitute false for both; assist1 on 78' goal = Dani Olmo) | CITY/lineups.json, incidents.json |
| Celta at home on 5 Dec was the last LaLiga game in the data | PASS (16462494, R15, 4-1, isHome) | SCR seasonRatings; IHR lastMatches |
| CL "all before City": 5 apps | PASS (CL 26/27 = 5 apps = R1–R5) | SCR careerStatistics; IHR |

## Why now / card facts
| Claim | Result | Source |
|---|---|---|
| Age 23 (born 2003-05-11) | PASS | PRO |
| Listed as attacking and central midfielder | PASS (AM, MC) | PRO |
| Contract to 30 June 2031; €113m | PASS | PRO |
| 13 apps, 11 starts, 934 min | PASS | SCR |
| 1.35 G+A per 90 | PASS (14/934×90 = 1.349) | SCR |
| Average rating 7.60 | PASS (98.8/13 = 7.6) | SCR |
| 8 goals equals best LaLiga tally, 8 in 23/24 over 1,451 min | PASS (other LaLiga seasons had 6 and 6) | SCR careerStatistics |
| Shirt number moved from 16 to 7 | 7 PASS; the earlier 16 is UNVERIFIABLE from raw (Rodri now wears 16) | TSQ |

## Chart 01 and form prose
| Claim | Result |
|---|---|
| 13 ratings; 3 above 8.5 (8.6, 8.9, 9.6); 3 below 7 (6.2, 6.4, 6.6) | PASS (SCR seasonRatings) |
| 8.6 at Elche, first league game (23 Aug, R2, the earliest date) | PASS |
| 8.9 at Valencia; 9.6 v Alavés | PASS |
| 8.3 in the 2-1 win at Atlético on 8 Nov | PASS (16421101, Atlético 1-2 Barça) |
| 6.2 at Sevilla; 6.6 at Levante; 6.4 in the 2-1 home defeat to Real Madrid | PASS (16421080, 1-2, home) |
| Chart: all 13 points, H/A markers, dates, average line at 7.60 | PASS |

## Chart 02 and heatmap prose
| Claim | Mine | Result |
|---|---|---|
| Right lane 50.4%, centre 31.9%, left 17.7% | 50.43 / 31.90 / 17.67 | PASS |
| Final third 40.1%, middle 47.4%, own third 12.5% | 40.12 / 47.36 / 12.52 | PASS |
| Chart: right lane in final third 15.8%; 722 points, weight 815, 13 matches | 15.83; 722; 815; 13 | PASS |
| Orientation (low y = Barça's right) | Corroborated indirectly: in the ALA event coordinates, Cancelo (right-back) and Lamine (right winger) sit at low y. The writer's direct check (run FfkgLV2tizWsb5tbY) was not saved. | PASS with caveat |
| Brightest patch in the right half-space, just inside the opposition half | Matches the PNG | PASS |

## Chart 03 and competitions prose
| Claim | Result |
|---|---|
| CL: 5 apps (3 starts), 324 min, 1 G, 2 A, rating 7.06 | PASS (SCR careerStatistics) |
| NL: 5 apps, 226 min, 0 G, 0 A; chart 2 starts, 6.62 | PASS |
| Barça all competitions: 9 G, 8 A, 1,258 min (LaLiga + CL) | PASS |
| Chart LaLiga row: 934, 13 (11), 8, 6, 7.60 | PASS |

## Charts 04 and 05, finishing prose
| Claim | Mine | Result |
|---|---|---|
| G+A per 90: 0.50 / 0.79 / 0.75 / 1.35 | 0.496 / 0.789 / 0.751 / 1.349 | PASS |
| Output up 80% in a year | 1.349/0.751 = +79.6% | PASS |
| xG+xA per 90: 0.57 last season, 0.69 now | 0.574 / 0.692 | PASS |
| Chart 04 grey bars: 0.55, 0.71 | 0.549, 0.713 | PASS |
| G−xG +3.38; A−xA +3.44 | 3.385; 3.438 | PASS |
| 25/26: G−xG −0.98; A−xA +4.53 | −0.98; +4.53 | PASS |
| Chart 05: 23/24 +0.43 / −1.27; 24/25 +0.33 / +0.72 | matches | PASS |
| Conversion 8.8% → 26.7%; 8 from 30 shots; 16 on target | 8.82; 26.67; 30; 16 | PASS |
| All 8 goals inside the box; 4 left foot, 4 right foot | PASS | |
| 26.7% is "more than three times" 8.8% | 3.02× | PASS |

## Chart 06 (pizza) and comparison set
| Claim | Result |
|---|---|
| Set of 9 with ≥450 min (Lamine 1237, Raphinha 1117, Pedri 1150, Gordon 947, Rodri 882, Adeyemi 630, Olmo 525, Bernal 525, Fermín 934); Gavi 261 and De Jong 298 excluded | PASS (SQ) |
| Goals 0.77, 3rd, behind Raphinha and Lamine | PASS (0.771) |
| Assists 0.58, 3rd | PASS (0.578) |
| Possession won in attacking third 0.87, 2nd, behind only Lamine | PASS (0.867; Lamine 0.946) |
| xG 0.44, 4th, behind Raphinha, Adeyemi, Lamine | PASS |
| xA 0.25, 4th; big chances created 0.96, 4th | PASS (0.247; 0.964) |
| Shots 2.89, 6th; final-third passes 13.97, 6th | PASS |
| Chart values for all 13 slices (2.51, 5.30, 1.54, 2.79, 1.45 etc.) and percentile bands | PASS (Fermín's SQ row also matches the SCR totals on all 18 fields) |
| Percentile definition, stated as share of the other eight he beats | PASS (no ties) |
| "The blue slices are honest about the rest", followed by shots and final-third passes | **FAIL (minor):** in the PNG, shots and final-third passes are grey (37.5th, "Below 50th"), not blue |
| Set described as "every Barcelona attacker or midfielder in the data" | **FAIL (methodology wording):** the set is the writer's own pull of 11 players. TSQ lists other attackers and midfielders who were never pulled: Gabriel Jesus, Roony Bardghji, Òscar Gistau, Hamza Abdelkarim, Jesse Bisiwu, Brian Fariñas. Whether any of them passes 450 min is unknown |

## Chart 07, Fermín v Olmo
| Claim | Result |
|---|---|
| xA 0.43 v 0.25; key passes 3.77 v 2.51; final-third passes 26.4 v 14.0 ("nearly twice", 1.89×) | PASS |
| Goals 0.77 v 0.34; xG 0.44 v 0.32; touches in box 5.30 v 4.97 | PASS |
| Shots 3.60 v 2.89; xG per shot 0.15 v 0.09 | PASS (0.154 / 0.088) |
| Minutes 934 v 525; ten metrics in the chart | PASS |
| Chart: assists 0.69 Olmo, big chances 1.54, tackles 1.45 v 1.54 | PASS |

## Chart 08 and Alavés prose (event 16421091)
| Claim | Result (ALA) |
|---|---|
| 6-1, 31 Oct 2026, round 11, home | PASS |
| 8': Fermín high on the left of the box (91.7, 72.6) slides it across; Raphinha 1-0 | PASS |
| 23': Fermín in the right channel (96.2, 30.4), assisted by Lamine, 2-0, xG 0.05 | PASS (0.0534) |
| 41': interception at (54, 45), just past halfway; assist to Raphinha, 3-0 | PASS |
| 45+1': Fermín's pass on the right to Cancelo, who assists Lamine, 4-0 | PASS |
| HT 4-0; FT 6-1; Mariano Díaz 84'; Sivera in goal for all six Barça goals | PASS |
| Both of his assists went to Raphinha | PASS |
| 9.6 is the highest rating of his league season | PASS (SCR) |
| Chart arrows and positions match the coordinates; "attack →"; subtitle | PASS |

## Chart 09, home and away
| Claim | Result (SCR splits) |
|---|---|
| 467 min home and 467 away; 7 and 6 games | PASS |
| G+A per 90: 1.54 away v 1.16 home | PASS (1.542 / 1.156) |
| Rating 7.65 away v 7.56 home | PASS |
| Long balls 33.3% away (4/12) v 84.6% home | PASS |
| Chart: key passes 2.31 / 2.70; shots 3.08 / 2.70; pass accuracy 87.3 / 84.1 | PASS |
| "Long balls" is a listed strength | PASS (PRO strengths) |

## Chart 10 and the "costs" prose
| Claim | Result |
|---|---|
| Possession lost 13.9 per 90, 3rd-most, behind Lamine (22.6) and Adeyemi (15.6) | PASS |
| Pass accuracy 85.8%, 6th of 9 | PASS |
| Recoveries 2.79 per 90; Pedri 7.83; Rodri 6.22; "with the wide forwards" (Gordon 2.76, Lamine 2.69) | PASS |
| Duels won 44.8%; dispossessed 17; fouls 24 | PASS |
| 4 yellow cards, 1 red; 1 error leading to a goal | PASS |
| Chart: all 27 values | PASS |

## Red card and ban
| Claim | Result |
|---|---|
| Red card in LaLiga; Villarreal 22 Nov (home) | PASS: directRedCards 1, and it is in the home split, which fits Villarreal (16421113, 3-2, home) |
| After Villarreal his next LaLiga game was Celta on 5 Dec, with only Sabah (CL) in between | PASS (IHR lastMatches) |
| "Two-match domestic ban" / "cost us two league games" | PASS on data: Barça played two LaLiga games he is absent from, Deportivo (R14, 29 Nov) and Atlético (R23, 2 Dec) (CITY/team-2817-postmatch-lastMatches+nextMatches+squad.json). The ban length itself is press-sourced |
| Red shown from the bench after his substitution, for protesting to the fourth official; appeal failed; Flick's quote about the bench | UNVERIFIABLE from raw (press) |

## Charts 11 and 12
| Claim | Result |
|---|---|
| Creativity 58 → 75 → 83; technical 57 → 69 → 77; tactical 51; defending 35 v average 41 | PASS (PRO attributes) |
| Chart 11: all 20 values | PASS |
| Raphinha 1.24 xG per 90 | PASS (1.2448) |
| Lamine 0.44 xA, Olmo 0.43 xA | PASS (0.438, 0.430) |
| Fermín 0.44 xG and 0.25 xA; Pedri and Rodri low | PASS |
| Chart 12: all 9 points placed correctly | PASS |

## What-next section
| Claim | Result |
|---|---|
| 26.7% v 8.8%; 0.69 v 0.57 | PASS |
| Contract to 2031 | PASS |

## HTML against final.md
PASS. The body text of fermin-lopez-profile.html matches final.md word for word, and all 12 image paths and alt texts match. Note: the HTML is a body-only fragment, so the headline and standfirst are not in it. Confirm they go into the CMS title and excerpt fields.

## Advisory (not errors)
- Four-seasons section: 24/25 xG+xA per 90 (0.71, shown in chart 04) is higher than this season's 0.69. "A real improvement" is true only against 25/26, which is how the prose words it.
- Chart 09 and the prose say "Camp Nou". The venue name is in the City meta.json ("Spotify Camp Nou"), but not in Fermín's raw files.

## OPEN ERRORS (exact fixes)
1. **Pizza colour wording.** Replace "The blue slices are honest about the rest." with "The blue and grey slices are honest about the rest." Shots and final-third passes are grey (below the 50th percentile) in charts/06-pizza.png.
2. **Comparison-set description.** Replace "The set is every Barcelona attacker or midfielder in the data with at least 450 LaLiga minutes —" with "The set is every player in our pull of eleven Barcelona attacking and central players with at least 450 LaLiga minutes —". Then add after the sentence on Gavi and Frenkie de Jong: "Gabriel Jesus, Roony Bardghji and Òscar Gistau were not in the pull." (TSQ lists them; SQ does not include them.)

## Could not verify from raw
- The fifth-metatarsal fracture, surgery and missing the World Cup; the Catalunya Ràdio quote; the Ara interview (best position, false nine, wanting to win the Champions League).
- The SPORT / Barça Universal report on a false right-winger role; the Spanish press back-and-forth over Olmo.
- The earlier shirt number 16.
- How the red card happened (from the bench, protest to the fourth official), the failed appeal and Flick's bench comment.
- The transfer noise two summers ago and Flick saying he was convinced Fermín would stay.
- The heatmap orientation, directly: the writer's Lamine check run was not saved. It is corroborated indirectly by the ALA event coordinates.

No "first" or record claims need a source beyond raw. "Equals his best LaLiga tally" and "highest of his league season" are both confirmed from SCR.
