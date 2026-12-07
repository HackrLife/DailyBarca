# CHECK B, ROUND 3

Scope: the three changed lines, a character recount for thread post 1, the rhythm of the chart introductions around L81, and a final spelling and grammar pass on the whole draft. No numbers or charts changed, so the visuals were not re-opened.

**Changed lines, confirmed**
- **draft.md L81:** "Across those three games, two players carried most of City's threat." Correct: the scope is stated, and 59.5% of City's xG over those three games supports "most". Round-2 error 1 is closed.
- **thread.md post 1:** now ends "Barça have to win the first half hour." It matches the draft and no longer states the result as fact. Round-2 error 2 is closed.
- **draft.md L104:** "The latest injury list for the match has Lamine Yamal, Pedri and João Cancelo out..." Correct. The data matches raw/fresh-match-lineups.json, with Christensen and Bernal doubtful.

**Thread recount (Python len)**
Post 1 now has **291** characters, under 500, with no "!", one emoji, no we/us and no hashtags. Posts 2-5 are unchanged at 285, 262, 292 and 342.

**Chart intro rhythm around L81**
The sequence still varies:
- Chart 06 (L72) is introduced by a tactical description.
- Chart 07 (L81) is introduced by a scoped claim.
- Chart 08 (L88) is introduced by the claim "something odd sits inside the goals".

No two consecutive intros work the same way, and none walks the reader through a chart. "Those three games" opens a new section, but it refers back clearly to the Arsenal, Leeds and Brentford discussion just before it (L65-L70), and L86 names the games again. Acceptable.

**Spelling and grammar pass (whole draft, comments stripped)**
- No doubled words; the only hits were the legitimate "Champions League league-phase".
- No stray spaces before punctuation and no doubled punctuation.
- Accents are consistent (Barça, Cubarsí, Fermín López, Enzo Fernández, Guéhi, Kovačić, Koundé, Málaga, Jérémy Doku).
- The "Barca" tag is intentional.
- Optional style note: L165 "the most sprinting team in Spain" reads awkwardly; "the team that sprints most in Spain" is smoother. It is not an error.

## Open errors (round 3)
1. **thread.md, Post 1 header:** it still reads "284 chars", but the post now has 291 characters. Fix: change the header to "291 chars".

OPEN ERRORS: 1

---

# CHECK B, ROUND 2 (analysis and visuals): FC Barcelona v Manchester City, UCL 26/27 R6, event 16938782

Re-run of steps 2-4 in full on the current draft.md, thread.md and all 18 PNGs (14 in charts/, 4 in charts-x/, each opened). Fixes log read: preview/fixes-r1.md. No new pull: the facts that changed (referee Turpin, Bernal doubtful) were pulled about an hour earlier, and kick-off is still more than a day away. The next pull should happen just before publishing. Draft, charts and git untouched.

## What was checked (round 2)

| Step | Scope | Count |
|---|---|---|
| 2 Analysis | Every numeric claim re-traced, including the new ones: Semenyo started only at Brentford (16363689 sub, absent from the 16363664 lineup, started 16363700); Anderson off injured 75' v Leeds and 90' at Brentford; 6 of 18 = a third; City 8 scored 46-60 and 5 scored 76-90; referee Turpin in raw/fresh-match-meta-referee.json; Bernal doubtful in raw/fresh-match-lineups.json. New headline, standfirst and thesis checked against chart 04 and the goal distributions | about 80 claims; 1 open error |
| 3 Visuals | 18 images: sides of the pitch, who is where, highlights, scales, labels, competition and season subtitles, clipping, credit and source lines | 18 images; 0 open errors |
| 4 House rules and prose | Sofascore naming, 14 chart intros, 7 H2s, spelling and grammar, thread rules (in code), word count | 14 intros, 7 headings, 5 posts; 1 open error |

Mechanical results (in code):
- **Body length:** 2,094 words without H2s and 2,166 with them, inside 2,000-2,500.
- **Charts:** 14, in article order 01-14.
- **House terms:** "Sofascore", "StatsDex" and "HackrLife Media" never appear in article text. Neither do "the chart"/"this chart", "!" or betting words ("bet", "odds").
- **Thread:** 5 posts of 284, 285, 262, 292 and 342 characters (Python len). No "!", one emoji, no we/us/our. Hashtags only in post 5 (3). No "Data: Sofascore".

Round-1 errors now resolved (17 of 17):
- **1-2 (team news):** the referee is named (L152) and Bernal is listed as doubtful (L104, L106).
- **3 (headline and standfirst):** both are rebuilt on City's form and first-half-hour concessions, and both are supported: 1 win in 5; 8 of 17 conceded in minutes 1-30.
- **4-7 (analysis):**
  - The H2 is now "A Six-Pointer On The Top-Eight Line", and L27 says round 6 of 8 decides nothing on its own.
  - L169 calls 16 games a small sample.
  - "bet" is removed.
  - L72 and the chart 06 subtitle now say Enzo was "ahead of Haaland".
- **8-12 (charts):**
  - Chart 03 subtitle now reads "Both keep the ball".
  - Chart 10 alt text gives pass accuracy to Cubarsí.
  - Chart 12 and x-12 are redrawn: aerials won p90 appears on both sides, the win rates are text, and the footnote names two shared measures.
  - Chart 07 legend now sits below the pitch.
  - On chart 14 the GK labels are off the goal lines. They still cross the penalty-box line, but stay readable.
- **13-14 (chart introductions):**
  - Charts 05 and 10 now follow a stated point (L65, L110).
  - L134 no longer walks the reader into chart 12.
- **15 (grammar):** L108 fixed.
- **16-17 (thread):** post 4 is relabelled "LaLiga 26/27"; post 1 has City eighth, above Sporting and Dortmund on goal difference.
- **To confirm (round 1):** "Barca" is now "Barça" in the title and H1 (the tag keeps "Barca", which is fine). The chart 10 subtitle now reads "this is who is left".

## Open errors (round 2)

1. **draft.md L81 (intro to chart 07), "Stop two players and most of City's threat goes with them."**
   - This rests on three league games: Haaland and Enzo had 59.5% of shot xG across Arsenal, Leeds and Brentford.
   - It is stated as a general truth with no sample caveat, which is the "3 games as a pattern" case.
   - Fix: scope it, for example "Across those three games, two players carried most of City's threat."
2. **thread.md Post 1, "The first half hour decides it."**
   - This states the outcome as fact, a near-prediction that is stronger than the draft.
   - The draft only says Barça "has to win the first half hour". City's first-half-hour concessions are 8 goals in 14 league games, and Barça concede 6 of 18 after the 75th minute, which the draft itself stresses.
   - Fix: match the draft, for example "Barça have to win the first half hour."

## Notes (not errors)
- **L72, before chart 06:** the line describes the average positions in words (Anderson and Kovačić deep, wide men, Enzo ahead of Haaland). It reads as tactical description, not "the chart shows", so it is acceptable. If an editor wants it trimmed, keep the point ("The shape is stable... Enzo Fernández pushed up ahead of Haaland") and cut the inventory.
- **Chart intros:** no two consecutive intros work the same way. In order:
  1. imperative ("Start with the table")
  2. "But form..." claim
  3. contrast ("It is legs")
  4. "The number I trust more"
  5. stat-led verdict
  6. tactical description
  7. claim
  8. "something odd" claim
  9. "splits by role" claim
  10. "Five players carry" claim
  11. "with an asterisk"
  12. "aerial duels... the worrying part"
  13. "the closest thing to like-for-like"
  14. "These are predictions."
- **Visual checks:**
  - Credit line and a small, low-contrast "Data: Sofascore" are on all 18 images. Charts 14 and x-14 add "· Predicted XI: Sports Mole" on the source line, which is fine.
  - No Sofascore name in any title, subtitle or legend.
  - Pitch sides are correct on charts 06, 14 and x-14 (City attacking upward in 06; Barça left-to-right in 14).
- **Unverifiable items from round 1 still stand:** all external sources (Sports Mole XIs, the beIN Maresca quote, Goal, ESPN and the rest) are search snippets only.

OPEN ERRORS (round 2, superseded): 2

---

# ROUND 1 (kept for the record)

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

OPEN ERRORS (round 1, superseded): 17

---

Round 2 status (superseded): 2 open errors

---

Current status (round 3): OPEN ERRORS: 1

## Round 3 closure (orchestrator)
Thread post 1 header corrected to "291 chars"; optional style change applied at L165. OPEN ERRORS: 0
