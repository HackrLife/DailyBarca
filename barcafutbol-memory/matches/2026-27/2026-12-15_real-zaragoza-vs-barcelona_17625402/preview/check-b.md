# Check B (analysis and visuals): Real Zaragoza v FC Barcelona preview

Checker B, independent of the writer and Checker A. Checked: draft.md, real-zaragoza-vs-barcelona-match-preview.md/.html, thread.md, notes.md, chart-data/*.json, all 14 charts/*.png and 4 charts-x/*.png (each opened), against raw/ and sweep.md. The article was not edited and nothing was committed.

## 1. Re-pull (zen-studio/sofascore-scraper, cap $1.00 per run; log in checks/checker-b/runs.md)

| Run | runId | datasetId | Input |
|---|---|---|---|
| B1 | GOJMwW1GVKCIHT5bA | adUahs8cwArPYlHwO | matchIds [17625402], maxItems 1, matchSections [details, headToHead, managers, lineups] |
| B2 | buabp9OLtQuOaElpG | QxtEuPGWfxEdBAfzn | teamIds [2815, 2817], teamSections [standings, seasonStatistics] |

Saved: checks/checker-b/repull-match-17625402.json and checks/checker-b/repull-teams-2815-2817.json. These are hand transcriptions of the fields used in the diff.

**Diff against the scraper's raw files: no differences.**
- **Identity:** the IDs (event 17625402, Zaragoza 2815 at home v Barça 2817 away), Copa del Rey 26/27 Round of 32 (round 6), kick-off 2026-12-15T20:00Z and status notstarted all match raw/meta.json.
- **Managers:** Ibai Gómez (805297) and Hans-Dieter Flick (793676). Same. The manager duel is still null.
- **Referee:** still null. Nobody has been appointed yet.
- **Venue:** still null in the match record. Zaragoza's team record still says La Romareda (33,608).
- **Line-ups:** none published yet. confirmed is false and both players[] lists are empty. Zaragoza missingPlayers is []. Barça missingPlayers lists the same 7 players with the same descriptions and return dates: Christensen 31 Dec, Pedri 20 Dec, Bardghji 28 Feb, and De Jong, Abdelkarim, Lamine Yamal and Espart 10 Jan.
- **Head to head:** teamDuel is Zaragoza 0, draws 0, Barça 10. Same.
- **Standings:** Barça are 1st with 17 played, 16-0-1, 68-18, 48 points (xG 56.26, xGA 17.76). Real Madrid are 2nd on 40. Zaragoza are 1st in Group 2 with 16 played, 11-4-1, 31-13, 37 points, with Cartagena on 31 and Alcorcón on 29. The updatedAtTimestamps (1797197248 and 1797198834) are the same as in raw, so the tables have not been updated since.
- **Season statistics:** every figure used in the article is identical. That covers Zaragoza's possession (62.57), shots (127), shots on target (49), key passes (87), clean sheets (10), goals (31-13), xG 14.7701, all ranks out of 40, and the goal distributions in 15-minute blocks (overall, home and away). For Barça it covers possession (69.29), 68-18, the ranks out of 20 and the goal distributions. pregameForm is the same for both sides.
- **Not re-read:** the 87-item headToHeadMatches list. The figures that depend on it (86 meetings, 54-19-13, the Copa ties) rest on the scraper's file alone.

## 2. Items checked

- **Analysis:** every number in the body was checked against its trace comment. A sample was recomputed from raw: Jardí, Sans, Díez, Gavi, Cancelo, Martín, Jesus, Olmo and Gordon per 90; the goal-timing sums; the 37-9 and 24-3 form figures and both clean-sheet counts; 22 of 31 goals; Westerveld; Diego González; Herrera as captain against Águilas; the last-ten head-to-head; the 2006/07 aggregate and away goals; and the 32-player squad list with 7 out.
- **Like-for-like comparisons:** the duels section carries the cross-league caveat in the prose and in every duel subtitle. Charts 08 and 13 also say third-tier per 90 is not LaLiga per 90.
- **Comparison sets:** the pizza names its set (ten Zaragoza outfield players with 300+ minutes) in the subtitle, the note and the prose. The ranks chart names its set (40 teams in both groups).
- **Score predictions and betting:** the article has no score prediction and no betting content.
- **Charts:** all 18 PNGs were opened.
  - Credit line "Dev Das · BarcaFutbol · @HackrLife" is on every chart, with no LLC, StatsDex or logo.
  - "Data: Sofascore" sits bottom left on every chart in RGB (58,58,58), which is #3a3a3a, on the #0d1117 background. Sofascore appears in no title, subtitle or legend.
  - Every X version is 3600x2025.
  - Nothing is clipped or overlapping.
- **Pitch sides (chart 06):** the source lineup order (Sangalli listed first, Escudero last) is consistent with Sangalli plotting right and Escudero left, and Jardí plots on the right in both games.
- **Ranks direction (chart 03):** "rank 1 = most" agrees with Barça's own ranks. Barça are 20th of 20 for interceptions and defensive contributions, and their numbers there are the lowest in LaLiga.
- **Naming Sofascore:** 0 mentions in the .md and the .html, and none in the alt text or captions.
- **Phrases that narrate a chart:** none of "the chart shows", "this chart" or "shows".
- **Length:** 2,131 words in the HTML count, inside the 2,000 to 2,500 target. The piece has 14 charts and 14 figures in the HTML.
- **Required preview sections:** all are present (stakes, how the opponent plays, dangerous players, Barça form and team news, head to head, key battles, predicted line-ups by outlet, what Barça must do).
- **Direct quotes:** none. All press material is attributed paraphrase with links.
- **Thread:** 5 posts at 313, 317, 310, 322 and 284 characters, matching the counts in the file. It has no we, us or our, no exclamation marks, one emoji (🧵), and 3 hashtags on the last post only.

## 3. ERRORS

**E1. Khelnow's Barça XI is incomplete.**
- **Where:** "The Predicted Line-ups" section, the Khelnow paragraph.
- **Problem:** "predicts a Barça side of Livaković; Koundé, Cubarsí, Martín and Balde; Gavi, López and Olmo" names only 8 players. sweep.md #15 says the front three were not visible in the snippet. As written it reads as a complete XI.
- **Fix:** add "(the front three were not visible)", or present only the eight names explicitly as a partial line-up. "López" is also ambiguous; write Fermín López if that is what the snippet means.

**E2. Gabriel Jesus claim goes beyond the data.**
- **Where:** "Barça: Ten Wins, Seven Absentees, A Copa XI", in the sentence "...but it is the best finishing rate in the squad".
- **Problem 1:** only 11 Barça players were pulled. Raphinha, Fermín, Koundé, Cubarsí, Adeyemi and others have no stats in raw, so "in the squad" cannot be supported.
- **Problem 2:** goals per 90 is not a "finishing rate". His 5 goals come from 2.75 xG, which is a separate point.
- **Fix:** "...the highest goals-per-90 of the eleven rotation candidates pulled for this preview".

**E3. Consecutive charts are introduced the same way.**
- **Where:** the "Three Duels" section, charts 14, 13 and 12.
- **Problem:** each chart is introduced by a bold "**X against Y.**" lead-in followed by a predicted-XI sentence. Charts 13 and 12 are consecutive and near-identical: "Gavi is in both predicted XIs below..." and then "Martín is in both predicted back fours." This breaks the rule against introducing two consecutive charts the same way.
- **Fix:** rewrite the lead-in to chart 12 (or 13) with a different construction, for example open on Sans's 2-of-10 aerial record, and drop the repeated "in both predicted..." formula.

**E4. A sentence walks the reader through a chart.**
- **Where:** "A Single Leg..." section, right after chart 02: "Read the two goal columns together."
- **Problem:** it tells the reader how to read the chart's columns, which Dev's rules forbid.
- **Fix:** delete the sentence and state the figures directly. For example: "Barça are 37-9 across their last ten, all won; Zaragoza are 24-3..."

**E5. The thread states the venue as fact.**
- **Where:** thread.md, post 5: "Ibercaja Estadio, Tuesday, 20:00 UTC."
- **Problem:** the match record's venue is null, and the scrape log says "Do not state the venue as fact". The venue comes only from press snippets. The article attributes it to EnjoyZaragoza; the thread does not.
- **Fix:** use "In Zaragoza, Tuesday, 21:00 in Spain (20:00 UTC)." or attribute it ("at the temporary Ibercaja Estadio, per local reports"). Recount the characters afterwards.

## 4. WARNINGS

**Analysis and framing**

- **W1. Goal-timing framing leaves out Barça's early concessions.** Barça concede 5 of their 18 league goals in minutes 1-15 and 6 of 18 in minutes 76-90, so the two blocks are nearly equal.
  - "our own weak spot is at the same end as Zaragoza's strength" and "Barça are the opposite at the start" mention only Barça's 9 goals scored in that block.
  - The prescription "take the ball off them early" ignores the 5 conceded.
  - teamStreaks in raw also show Zaragoza first to score in 6 of their last 7 and leading at half-time in 6 of 7. That cuts against "score late / make them defend early". The writer left these streaks out because their scope is unclear.
  - Suggest one clause acknowledging Barça's 5 conceded in the first 15.
- **W2. Cross-league comparisons without the league caveat.**
  - "Barça average 69.3 per cent possession in LaLiga... Something has to give." sets a third-tier possession share against a LaLiga one.
  - The form section's 37-9 v 24-3 juxtaposition and the goal-timing "12 of 31 / 6 of 18" pairing also compare across leagues.
  - None of these are per-90 figures, but a short "in their own leagues" clause would keep the piece consistent with its own duel caveat.
- **W3. The Rubén Díez inference is not shown by the data.** "He loses the ball 14.0 times per 90... press Díez when he receives and he gives it away" and "every one of those near halfway is a counter" go further than the numbers.
  - Possession lost includes failed crosses (he has tried 57 and completed 17) and failed key-pass attempts.
  - The data has no location for these losses and no information on whether they came under pressure. The figures are also third tier.
  - Soften to "he gives the ball away often, 14 times per 90, many of them crosses that do not arrive".

**Wording and headings**

- **W4. Heading "A Single Leg, Away, Against A Team That Does Not Lose".** Zaragoza lost on the opening day, as the article itself says two paragraphs later. Consider "...That Has Not Lost Since August".
- **W5. Heading "What Barça Have To Do In Zaragoza".** It is close to a stock label. Consider tying it to the thesis, for example "What Barça Have To Do: Settle It Before The 75th Minute".
- **W6. The standfirst is ambiguous.** "Ten straight wins against a side unbeaten in 17" can be read as ten straight wins against Zaragoza, which is also true (the last ten meetings). Consider "Barça have won ten in a row; Zaragoza are unbeaten in 17."

**Charts**

- **W7. Chart 14 subtitle.** "Six goals and five assists from the right flank" overstates: 2 of the 6 goals are penalties, and the data has no flank location for goals. Consider "Six goals (two penalties) and five assists; he plays on the right".
- **W8. Chart 06 title.** "With and without the ball" is loose, because 46 per cent at Castilla is not "without". Consider "More and less of the ball".

**Sources and squad**

- **W9. Khelnow is a betting and preview outlet.** Its snippet carries a 1-5 score prediction (sweep #15). The article only cites its XI, but linking a betting-oriented page may conflict with the no-betting policy. Dev to decide.
- **W10. ClaroSports positions are the sweep's assignment, not the outlet's** (sweep #14: "positions mine, unconfirmed"). The article presents the defence, midfield and attack split as ClaroSports' prediction. Consider listing the names without the semicolon line structure, or noting that the order is as listed.
- **W11. "Everyone else on the 32-man list is available" is inferred** from the absence of injury flags. Cubarsí's Golden Boy trip (sweep #46) is unresolved. Consider "no one else is listed as injured".
- **W12. House style asks for em-dashes "heavily"; the piece uses none.** This may be intentional under Dev's anti-AI rules, so it is noted only.

## 5. Could not be verified

- The venue (Ibercaja Estadio), the competition format, Herrera's and Ibai Gómez's paraphrases, the Barrachina and Tachi injuries, and both predicted XIs. Every sweep item is a snippet and no page was opened, so each linked paraphrase needs checking on the page before publication.
- The referee: not appointed (null at the re-pull).
- Whether Zaragoza have injuries: the data's empty list may reflect thin coverage.
- Whether the average-position x axis maps to 105 m. The "ten metres or more deeper" figure assumes 1 unit = 1.05 m.
- Positions for the squad-list players without minutes in chart 10 (Raphinha is listed as M).
- headToHeadMatches was not re-pulled. The 86 / 54-19-13 totals and the Copa ties rest on the original scraper file, which I checked.

OPEN ERRORS: 5
