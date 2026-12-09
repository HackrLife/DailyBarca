# MATCH THREAD - FC Barcelona 2-1 Manchester City (Champions League, 8 Dec 2026)

Draft for @BarcaFutbolLive. Not posted; not in Typefully (the orchestrator handles that). Character counts computed in code (Python len). Charts in review/charts-x/ (3600x2025, 300 dpi).

## Post 1/7 · 306 chars · image: charts-x/x-20-score-card.png

Barcelona 2-1 Manchester City 🧵

Haaland headed City level at 73'. By the match clock, Raphinha scored the winner 4 minutes 58 seconds later.

The goal came at the end of City's longest spell on top in the second half: every momentum reading from 73' to 78' was City's. Barça scored while City were on top.

## Post 2/7 · 283 chars · image: charts-x/x-04-xg-race.png

How it was won:

→ xG 1.34 v 0.82
→ Shots 16 v 8, on target 6 v 6
→ Big chances 4 v 3
→ Possession 58%
→ First half xG 0.79 v 0.13
→ Second half xG 0.55 v 0.69

Barça built the lead before the break. City edged the second half on xG and won 8 of the 10 aerial duels across the match.

## Post 3/7 · 331 chars · image: charts-x/x-12-shot-map.png

The goals:

→ 34' Fermín López, header, no assist, xG 0.28
→ 73' Haaland, header from a set piece, no assist, xG 0.25
→ 78' Raphinha (Olmo), left foot, xG 0.27

The winner took six actions: Rodri found Adeyemi on the right, Adeyemi and Raphinha exchanged passes on the touchline, Adeyemi came inside to Olmo, Olmo slid Raphinha in.

## Post 4/7 · 337 chars · image: charts-x/x-02-momentum.png

The minutes that settled it.

→ 66': Maresca's triple change (Semenyo, Lewis, Cherki)
→ From 66': City 4 shots, 0.39 xG
→ From 66': Barça 2 shots, both Raphinha's, 0.36 xG
→ 73'-78': six momentum readings, six City

Barça did not get one positive momentum reading between 73' and the winner. One clean move ≠ control, and one was enough.

## Post 5/7 · 294 chars · image: no image

The players:

→ Raphinha: 90 min, 7 shots, 0.55 xG, the winner, 8.0 (the match's top rating)
→ Olmo: the assist, 0.43 xA, 2 big chances created
→ Adeyemi: 8 progressive carries, 5 of 10 dribbles, 7.5
→ Joan García: 5 saves, 0.49 goals prevented, 7.4
→ Haaland: 2 shots, 2 on target, 1 goal, 7.5

## Post 6/7 · 354 chars · image: no image

What the 2-1 hides:

→ Six shots on target each, despite Barça's 16 shots to 8
→ City won 8 of 10 aerial duels, and their goal was a set-piece header
→ City are credited with hitting the woodwork twice (Enzo Fernández, Khusanov)
→ Joan García's 0.49 goals prevented against Donnarumma's -0.23

Barça won the first half clearly. The second half was close.

## Post 7/7 · 281 chars · image: no image

Next: Málaga v Barça, LaLiga, Saturday 12 Dec.

Lamine Yamal, Pedri and Frenkie de Jong were all listed as missing here. Flick won this with Olmo beside Rodri and Fermín, Adeyemi on the right, Gordon on the left until 70' and Raphinha through the middle.

#FCBarcelona #UCL #LaLiga

---

Trace (every number recomputed from raw/ in review/checka/thread_check.py; event 16938782, https://www.sofascore.com/football/match/fc-barcelona-manchester-city/rsrgb#id:16938782):
- Post 1: 'while City were on top' = momentum 73'-78' all City. 4 min 58 s = shotmap timeSeconds Raphinha goal 4651 - Haaland goal 4353 = 298 s. 'Longest spell on top in the second half' = longest run of consecutive negative momentum.graphPoints after 45.5: 73-78 (6 readings); next longest 88-90.5 (4).
- Post 2: statistics ALL/1ST/2ND expectedGoals, totalShotsOnGoal, shotsOnGoal, bigChanceCreated, ballPossession; aerialDuelsPercentage away 8/10.
- Post 3: incidents goals + footballPassingNetworkAction (6 actions for 78'); xG from shotmap.
- Post 4: from 66' = shotmap shots with time >= 66: City 4 (Cherki 67', Haaland 73', Cherki 88', Khusanov 90+2') sum xG 0.393; Barça 2 (Raphinha 68', 78') sum 0.362. Momentum 73-78 all negative.
- Post 5: lineups statistics (minutesPlayed, totalShots, expectedGoals, rating, goalAssist, expectedAssists, bigChanceCreated, progressiveBallCarriesCount, wonContest/totalContest, saves, goalsPrevented, onTargetScoringAttempt); bestPlayers leaderboard top = Raphinha 8.0. No official award claimed.
- Post 6: statistics hitWoodwork away 2; per-player hitWoodwork = Enzo Fernández 1, Khusanov 1; goalsPrevented 0.4879 / -0.228.
- Post 7: team nextMatches[0] = 16462535 Málaga CF v FC Barcelona, LaLiga R16, 2026-12-12T17:30Z (Saturday); lineups missingPlayers type 'missing' for Lamine Yamal, Pedri, Frenkie de Jong.

Rules: 7 posts, all <= 500 chars; 1 emoji (🧵 on the opener); no '!'; no we/us/our; 3 hashtags, last post only; no 'Data:' line in posts; no score prediction or betting.

Round 2 (independent check, 8 Dec): five wording fixes applied (post 1 'while City were on top'; post 2 'across the match'; post 3 'Rodri found Adeyemi'; post 4 momentum stated as the measure, header 'The minutes that settled it.' (orchestrator's final); post 7 forecast removed, Gordon added).
