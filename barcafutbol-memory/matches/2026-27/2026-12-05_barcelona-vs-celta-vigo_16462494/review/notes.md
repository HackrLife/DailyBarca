# Notes: Barcelona 4-1 Celta Vigo (LaLiga 26/27, round 15, 5 Dec 2026, event 16462494)

- **custom_excerpt** (187 chars, = standfirst): Lamine out, Pedri and Raphinha on the bench, Manchester City on Tuesday. Flick's second string made the chances and a 2-0 lead; Raphinha needed 34 minutes and 17 touches to finish the job
- **meta_title** (57 chars): Barça vs Celta: rotated XI built it, Raphinha finished it
- **meta_description** (162 chars): Barcelona 4-1 Celta Vigo match review: how Flick's rotated XI built a 2-0 and 3.33 xG without Pedri, Raphinha or Lamine, and how Raphinha's 34 minutes settled it.
- **slug:** barcelona-4-1-celta-vigo-match-review
- **tags:** "Match review", "LaLiga", "Barca vs Celta Vigo", "Raphinha", "Karim Adeyemi", "Anthony Gordon", "Gavi", "Rodri", "Hansi Flick"
- **feature image (lead):** charts/22-score-card.png (score card; placed last in the body by design, see structure.md)
- **chart count:** 22 in charts/, 4 X renders in charts-x/ (x-22 score card, x-03 xG race, x-17 shot map, x-10 bench impact)
- **quotes:** none. Press hosts (socblaugrana.com, beloud.com) fail DNS in this session, so no quote could be checked on its page; all sweep quotes stay SNIPPET and none is used.
- **Ghost / Typefully:** not touched (Dev's instruction for this run). No git commit.

## Data used with care
- VAR 4': raw incidents carry `varDecision`, incidentClass `penaltyAwarded`, `confirmed: false`, player Adeyemi. No shot in the shotmap has a penalty situation. The piece says only that the decision was not confirmed and no penalty kick was taken.
- Gavi's goal: one action in footballPassingNetworkAction, no assist, situation `regular`, ~22 m. Núñez is charged `errorLeadToAGoal: 1` and the only goal in his 45 minutes was this one; the piece states exactly that. Javi Galán's error-to-goal (second half) cannot be pinned to a specific goal, so it is not used.
- Raphinha 81': Adeyemi's shot (eventType miss, isAssist true) is the assist; Radu's gkCoordinates.x = 79 at that moment (about 22 m off his line).
- Big chances: like-for-like only (match `bigChanceCreated` "Big chances" v season `bigChances` per match; against v `bigChancesAgainst`).
- Season averages include this match (seasonStatistics matches = 16; standings updated after the match).
- Celta xG: official team value 1.03; individual shot values sum to 1.04 by rounding (noted on chart 03).
- Goal-mouth height on goal cards assumes the crossbar at z = 40 units (the data's low/high split falls between z 19.6 and 21.5); position is approximate, the location label in the data is authoritative.

## Not used
- Per-player heatmaps / pass maps (playerDetails unreadable): not drawn; average positions labelled as average positions.
- Attendance (null), press milestone numbers (Raphinha 100 goals, Gavi's first goal since April 2025), "five changes" (no previous line-up in raw), Lamine's return date, all press quotes.
