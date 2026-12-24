# Check B: analysis and visuals, Youri Baas scout report

Checked 24 Dec 2026 (session date). draft.md and charts not edited.

## Re-pull
| Input | Run | Dataset | Result |
|---|---|---|---|
| players 1000228, 1094827, 1402913 (attributes, seasonStatistics) | BZRQLao7XCmYQtUOy | 2pGwZdFpLp0kdlm3D | 54 values compared (18 each) with data.json: 0 real differences |
| match 16312114 (details, lineups) | qgSB7HxqYtPK7707w | 6xzyf2VmEtWaSpxBE | 1-1; Baas's 77 stat fields all identical, incl. 6 duels won, 0 lost, 6 clearances |

`passes_p90` in data.json is attempted passes (Baas 81.7 attempted, 75.9 completed). That explains the only three mismatches. He is first in the Eredivisie on attempts.

Scope: 13 of 13 charts opened; charts 1-13 values compared by eye with chart-data; ranks over the 309 and the 43 recomputed; 15-match role log, standings, fixtures and kick-off times read from raw/. External article links were not reopened: quotes were compared with sweep.md only.

## Errors, by severity

### High
1. **Opening, paras 1-2 and "Why does the left foot matter?": the ban does not clearly open the centre-back gap claimed.** Martín was at left-back when sent off (match review of 19 Dec, which says it is the *left-back* position to fill against Espanyol). The draft says that too, two paragraphs after saying "the position has to be filled by someone playing on his weaker side". Fix: "Any time Martín is suspended, or used at left-back as he was that night, the left side of the centre goes to a right-footer."
2. **"Is this season real?", Voetbal International quote: motive invented and context cut.** "Baas sounds less sure" and "which is what players say when they are not certain everyone does". Sweep item 3 has him saying "I don't feel that either, mind" directly before the position line. Fix: delete both; write "He said he does not feel that is happening to him, and that everyone knows what his position is."
3. **Standfirst, "The best passer among them is 23".** "Them" is the 309. He is 5th for opposition-half passes, 11th for passes and 24th for accuracy. Fix: "The best passer among the left-footers we found is 23".
4. **Verdict: "The passing is good enough for this team today, the recovery work is better than what we have".** The first conflicts with 26 per match outside three games, 19 v PSV, 14 v AZ, and with "the reasons to wait". The second is a cross-league comparison the draft itself says to distrust. Fix: "The passing is the best we found in this group, and he recovers the ball more often in the Eredivisie than either Barça defender does in LaLiga."
5. **"What happens when the level goes up?", long balls.** Called "harder to excuse" at 1.29 per 90, but Martín completes 1.07 for Barça (chart 9), which the text never says. "Would like somebody at the back who can find them" is also an unsupported club wish. Fix: add Martín's 1.07 and Cubarsí's 2.19; say Baas would not add long passing to the left side.

### Medium
6. **"The versatility will appeal to Flick, who has made a habit of it"**: no source. Same for "a job Flick needs done most weekends". Fix: "The versatility is useful" / "a job Barça's centre-backs do often".
7. **Chart 7 caption, "Three afternoons against teams that sat deep"; verdict "three generous opponents".** No data on how deep they defended. Willem II and Excelsior kicked off at 20:00 local. Excelsior drew 2-2. Fix: "Three home matches against Willem II, Excelsior and ADO account for more than half of the total." The supported context: ADO and Willem II are 17th and 18th, Excelsior 11th.
8. **"One good evening in Rotterdam"**: Feyenoord v Ajax kicked off at 14:30 local. Fix: "One good afternoon".
9. **"The team explains part of it, then, and the player explains the rest."** One team-mate on the other side is not a control for role, side or opponents, and Baas's total includes left-back and midfield minutes (final-third passes cannot be split by role). Fix: "The team explains part of it; the gap to Bouwman suggests the rest is his role or his own passing."
10. **Dribbled past excused by possession.** Fewer chances to defend can explain few clearances and interceptions; it cannot explain being dribbled past more often. Fix: apply the excuse to the first two only.
11. **Top speed: "would lose fewer races".** One peak reading each, from different leagues; his 34.9 ranks 19th of the 43. Fix: drop the inference or add the rank.
12. **"The step up, which has gone badly twice" and chart 10 title "THE STEP UP HAS HURT HIM BEFORE".** Evidence is average rating only, which the draft calls "a blunt tool". The title also reads as an injury. Fix: "his ratings fell in Europe in two seasons"; title "HIS RATINGS HAVE DIPPED IN EUROPE".
13. **Standfirst, "The numbers explain the interest"**: treats the interest as fact. Sweep: disputed, denied by Cruijff, "about 0.0" from Verweij. Fix: "explain why he was linked".
14. **Data dates not disclosed.** Portugal, Belgium, Austria, Switzerland and Denmark (181 of 309) are from 9-10 Dec; the rest from 23 Dec. Affects "fifth of the 309". Fix: one clause in "Two limits belong here".
15. **"Barça have had enough experience of hamstrings this year"**: no source in sweep.md or raw/. Fix: cut.
16. **Chart 2**: the bars for 15, 5 and 1 are the same width. Fix: scale them or use equal boxes throughout.
17. **Chart 8**: "Every league touch location" is wrong: 1,507 map points v 1,345 touches (Baas), 1,300 v 1,182 (Martín). Text "40% of his touches" has the same fault. Fix: "Season heatmap locations"; "40% of the points on his season map".

### Low
18. **Chart 4**: the 1.29 long-ball label sits over the centre hub and its slice is almost invisible. "Passes" is attempted while other pass measures are completed. Fix: move the label out; "Passes attempted".
19. **Chart 6**: axis starts at 5 with no note (chart 10 has one). Fix: add the note.
20. **Chart 5 title "A DIFFERENT PLAYER SINCE AUGUST"** contradicts the text, which credits the role. Fix: "A DIFFERENT JOB SINCE AUGUST".
21. **Chart 11 title "WHAT A CENTRE-BACK IS SUPPOSED TO DO"** reads as a dig at his competence. Fix: "THE DEFENSIVE NUMBERS".
22. **Chart 12 title "FIVE LEFT FEET"**: Zabransky is two-footed (footnoted). Fix: "THE SHORTLIST".
23. **Chart 13 caption "Nobody else in the group reaches 30 passes"**: needs "in the opposition half per 90".
24. **"whether or not he is any good at them"**: humour close to competence. Fix: "whatever his own quality".
25. **Zabransky "is a better defender than Baas on this evidence"**: rests on duels and errors; Baas recovers the ball more (5.24 v 3.67). Fix: "wins more of his duels than Baas".
26. **"paying for four months of a new role"**: 11 of his 14 league starts were at left centre-back. Fix: "four months of new numbers".
27. **Laporta, "When asked about the position ... he pointed at the academy"**: sweep item 22 has him first praising Martín and Cubarsí and naming others. Fix: "Laporta also named Sergi Mallans as an option there".
28. **"as Dutch outlets reported"** has one link, to one outlet. Fix: "as FCUpdate reported".

## Passed
- Credit exact on 13 of 13. "Data: Sofascore" present, small and low contrast on 13 of 13; in no title, subtitle or legend.
- Chart values match chart-data; side of the pitch correct (left) on chart 8. No clipping. Only overlap: item 18.
- Prose, captions and alt text: Sofascore not named; no em dashes, odds or banned words; no "the chart shows"; 8 of 8 section headings are questions; no one-line paragraphs.
- Nothing says or implies that Baas wants the move. No spelling errors found; British English throughout.
- Fixtures, standings (Heerenveen 3rd, 34; Barça 51 v 43), contract, age, LCB split (225 of 435; 26.25; 1.00 key passes) all match raw/.
