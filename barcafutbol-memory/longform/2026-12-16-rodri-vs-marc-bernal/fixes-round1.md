# Fixes, round 1: Rodri vs Marc Bernal

I read check-a.md and check-b.md in full. Every fix is in draft.md, chart-lib (build.py, rb_charts.py), charts and chart-data. derived.json was regenerated, and rodri-vs-marc-bernal.md and .html were re-exported. The export's parity check passes. Body length is now 2,993 words. All 12 charts were rebuilt. Charts 01, 07, 08, 09, 10, 11 and 12 changed, and I reopened each one and checked it. Nothing was published, and Ghost, Typefully and git were not touched.

## Data (check A)

1. **Gaps from unrounded values.**
   - build.py now computes every gap in `gaps_laliga_2627` from total x 90 / minutes, unrounded.
   - The pass gap is now 44.37 in the prose and in derived.json.
   - The long-ball ratio changed from 5.55 to 5.53. It is not quoted in the text.
   - The other quoted gaps were unchanged after recomputation (1.98, 1.61, 2.00).
2. **Dribbles.**
   - Caption 4 now reads "Bernal leads only on key passes and dribbles".
   - The prose adds Bernal's 1.11 v 0.29 successful dribbles per 90 (7 v 3).
3. **Charts 07 and 12.**
   - Chart-data 07: the misplaced opposition-half row is now computed from totals, so Rodri reads 3.79.
   - Chart-data 12: all deltas are computed from unrounded season totals. They are now Bernal accurate passes 1.05, tackles 0.37, duels won % 3.40; Rodri pass accuracy % 4.88, duels won % 3.20.
   - Charts 07 and 12 were re-rendered.
4. **Q2 cut.** The Emisoras Unidas Flick quote is gone, and so is "Flick singled out one quality". The duels section now opens with the Kannan quote (R6), tested against the duel numbers.
5. **Frontmatter date.** Left at 2026-12-17 (production date), as directed.

## Analysis (check B and check A warnings)

6. **"Neither does" rewritten.**
   - The text now says Rodri leads on more measures than not, on both sides of the ball: passing volume, touches per loss, interceptions and recoveries.
   - Bernal leads on tackles, duels, aerials and key passes.
   - Caption 2 now reads "seven of eleven" against four.
7. **Ball security.**
   - Standfirst: "per touch, loses it about half as often" (ratio 1.86, in derived.json).
   - The section heading now leads with per-touch figures. The prose calls the per-90 gap (7.09 v 8.84) "modest", and says Bernal is 2nd of 6 per 90 in the squad set.
   - The closing line of the audit section is rewritten: the gap holds per touch and in opposition-half passing; per 90 it is smaller.
   - Chart 07: the title block now says "lower is better on every row". The subtitle is "LaLiga 2026/27 to 12 Dec · Rodri 927 min, Bernal 570 min · unit in each row label". The footnote says rows are per 90, per 100 touches or season totals, and each row label carries its unit.
   - The dispossession row, where Bernal is lower, is now acknowledged in the prose.
8. **Swaps and overlaps.**
   - The opening now says "several times this season" and "a familiar move".
   - The prose says "their minutes add up to 90, which fits one replacing the other". In Athletic, Rayo and PSG, Bernal started and Rodri came on.
   - Only Málaga is called a confirmed direct swap. Aston Villa (45 + 45) "fits the same pattern".
   - The heading is now "An Estimated 136 Minutes Together in Four Months".
   - Chart 11: each bar now runs in match order, the starter's minutes first (Bernal first for Athletic, Rayo and PSG). The x-axis is 0-95, the legend is moved below the axes, the subtitle says "not a timeline of exact substitutions", and the * now means "substitution time confirmed".
   - derived.json: the "swap" label is renamed "minutes add to 90", and each shared match now records who started.
9. **Other overclaims.**
   - **Injury wording:** now "the two league games he started while Rodri was out with the November hamstring injury".
   - **"Enters at 60 minutes":** now "comes on around the hour", with his average of 28.1 minutes over 11 substitute appearances (derived.json:bernal_off_bench).
   - **"Worth trying again":** cut. The text now says nothing in the numbers measures the pair side by side.
   - **Double pivot:** the text now says Barça used a double pivot in the 4-2-3-1 (6 of 23 matches, derived.json:formations), but it paired one of these two with Pedri or Gavi. The Rodri-Bernal pairing has been a closing device.
   - **Sample sizes:** key-pass parity now notes "nine key passes all season", and the verdict says "on a small sample". Tackle success now notes "from 28 and 21 tackles, so the rate could still move". Nine key passes is also added to the sample list in the audit section.
   - **"Drifts right and deeper":** replaced. The text now says Bernal is less central, with more of his heatmap points in both his own third (21.2 v 19.3) and the final third (17.7 v 15.4).
   - **Game state:** now supported and hedged. Barça won all 11 matches in which Bernal came off the bench (derived.json:bernal_off_bench.team_results), the score when he came on is not in the data, and the text calls it a likely skew. "Three-goal lead" is cut.
   - **Heading:** now "Bernal's Year On, and Rodri's Change of League". The aerial rise now notes "on 15 aerial duels this season", and the chart 12 footnote gives contested aerials (Bernal 31 then 15, Rodri 50 then 14).
   - **Also done:** "rating rewards passing" (B A13) is replaced with the rating's own breakdown (pass 0.34 v 0.11; shot -0.03 v -0.34). The errors sentence now reads "Three errors in 927 minutes against none in 570" (B A14).
10. **Heatmaps.**
    - Every left/right claim is removed from the prose, caption, alt text, chart 09 and chart-data 09. The lane rows are dropped, and a note in the chart-data explains why.
    - Kept: third shares and the central-lane share.
    - The prose, alt text and chart now say "heatmap points, where each man's on-ball actions were recorded". The text notes that the weights exceed touches (1,392 v 1,282).
    - The section heading is now "Rodri Holds the Central Lane".

## Charts

11. **Chart 10.**
    - Rodri and Bernal markers are offset by ±0.17, and Rodri is drawn on top, so Athletic and PSG are visible.
    - Lines now break at every match the player did not play.
    - The average labels sit above their lines, on a background box.
12. **Chart 08.**
    - Each slice now shows the value and its percentile ("106.9 / 100 pct").
    - Zero-percentile slices draw a minimum sliver, and every slice has a faint full-length outline in the player's colour.
    - The label "Interceptions" no longer breaks across lines.
    - Bars are linear from the hole edge (bottom 18, height = percentile).
13. **Charts 12 and 01.**
    - Chart 12: where the two values sit within 5 points on the scale, the old dot is offset vertically.
    - Chart 01: unused-substitute cells print "unused" instead of "0".
14. **Captions 11 and 12.** Caption 11 now includes "LaLiga and Champions League 2026/27 to 12 Dec". Caption 12 includes the 2025/26 seasons, "LaLiga 2026/27 to 12 Dec" and Rodri's Premier League note. The chart 12 subtitle also names both seasons.

## Style

15. **Walk-throughs.** "The costs show in the last two rows" is replaced by "Losing a duel has a price." I found no other walk-through.
16. **Chart introductions.**
    - 05 now opens on a close-up (Bernal's eight tackles at Elche) before the wider chart.
    - 06 now opens on a quote (Kannan) that the chart tests.
    - 08 now opens with a claim ("Inside the squad the split is starker..."); the method paragraph moves after the chart.
    - 09 now opens with the finding (Rodri central; Bernal wider and more even by depth).
    - 02 now arrives after the point it proves (Rodri leads on both sides of the ball).
    - 12 now arrives after the point "Bernal's change is the like-for-like one, and it is mostly defensive".
17. **Definitions and quote framing.**
    - Defined at first use: touches, long balls, interceptions, aerial duels, dribbled past, errors leading to a shot or a goal, and dispossessed.
    - Q4 (Barça Universal citing SPORT) and Q5 (Barca Blaugranes) are now "as reported in English by".
18. **Headings and wording.**
    - Stock prefixes are dropped. Headings now:
      - "927 Minutes Against 570, and Five Starts"
      - "Rodri Completes 44 More Passes Per 90"
      - "Twice the Forward Passing, Level on Key Passes"
      - "Bernal Goes to Ground, Rodri Gets There First"
      - "Bernal Contests More Duels, Rodri Wins More of Them"
      - "5.7 Losses Per 100 Touches Against 10.6"
      - "First and Sixth of Six on Rating"
      - "Rodri Holds the Central Lane"
      - "Nine League Ratings of 7.5 or Better Against One"
      - "An Estimated 136 Minutes Together in Four Months"
      - "Bernal's Year On, and Rodri's Change of League"
      - "Small Samples, Easy Games and Safe Passes"
    - "The gap is in range" is now "The difference is in distance".
    - The double-"and" interceptions sentence is rewritten.
    - "He scored 7.1" is now "he was rated 7.1".
    - "Rodri's passes" is now "Rodri's accurate passes per 90".
    - "As a first receiver" is now "As the first passer out of the back" (B S7).
    - writer-notes now gives 14 h2 sections and 2,993 words, removes Q2 from the quotes list, and updates the descriptions of charts 09 and 11.

## Rechecks after the edits
- No Sofascore mention, em or en dash, "the chart", "look at" or "tells you" in the export.
- No left/right lane claim, no "Emisoras", no "singled out".
- All new figures are traced in draft.md comments to data.json or derived.json. New derived keys: gaps_laliga_2627 (tackles_total, keyPasses_total, successfulDribbles_total, both ratios), bernal_off_bench, formations, yoy.aerial_duels_contested, shared_summary.minutes_add_to_90 and of_which_bernal_started.
