# Check B: analysis and visuals (Pedri vs Vitinha)
Checked 29 Dec 2026 (UTC). Draft and charts not edited.

## Data diff: no revisions since 28 Dec
Actor zen-studio/sofascore-scraper, 3 calls, each capped at $1.00.

| Pull | Run ID | Dataset ID | Result |
|---|---|---|---|
| Both players, current league | dFyPDEAOtS0ICkkEf | QMdOcDaZZdXr6GzXF | 30 season fields per player match data.json; 17 + 12 match ratings match chart-data/11; averages 7.20 and 7.70 match |
| Both players, season 96518 (UCL) | f8T3NLitr8hJxjNG3 | eIVFIicdrpwFiWCfx | 20 fields per player match data.json; averages 7.04 and 7.78 match; 5 + 6 match ratings compared by eye, all match |
| Match 16938793 | seZlpKOjOQg2n8qsI | 1Bg0p95LL7jILvacd | statistics, incidents and all 46 players' lineup statistics identical to raw/ |

Not re-pulled: the 38 squad files behind percentiles and medians, heatmaps, the October 2025 match, 2025/26 season rows. Those were checked against the saved files only. Quotes were compared with sweep.md, not with the live pages.

## Must fix
1. **"Which of them has been better", year-on-year paragraph: "Pedri's passing has not moved."** Chart 12, directly above, has his completed long balls falling from 4.02 to 2.77. Fix: "Pedri's passing volume has not moved, ... though he hits fewer long balls, 4.02 then and 2.77 now."
2. **Same paragraph: "Vitinha has grown into more of everything."** His dribbles (0.55 to 0.50), recoveries (5.81 to 5.67) and tackles (1.02 to 0.90) fell. Fix: "Vitinha does more with the ball:".
3. **Same paragraph: "Those are the parts of his game that need fresh legs, and he has had them only in patches."** Unsupported cause. Recoveries rose, and his interceptions are 1.74 per 90 in the Champions League against 0.31 in LaLiga. Fix: cut it, or offer fitness as one possible reason.
4. **Two meetings: "each man doing the other's speciality."** Wrong logic. Recoveries are Pedri's speciality, but duels are Vitinha's weakest area (71st of 71). Fix: "In the first, Pedri won nine duels, and it was Vitinha who recovered the ball 11 times, which is usually Pedri's line of work."
5. **Chart 10 subtitle and draft caption: "their two Champions League meetings."** They also met in the 2023/24 quarter-final, April 2024 (from background knowledge, not in raw/). The prose limits itself to "since the autumn of 2025"; the chart and caption do not. Fix: "Champions League meetings since 2025" in both.
6. **Rodri section: "because Rodri has missed games", "when Rodri was out", "Without Rodri"; heading "if Rodri were not there".** Rodri came on in four of the seven: Athletic 27 min, Rayo 26, PSG 30, Deportivo 33. He was absent only for Atlético away, Villarreal and Sabah. Deportivo, used as evidence, is one of the four. Fix: "when Rodri did not start", and state that he came off the bench in four.
7. **Chart 8 title "The same Pedri with or without Rodri."** Same problem, and the chart's own rows disagree: duels won 2.65 to 4.86, long balls 3.43 to 2.01, possession lost 11.94 to 9.22. The prose says he becomes "a more combative and more careful player". Fix: "Rodri on the bench, same passing volume" or similar.
8. **Verdict: "few midfielders in Spain do any of them better."** False for beating a man: Pedri is 25th of 89 for completed dribbles. It holds for recoveries (1st) and key passes (6th). Fix: limit the claim to those two.
9. **Champions League section leaves out what goes against Pedri.** The article credits him with dribbles and duels on league numbers. In Europe he has 1 completed dribble in 310 minutes to Vitinha's 4 in 524 (0.29 v 0.69 per 90), and 4 duels won to 11 (1.16 v 1.89), winning 25% of his. Fix: add one sentence.
10. **Verdict: Vitinha "keeps it better"; build-up: "also the safer of the two."** True in the leagues (8.2 v 10.8 lost per 100 touches). In the shared competition it is level or reversed: 12.3 for Vitinha, 11.8 for Pedri, as chart 9 has it. Fix: say "in the league" and mention the European figure.
11. **"His matches included Sabah and Feyenoord while Vitinha's included City and Villa away."** One-sided. Vitinha also had Slovan Bratislava at home (6-1), and Pedri also had Villa and PSG. Fix: name Slovan too.
12. **Chart 7 footnote: "larger number = his value per 90."** Both numbers are the same type size, and the percentile is usually the larger figure (2.77 / 67). Fix: "top number = his value per 90, bottom = percentile".

## Optional
1. "His one real gap is interceptions": he is also 15th percentile for being dribbled past (76th of 89), which the previous section mentions. Suggest "His clearest gap".
2. "The numbers agree with him completely": Vitinha is 71st percentile for recoveries, 61st for interceptions and 84th for avoiding being dribbled past. Suggest "On duels, the numbers agree with him". His duel count is also low because he contests few (3.58 per 90); he wins 50%.
3. "Close to last for tackles and duels": he is last for duels, as the section before says.
4. "It is hard to run a match from the treatment table": he missed two league and European matches through injury. The 67-minute average comes mostly from substitutions and bench appearances.
5. Small counts not given: possession won in the attacking third is 11 events for Pedri; the big chances comparison is 4 v 2 and 5 v 2.
6. "Better opponents push Vitinha back" is stated as cause. The deeper position is supported (46% of actions in the opposition half in Europe, 57.6% in the league); the reason is inference. The same goes for "One man jumps out to press... The other holds his ground."
7. "Luis Enrique saw a man of 172 centimetres... and decided": invented motive. Mark it as our reading.
8. The closing advice asks for more edge-of-box arrivals "of the kind that beat us in Paris", but the opening calls that shot a 0.03 chance. Suggest arrivals inside the box.
9. PSG's possession is offered as a reason for Vitinha's volume, but the clubs' league passing totals are close (732 a match v 707).
10. Prose near to reading a chart aloud: "look at who keeps Vitinha company at that end of the scale", "with the densest patch just over halfway", "the two shapes separate". None uses the banned phrase.
11. Chart 1: the "Maxime López" label sits on the dashed median line. Nudge it up.
12. Rodri is gold in charts 1 and 8 and grey in chart 2.
13. Chart 7: Vitinha's 0-percentile duels slice still has a visible wedge.
14. Chart 9 says "six matchdays"; Pedri played in five.

## Checked and passed
- Prose figures not listed above agree with data.json, derived.json and the re-pull, including 160 players, median 41.5, ranks, pass shares, 1 in 32 v 1 in 63, minutes averages and 6 full matches in 18 starts.
- PSG 4-2 Barça: 53% possession, Pedri off at 60 with the score 1-1, Vitinha 81' for 3-2, 0.03 xG, two errors leading to shots.
- "Very few" near the top for both passing and recoveries: 6 of 160 are at the 90th percentile or above in their own league for both (Pedri, Rodri, Koke, Enríquez; Cásseres, Diop).
- Main verdict (Vitinha controls more, Pedri suits Barça beside Rodri) follows from the numbers once must-fix 8 to 10 are made. League-strength caveat present in the first section and the percentile section.
- No "the chart shows", em-dash, betting advice or "Sofascore" in title, prose, headings, alt text or captions. Headings are specific. No two consecutive charts are introduced the same way. No spelling or grammar errors found; British English throughout.
- All 12 charts opened (at 1400px wide). Values match chart-data and prose; player colours consistent; credit line and small data line present on all; no clipping, and no overlap beyond optional 11. Alt text and captions match, except the chart 10 caption (must-fix 5).
