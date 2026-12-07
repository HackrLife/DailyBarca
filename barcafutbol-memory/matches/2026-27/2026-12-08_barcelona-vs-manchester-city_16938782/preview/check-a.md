# CHECK A (data), ROUND 2: FC Barcelona v Manchester City, UCL 26/27 MD6, event 16938782

I re-ran the whole check on the current draft.md and thread.md and on all 18 PNGs (14 in charts/, 4 in charts-x/). Raw files were the only authority, read in my own code: `preview/checka/c1_city3.py`, `c2_players.py`, `c3_misc.py` and the new `c4_round2.py` (35 automated assertions, all pass). I opened every changed PNG again: 03, 06, 07, 10, 12, 14, x-12 and x-14. The unchanged PNGs (01, 02, 04, 05, 08, 09, 11, 13, x-01, x-05) have file times from before my round-1 viewing, and their figures still match raw. The writer's fixes-r1.md was read for context only.

## Items checked: ~880

That is the round-1 set of about 854, re-run on the current text and images, plus 26 new or changed items:
- the referee
- the Bernal status change
- the fresh missing-player lists, home and away
- the fresh squad injuries for both teams
- Anderson's 75th-minute injury exit at Leeds and his 90 minutes at Brentford
- Semenyo starting only at Brentford of the three games
- Enzo ahead of Haaland in prose, chart 06 subtitle and alt text
- "a third of the total" (6 of 18)
- City's 8 goals between 46 and 60 minutes and 5 after 75
- the new title, H1, standfirst, excerpt and meta_title
- the new H2
- chart 03 subtitle
- chart 10 subtitle and alt text
- chart 12 and x-12: new layout, 2-decimal values, aerials 2.00 and 1.75 per 90, the "8 of 10 (80.0%)" and "7 of 13 (53.8%)" lines, and the footnote
- prose aerials per 90 (two and 1.75)
- chart 07 legend
- chart 14 and x-14: goalkeeper labels and the "Data: Sofascore · Predicted XI: Sports Mole" line
- thread posts 1, 3 and 4 as rewritten
- thread character counts: 284, 285, 262, 292 and 342 all match len()
- the manager duel now given without "from his Chelsea days"
- the Rodri sentence now carried by the Guardian/AOL link
- the cut of "Maresca's old club"
- a check for any trace to the summary file

Fixture identity is confirmed again from raw/meta.json and raw/fresh-match-meta-referee.json:
- event 16938782
- startTimestamp 1796760000, which is 2026-12-08 20:00 UTC, a Tuesday
- FC Barcelona v Manchester City
- UCL 26/27 round 6
- Spotify Camp Nou
- Flick v Maresca
- referee Clement Turpin (France)
- lineupsConfirmed false

## Round-1 errors: all 4 fixed and checked
1. Chart 10 alt text now gives pass accuracy to Cubarsí (95.4 against Rodri's 94.9). Correct.
2. "Enzo Fernández pushed up ahead of Haaland" in the prose, the chart 06 subtitle and the alt text. Raw averageX is 66.49 for Enzo and 56.94 for Haaland. Correct.
3. The thread post 4 heading is now "LaLiga 26/27:". The per-90 lines are labelled per 90. Correct.
4. The chart 03 subtitle is now "Both keep the ball; Barça shoot and sprint far more": possession 68.6 and 61.0, shots 20.5 and 14.9, sprints 141 and 104. Correct.

## New fixes checked against raw
- **Referee "Clement Turpin":** raw/fresh-match-meta-referee.json items[0].referee (refereeId 52599). Correct. It is spelled as the data spells it, without the accent.
- **Christensen and Bernal "doubtful, both with physical discomfort":** raw/fresh-match-lineups.json, home missingPlayers type doubtful, description "Physical Discomfort". Correct. The rest of the absence list also matches the fresh lineups: Lamine, Pedri and Cancelo muscle injuries; De Jong calf; Abdelkarim thigh; Espart ankle; Pesquer national team.
- **"His move from out to doubtful":** Bernal is type "missing" in raw/lineups.json and "doubtful" in raw/fresh-match-lineups.json. Correct, but see note 1.
- **Bardghji, cruciate ligament injury, out:** raw/teams-squad.json and raw/fresh-team-2817-squad.json. Correct.
- **"City's injury list shows nobody missing":** away missingPlayers is empty in both lineups files, and no City player in raw/fresh-team-17-squad.json has an injury. Correct.
- **Anderson went off injured at Leeds in the 75th minute and played all 90 at Brentford:** Leeds incidents show a substitution at 75' with injury=true and playerOut Anderson. The Brentford lineups show Anderson with minutesPlayed 90. Correct.
- **Semenyo "started at Brentford after not starting at Arsenal or Leeds":** he started at Brentford, came on at Leeds (substitute, 28 minutes) and was not in the Arsenal line-up. Correct.
- **Goal timing and the late-goals wording:** Barça 6 of 18 conceded after the 75th minute, which is a third. City scored 8 between the 46th and 60th minutes and 5 after the 75th, and conceded 8 of 17 in the first 30 minutes (standfirst and title thesis). Correct.
- **"City have won one of their last five":** the last five are Fulham D, Napoli D, Arsenal D, Leeds W and Brentford D. Correct.
- **Aerials:** Haaland 8 of 10, 80.0%, 2.00 per 90. Cubarsí 7 of 13, 53.8%, 1.75 per 90. Chart 12 values are 4.5, 7.0, 1.25, 1.75 and 2.00 for Haaland, and 6.25, 4.25, 2.75, 1.75 and 1.75 for Cubarsí. Correct.
- **Manager duel "Maresca leads Flick 1-0":** raw/headToHead.json managerDuel awayWins 1. Correct.
- **Summary file:** no line in the draft, thread or chart-data traces to raw/fresh-fresh-pull-summary.json. The referee and Bernal now trace to the verbatim files. Only preview/notes.md (lines 21 and 56) still cites the summary file. That is a working note, not a deliverable, but the trace there is out of date.
- **Branding:** no Sofascore in the draft or thread text, headings, captions or alt text. No StatsDex and no "HackrLife Media LLC". All 18 PNGs carry "Dev Das · BarcaFutbol · @HackrLife" and a small low-contrast "Data: Sofascore". Charts 14 and x-14 read "Data: Sofascore · Predicted XI: Sports Mole".

## Errors (round 2)
None found. No fix broke anything else. I re-checked every figure in the draft, the thread and the PNGs against raw and all of them hold.

## Notes (not counted as errors)
1. **The Bernal sources disagree.** raw/fresh-match-lineups.json (match-level, 7 Dec) lists him as doubtful. raw/fresh-team-2817-squad.json from the same day's team pull (run 10) still has his squad injury status as "out", with end 2026-12-11. The draft's "move from out to doubtful in the latest injury data" is true of the match-level data. The team-level record has not caught up. The writer may want to say "the match injury list" rather than "the latest injury data".
2. "Round 6 of 8" and "positions 1 to 8 go straight to the round of 16" describe the competition format. Raw labels the places only as "Playoffs" and "Qualification Playoffs".
3. The chart 12 alt text lists Haaland's measures in a different order from the chart (aerials before goals). The content matches.
4. Rounding notes from round 1 still apply: 7.25 is shown as 7.3, and the 59.5% share uses shotmap xG.

## Could not be verified (unchanged from round 1, minus the cut items)
- **Press quotes and claims:** all of them are still SNIPPET in sweep.md, meaning none has been checked on the source page. They match sweep wording, outlet and URL. They are:
  - the Maresca quote (beIN)
  - Pedri's injury against Celta, per the club statement via Goal
  - the Lamine statement (Goal ES-MX)
  - Bernal training (beIN ES)
  - Kovačić and Nunes (beIN)
  - Flick on the schedule (Goal)
  - Koundé (Goal FR)
  - City's preview (mancity.com)
  - Rodri's "reunion with City, his former club" (Guardian via AOL)
  - the predicted XIs from Sports Mole, ClaroSports, FútbolFantasy/SPORT and tips.gg
- **ESPN line:** this still traces to the Maresca longform sweep, item 9, not to this match's sweep.md.
- **Removed claims:** "from his Chelsea days" and "Maresca's old club" were cut, so they are no longer unverified claims.

---

# ROUND 1 (kept for the record)

# CHECK A (data): FC Barcelona v Manchester City, UCL 26/27 MD6, event 16938782

Checker A, independent of the writer. Authority: `raw/*.json` only, re-read in my own scripts (`preview/checka/c1_city3.py`, `c2_players.py`, `c3_misc.py`, plus inline Python in the session). data.json and chart-data were not used as authority. Every PNG in `charts/` (14) and `charts-x/` (4) was opened and read value by value.

## Items checked: ~854

| Area | Items |
|---|---|
| Fixture identity (event ID, date/kick-off 2026-12-08 20:00 UTC = Tuesday, teams, UCL 26/27 round 6, Spotify Camp Nou, Flick, Maresca, referee null, lineups unconfirmed) | 8 |
| Draft prose: numbers, names, dates, scores, minutes, positions, points, per-90s, shares, ranks | ~140 |
| Press claims / quotes / links / outlet labels against sweep.md (and the Maresca sweep it cites) | 16 |
| Chart 01 table (12 rows x 9 cols + titles/footnote) | 111 |
| Chart 02 form (20 cards x result/date/score/opponent/venue/comp + 2 summaries + footnote) | 82 |
| Chart 03 league profiles (20 values + 12 ranks) | 32 |
| Chart 04 goal timing (24 values + subtitle) | 24 |
| Chart 05 last three (6 xG, 3 scores, 3 possession, 6 big chances, dates) | 15 |
| Chart 06 shape (16 average positions, starter/sub status, score/date) | 16 |
| Chart 07 shotmap (43 shots, 6/7 shots, 3/2 goals, locations) | 8 |
| Chart 08 Haaland per 90 (16 values + minutes) | 16 |
| Chart 09 creators (5 x xG90/xA90 + minutes) | 15 |
| Chart 10 matrix (45 values + 5 minutes) | 50 |
| Chart 11 head-to-head (8 cards x 4 + 2 summary lines + footnote) | 34 |
| Chart 12 Haaland/Cubarsí (12 values + 2 ratios) | 14 |
| Chart 13 Fermín/Enzo (18 values + minutes) | 20 |
| Chart 14 predicted XIs (22 names + shape) vs sweep | 22 |
| charts-x x-01, x-05, x-12, x-14 (same values re-checked) | 162 |
| Thread (5 posts, all numbers, char counts recomputed with len) | 30 |
| Branding: credit line and "Data: Sofascore" on all 18 PNGs | 36 |
| Forbidden names in draft/thread/captions (Sofascore, StatsDex, HackrLife Media LLC): none found | 3 |

Confirmed correct (selection): table positions/points/GD; LaLiga 45 from 16 (+8 on Real Madrid 37), PL 27 from 14 (Arsenal 31); Barça last 10 = 8W 2L, 32-14; City last 10 = 3W 4D 3L, 15-16 (EFL shoot-out counted W, 2-2); streaks (8 wins, 5 unbeaten); Brentford incidents (Haaland pen 45', Thiago 88', Kovačić off injured 55'); City last-3 xG 4.44 v 4.66, big chances 5 v 8, possession 44/51/46, all 4-2-3-1; 43 shots, Haaland 6 (3 goals), Enzo 7 (2 goals), 59.5% xG share (shotmap xG 2.654/4.464); goal-timing blocks; sprints 141 (1st) v 104 (18th); defensive-contributions rank 20 for both; all player season and UCL figures and per-90s (Haaland 12 PL goals/9.8 xG/1,250', 5 UCL/3.33 xG/360', 7 BCM, aerials 8/10, headers 2 and 4; Cubarsí 82 DC/1,052', 95.4%, 31-10 and 7/13, age 19; Raphinha 21/1,117'/15.4 xG/4 pens, UCL 4 in 215'; Fermín 8+6; Rodri 94.9%, 24.7 FT passes p90, 11/14 aerials; Doku 32 dribbles/659', UCL 14/106'; Ndiaye 0 goals/2.09 xG, 4 + 3 assists/183'; Semenyo 2+3/647'; Enzo UCL 13 KP, 1.63 xA, 397'); H2H 6-1-1 incl. friendlies, UCL-only 5-0-1, goals 12-5, Barça home 7-1, friendlies 2022 3-3 and 2024 2-2 (1-4 pens), manager duel 0-0-1; Barça missing list and Christensen doubtful; Bardghji ACL; City missingPlayers empty; next fixtures (Málaga 12 Dec, Zaragoza 15 Dec; Chelsea 12 Dec, Bradford 15 Dec). All press quotes match sweep wording, outlet and URL, and each is labelled to its outlet. No "Sofascore" in draft/thread text, headings or captions; every chart carries "Dev Das · BarcaFutbol · @HackrLife" and a small low-contrast "Data: Sofascore".

## Errors

1. **Draft line 112, chart 10 alt text.** Says: "Rodri on final-third passes, recoveries **and pass accuracy**". Raw: Cubarsí accuratePassesPercentage 95.399 > Rodri 94.898; the chart itself shades Cubarsí's 95.4 darkest. Rodri is darkest on final-third passes and recoveries only. Raw: `raw/players-profile-attributes-characteristics-seasonStatistics.json` items[id=1402913] and items[id=827606] `.seasonStatistics.statistics.accuratePassesPercentage`.

2. **Draft line 72 ("Enzo Fernández pushed up level with Haaland") and chart 06 subtitle ("Enzo Fernández pushed up beside Haaland").** Raw average positions at Brentford: Enzo averageX 66.49, Haaland averageX 56.94 (Enzo about 10 units further forward and 12 units wider, Y 37.8 v 50.2). He was ahead of Haaland, not level; the draft's own alt text (line 74) says "ahead of Haaland", so the draft contradicts itself. Raw: `raw/city-match-16363700-lineups-averagePositions.json` items[0].averagePositions.away[player.name=Enzo Fernández|Erling Haaland].averageX/averageY. Severity: low.

3. **Thread post 4 heading "Barça's survivors, LaLiga per 90:".** The Raphinha line (21 goals, 1,117 minutes, 15.4 xG) and the Fermín line (8 goals, 6 assists) are season totals, and Rodri's 94.9 is a percentage. Only Rodri's 24.7 and Cubarsí's 7.0 are per 90. The figures are right but the unit label is wrong (like-for-like labelling). Raw: `raw/players-profile-attributes-characteristics-seasonStatistics.json` items[id=831005|1153270|827606|1402913]. Severity: low.

4. **Chart 03 subtitle "Barça shoot and sprint more; City keep the ball and run less".** The contrast says City keep the ball more, but the same chart shows possession Barça 68.6, City 61.0 (and pass accuracy 90.8 v 87.8). Raw: `raw/team-2817-seasonStatistics.json` and `raw/team-17-seasonStatistics.json` `.seasonStatistics.statistics.averageBallPossession`. Severity: low (misleading wording, numbers right).

Summary: 1 factual alt-text error, 3 low-severity wording or label errors.

## Notes (not counted as errors)

- Chart 14 / x-14 carries "Data: Sofascore", but its content is Sports Mole's predicted XIs, not Sofascore data. The credit rule is satisfied; the caption correctly names Sports Mole. Writer may want to keep or adjust.
- Draft line 169: "plenty of late goals ... eight in the quarter hour after the break". The 46-60 block is not "late"; numbers (5 in 76-90, 8 in 46-60) are correct.
- Chart 03 "Shots faced 7.3" for Barça: 116/16 = 7.25, shown with half-up rounding (Python round gives 7.2). Same half-up convention in chart 12 (6.25 -> 6.3, 4.25 -> 4.3, 2.75 -> 2.8, 1.75 -> 1.8) and chart 08 (8.25 -> 8.3). Consistent, not wrong.
- 59.5% xG share uses shotmap xG (denominator 4.464); with match-stat xG (4.44) it would be 59.8%. Rounding basis only.
- Chart 07 alt "almost all central and inside the box": 5 of Haaland's 6 shots are inside the box; one (Arsenal, x=22.5) is outside. Acceptable.
- At Leeds (2 Dec) Elliot Anderson went off injured at 75' (raw incidents, injury=true). Not mentioned in the draft; may matter for team news. Raw: `raw/city-match-16363689-statistics-incidents-shotmap-momentum.json` incidents[substitution, time 75].
- The 2024 friendly is listed with City as home team (startTime 2024-07-30T23:00Z); chart 11 shows "Man City 2-2 Barça (1-4 pens)", which matches raw.

## Could not be verified against raw (press-only or outside raw)

- Every press item: sweep.md states all 68 items are SNIPPET, 0 VERIFIED (fetches blocked). So the Maresca quote "Overall, I think we're going in the right direction." (beIN), the Pedri "mild right groin injury" (Goal), the Lamine statement (Goal ES-MX), Bernal back in training (beIN ES), Kovačić doubt and Nunes knock (beIN), Flick on every-three-days rhythm (Goal), Koundé on late lapses (Goal FR), City's own preview (mancity.com), the Guardian/AOL Rodri framing, Sports Mole, ClaroSports, FútbolFantasy/SPORT and tips.gg XIs match the sweep word for word and by outlet and URL but are not verified on the page.
- ESPN claim (line 70) is sourced from the Maresca sweep item 9 (`longform/2026-12-05-enzo-maresca-coach-profile/sweep.md`), not from this match's sweep.md; wording and URL match that file.
- "The Guardian's preview" links to an AOL syndication URL (sweep item 50 says syndicated via AOL); the Guardian original was not seen.
- Rodri "left [City] in the summer", Chelsea as "Maresca's old club", and the Maresca-Flick win "from his Chelsea days": press only (sweep items 50, 51); raw has only managerDuel 0-0-1 and Rodri as a Barça player.
- "Semenyo, back in the starting XI at Brentford": raw confirms he started at Brentford and did not start at Arsenal or Leeds; "back" (return from injury) is press only (sweep item 23).
- "Positions 1 to 8 go straight to the round of 16; 9-24 knockout play-off": competition format. Raw promotion labels are "Playoffs" (1-8) and "Qualification Playoffs" (9-24); consistent but not explicit.
- "Lost Pedri doing it" (v Celta, 5 Dec): raw injury startDateTimestamp is 2026-12-06 00:00 UTC; the link to the Celta game is press (sweep item 1).
- Pedri/Lamine return timelines and Bernal training status: press only.

OPEN ERRORS (round 1): 4

OPEN ERRORS: 0

---

# Final copy re-check (final.md and thread.md)

## Method
- Ran preview/checka/c5_final.py, a copy of c4_round2.py pointed at final.md, against raw. All 35 checks pass.
- Re-ran c1_city3.py and c2_players.py against raw. Same values as before: xG 4.44 and 4.66, big chances 5 and 8, and every player figure.
- Compared final.md with draft.md in code, with the trace comments removed from both:
  - The sorted list of every number is identical.
  - Quoted strings are identical.
  - Links are identical.
  - Trace comments are identical.
  - Only five lines differ, and they hold the six wording polishes listed in reconcile.md: lines 21, 123, 130 (two polishes), 134 and 163.
  - The only capitalised words not in draft.md are "Still" and "Statistically". No name was added.

## The six polishes
None of them adds a claim. In detail:
- "yet winners of just one of those five" says the same as before: one win in the last five.
- "historical record ... albeit with an asterisk" changes wording only.
- "Still, history ..." and "The coaches matter far more, and in the dugout Maresca leads Flick 1-0" keep the claim. raw/headToHead.json managerDuel still shows awayWins 1.
- "Statistically, it is a bad one ... completely different jobs ... that is where the worry starts" changes wording only. The aerial figures that follow are unchanged and correct.
- "Put yourself in Flick's shoes ... and De Jong is out too" matches raw: De Jong is listed missing with a calf injury.

## thread.md
- Post 1 now ends "Barça have to win the first half hour." That is the draft's thesis, with no new figure.
- Character counts recomputed with len(): 291, 285, 262, 292 and 342. All match the headers.
- Every number in the thread still matches raw, as checked in round 2.

## Naming
- Sofascore is not named in final.md or thread.md.
- StatsDex and "HackrLife Media LLC" do not appear either.

## Result
No errors. The round-2 notes still stand:
- Bernal: the match injury list has him doubtful, but the squad file has him out.
- The format wording ("round 6 of 8", top 8 straight to the round of 16) is not stated in raw.
- The press items are still snippet-only, and the ESPN line still traces to the Maresca sweep.

OPEN ERRORS: 0
