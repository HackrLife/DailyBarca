# CHECK B (analysis and visuals): FC Barcelona v Manchester City, UCL 26/27 R6, event 16938782

Checker B, independent of the writer and checker A. Run date 2026-12-07. Draft, charts and git untouched.

## What was checked

| Step | Scope | Count |
|---|---|---|
| 1 Fresh pull | Run Pu6ijH5ZWQERaYtS5 (dataset ZKTNrVYMCvVsVHNYI): match details, headToHead, pregameForm, managers, lineups. Run 8vanv8RHUFriF4wE6 (dataset PcQXCOKItHy59mcow): teams 2817/17 standings, lastMatches, squad, seasonStatistics. A redundant retry, CjHwAECaQmzgXfgwH, was run with teamMatches "none" because the field list hid the large fields. It was not read. Saved: preview/checkb/fresh-pull-summary.json, team-2817-squad.json, team-17-squad.json | 2 runs read; 6 areas diffed: identity (14 fields), standings (2 domestic tables plus UCL position and points via pregameForm), last 10 results x2, H2H (8 meetings plus team and manager duel), injuries (9 Barça lineup entries plus 2 squads), season stats (about 25 values used in the draft) |
| 2 Analysis | Every numeric claim in draft.md traced to raw or chart-data, recomputed in code where derived: per 90s, sums, shares, ranks | about 75 claims; 6 errors |
| 3 Visuals | 14 PNGs in charts/ and 4 in charts-x/, opened one by one; all 14 chart-data JSONs | 18 images; 6 errors |
| 4 House rules and prose | Sofascore naming, chart intros, headings, spelling and grammar, thread rules (character counts in Python), word count, chart count | 7 headings, 14 intros, 5 posts; 5 errors |

Mechanical results (computed in code):
- Body word count is 2,041 without H2s and 2,113 with them. Title, standfirst, captions and alt text are excluded. Within 2,000-2,500.
- 14 charts are embedded, and the article order matches file numbering 01-14.
- Every chart has alt text and a caption.
- "Sofascore" never appears in article text, headings, captions or standfirst. No "StatsDex" or "HackrLife Media LLC".
- All 18 images carry the credit "Dev Das · BarcaFutbol · @HackrLife". All carry "Data: Sofascore" bottom-left, small and dark grey. None has Sofascore in a title, subtitle or legend.
- Thread: 5 posts at 292, 285, 260, 293 and 342 characters (Python len). No "!", one emoji (🧵), no we/us/our. Hashtags only in the last post (3). No "Data: Sofascore" line. Every number appears in the draft.

## Step 1: diff of the fresh pull against raw/

Confirmed identical:
- **Identity:** id, date, kickoff 1796760000 (8 Dec 20:00 UTC), teams, UCL 26/27 season 96518, round 6, Spotify Camp Nou, Flick v Maresca, lineupsConfirmed false.
- **Standings:**
  - UCL pre-game positions match: Barça 4th on 12, City 8th on 10.
  - LaLiga: Barça 1st on 45 from 16, 62-18; Real Madrid 37.
  - Premier League: City 2nd on 27 from 14, 27-17; Arsenal 31.
- **Last 10:**
  - Barça: 8W 0D 2L, 32-14, eight straight wins.
  - City: 3W 4D 3L, 15-16, with one win and four draws in the last five. The EFL Cup tie with Brighton was 2-2 and won 4-3 on penalties.
  - Every score in chart 02 matches.
- **H2H:** the same 8 meetings and scores. Team duel 6-1-1; manager duel Maresca 1-0.
- **Season stats:**
  - City: 61% possession (rank 2), accurate passes rank 1, goals 27 (rank 1), xG 26.399, sprints 104.07 a game (rank 18), shots against 147, defensive contributions rank 20.
  - City goal distribution: conceded 4/4/2/3/1/3, scored 1/5/5/8/3/5.
  - Barça: sprints 141.375 (rank 1), shots against 116, defensive contributions rank 20.
  - Barça goal distribution: scored 8/10/9/9/13/13, conceded 5/3/1/2/1/6.
- **Squad injury lists:** identical for both clubs. Bardghji is still out with a cruciate ligament injury; City have none.
- **Away missingPlayers:** still empty.

Differences (updates since the first pull; both need a change in the draft):
- **D1, referee:** raw meta.json had `referee: null`. The fresh pull has **Clement Turpin**.
- **D2, Marc Bernal:** raw lineups.json had type **missing** (Physical Discomfort, end 2026-12-11). The fresh pull has type **doubtful** (end 2026-12-12). The squad-level injury record still says "out", with the same update timestamp.

Not re-pulled, outside the requested sections:
- The UCL full table (tournament 7). Only positions and points were cross-checked, through pregameForm.
- nextMatches: Málaga, Zaragoza, Chelsea and Bradford were checked against raw only.
- Player season stats were checked against raw only.

## Errors (open)

### Data updates
1. **draft.md L152, "Predicted XIs" section:** "the referee had not been named when this was written." The referee is now named (Clement Turpin). Fix: name him, or reword with a timestamp. The `src` comment on L152 should also be updated.
2. **draft.md L104 and L106, team news:** Bernal is listed among the absentees ("Marc Bernal with physical discomfort"), and L106 says the injury list "has not caught up with" his return to training. The match injury list now has him as **doubtful**, not missing. Fix: move Bernal to doubtful with Christensen, and adjust the beIN sentence.

### Analysis
3. **Title, H1 (L2/L11), standfirst and custom_excerpt (L3/L4/L13):**
   - The title says "Haaland is missing big chances" and the standfirst says "still waiting on Haaland's big chances to go in."
   - The body shows the opposite on output: 5 UCL goals from 3.33 xG, 12 PL goals from 9.8 xG. The body's own reading (L93) is that "the volume covers the misses."
   - The headline overstates a 4-game sample and contradicts the body.
   - Fix: reframe to the volume, for example "Haaland is getting into the box more and missing more big chances". Or drop "still waiting... to go in".
4. **H2 L25, "Tuesday Decides Who Skips The Play-off":**
   - This is round 6 of 8, so two league-phase rounds remain after Tuesday and nothing is decided.
   - The body itself only says a defeat "could" drop City into the play-off places.
   - Fix: for example "Fourth Against Eighth: A Six-Pointer On The Top-Eight Line".
5. **L169, "Six goals conceded after the 75th minute in LaLiga is a pattern":**
   - This is 6 goals across 16 games, presented as a pattern without a caveat.
   - Fix: "six of 18 conceded after the 75th minute, a third of the total from 16 games" and drop "is a pattern". Or add a small-sample caveat.
6. **L93, "I would not bet on the misses continuing":** betting language, against the no-betting rule. Fix: "I would not expect the misses to continue."
7. **L72, "Enzo Fernández pushed up level with Haaland", and the chart 06 subtitle "Enzo Fernández pushed up beside Haaland":**
   - In the data, Enzo's averageX is 66.5 and Haaland's is 56.9, so Enzo was clearly ahead. The chart shows this, and the chart 06 alt text correctly says "ahead of Haaland".
   - Fix the prose and the subtitle: "pushed up ahead of Haaland".

### Visuals
8. **Chart 03, subtitle "Barça shoot and sprint more; City keep the ball and run less":**
   - The same chart shows Barça with more possession (68.6 v 61.0) and higher pass accuracy (90.8 v 87.8).
   - "City keep the ball" reads as a contrast with Barça, and that is false on this chart.
   - Fix: for example "Both keep the ball; Barça shoot and sprint far more".
9. **Chart 10, alt text (draft L112), "Rodri on final-third passes, recoveries and pass accuracy":** the darkest pass-accuracy cell is **Cubarsí** (95.4 v Rodri 94.9). Fix: move pass accuracy to Cubarsí in the alt text.
10. **Chart 12 (charts/ and charts-x/), footnote "only aerial win % is the same measure on both sides":**
    - "Aerials won p90" is also shown for both players (2.0 v 1.8).
    - Each panel also mixes scales: the % row is drawn on 0-100 while the other rows are scaled to the panel maximum, so the 80% bar is longer than shorter-unit rows for no reason.
    - Draft L134 repeats "with one shared measure".
    - Fix: change the footnote and prose to "two shared measures" (aerials won per 90 and aerial win %), and state that % rows use a 0-100 scale. Or draw the % row in a separate style.
11. **Chart 07 shot map:** the legend box sits on top of the pitch, over the halfway line and the centre-circle arc. Fix: move the legend below the pitch or into empty space at the bottom margin.
12. **Chart 14 (article version):** the "Joan García" and "Donnarumma" labels run across the goal line and penalty-box edge, and "Donnarumma" touches the right touchline. The charts-x version is fine. Fix: nudge the GK labels inward or below the marker.

### House rules and prose
13. **Chart introductions are teasers before the point, not evidence after a point:**
    - Chart 05 is introduced by "What has City's recent football actually looked like?" (L65).
    - Chart 07 is introduced by "So where do City's chances come from? Two players, mostly." (L81).
    - Chart 10 is introduced by "So who is left?" (L110).
    - In each case the actual point comes after the image.
    - Fix: put the claim first, for example "City have not dominated their last three league games" before chart 05. Then the chart follows as evidence.
14. **L134, "So here is each man's own Champions League profile, side by side, with one shared measure.":** this walks the reader into chart 12. Fix: cut it, and lead with the point, "The one measure they share is the worrying one," followed by the chart.
15. **L108, grammar: "City's shows nobody missing."** The noun is missing. Fix: "City's injury list shows nobody missing."
16. **thread.md Post 4, "Barça's survivors, LaLiga per 90:":** most of the figures that follow are not per 90 (21 goals in 1,117 minutes, 15.4 xG, 8 goals, 6 assists, 94.9 per cent). Fix: "Barça's survivors, LaLiga 26/27:".
17. **thread.md Post 1, "City on 10, level with Sporting and Dortmund just below the top-eight line":** this reads as if City are below the line, but they are 8th, inside it. Fix: "City on 10, eighth, above Sporting and Dortmund on goal difference."

## To confirm (not counted as errors)
- **Title, H1, slug and meta use "Barca"; body, headings and charts use "Barça".** Fine if the unaccented form is deliberate for SEO; otherwise make them consistent.
- **Chart 10 subtitle, "this is the spine that is left":** two of the five are wingers (Raphinha, Gordon). Consider "this is who is left".

## Unverifiable items
- **All external sourcing is SNIPPET-only:** sweep.md says no page was fetched. This covers:
  - the Sports Mole predicted XIs (charts 14 and x-14, and L157-159);
  - the ClaroSports, FútbolFantasy/SPORT and tips.gg line-ups;
  - the beIN Maresca quote in quotation marks (L19), which may be paraphrased;
  - the Goal reports on Pedri's and Lamine's diagnoses, the Flick and Koundé comments, the Bernal training report, and the Kovačić and Nunes doubts;
  - the ESPN man-to-man point, the City website preview, and the Guardian/AOL Rodri piece.

  None is verifiable from the data. Checker A or the editor should confirm the quotes on the pages.
- **L130, "Maresca leads Flick 1-0, from his Chelsea days":** the 1-0 is in the data (managerDuel); "from his Chelsea days" is not.
- **L54 and L169 comparisons:** per-game sprint and shots-faced figures are compared across LaLiga and the Premier League. This is stated in the caption and subtitle, but tracking methods may differ by league. Acceptable as disclosed.
- **The UCL full table (chart 01, positions 1-12):** not re-pulled. Only Barça's and City's positions and points were re-confirmed.

OPEN ERRORS: 17
