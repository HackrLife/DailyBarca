<!--
TRACE CONVENTIONS (hidden; every raw file is a get-dataset-items response, item = items[0])
ST[P].KEY.h|a        = raw/statistics.json:items[0].statistics[period=P].groups[].statisticsItems[key=KEY].homeValue|awayValue (homeTotal|awayTotal where noted)
LU.h|a.NAME.STAT     = raw/lineups.json:items[0].lineups.<home|away>.players[player.name=NAME].statistics.STAT
LU.h.missing.NAME    = raw/lineups.json:items[0].lineups.home.missingPlayers[player.name=NAME].type
SM[NAME,MIN].FIELD   = raw/shotmap.json:items[0].shotmap[player.name=NAME,time=MIN].FIELD
INC.goal[MIN]        = raw/incidents.json:items[0].incidents[incidentType=goal,time=MIN] (player, assist1, footballPassingNetworkAction)
INC.sub[MIN]         = raw/incidents.json:items[0].incidents[incidentType=substitution,time=MIN]
INC.card[MIN]        = raw/incidents.json:items[0].incidents[incidentType=card,time=MIN]
AP.h|a.NAME.X|Y      = raw/averagePositions.json:items[0].averagePositions.<side>[player.name=NAME].averageX|averageY
MOM[MIN]             = raw/momentum.json:items[0].momentum.graphPoints[minute=MIN].value (positive = Barcelona)
BP                   = raw/bestPlayers.json:items[0].bestPlayers.leaderboard
META.F               = raw/meta.json:items[0].F
NEXT[0]              = raw/team-2817-postmatch-lastMatches+nextMatches+squad.json:items[0].nextMatches[0]
CD NN.F              = review/chart-data/NN.json field F (each file states its raw source and formula)
Derived figures are computed in review/chart-lib/build_charts.py and re-computed by Checker A in review/checka/.
-->

# Barca beat Manchester City 2-1. Raphinha answers Haaland inside five minutes, at the end of City's best spell
<!-- src: 2-1 META.homeScore/awayScore; "inside five minutes" = 298 s, CD 01.derived.seconds_after_equaliser (SM timeSeconds 4651 - 4353); "City's best spell" = longest run of negative MOM after half-time, 73-78, CD 02.derived -->

**Standfirst:** Haaland's header levelled it at 73'. By the match clock Raphinha's winner came 4 minutes 58 seconds later, from a six-action move that began with Rodri and ended with Olmo's pass, against the run of play<!-- src: 73' INC.goal[73]; 4 min 58 s = CD 01.derived.seconds_after_equaliser 298; six actions = len(INC.goal[78].footballPassingNetworkAction) = 6; Rodri first, Olmo assist1 -->

---

Rodri has the ball just inside Manchester City's half<!-- src: Rodri pass start x=52.6 INC.goal[78].footballPassingNetworkAction[0].playerCoordinates -->. Four minutes earlier Erling Haaland headed in from a set piece<!-- src: INC.goal[73]; SM[Erling Haaland,73].bodyPart=head, situation=set-piece; "four minutes" = 78-73 rounded down from 298 s -->, and every reading of the game since has belonged to City. Six consecutive minutes of City pressure<!-- src: MOM[73..78] all negative, CD 02.derived.m73_78_negative=6 of m73_78_points=6 -->. A side that had spent 39 minutes defending a lead now has nothing to defend<!-- src: 39 = 73 - 34, INC.goal[34], INC.goal[73] -->.

Rodri does not play forward. He plays wide, a switch out to Karim Adeyemi on the right touchline<!-- src: INC.goal[78].footballPassingNetworkAction[0] pass end x=60.7,y=13.6 (y<50 = right in the attacking frame) -->. Adeyemi and Raphinha exchange passes down there, by the line<!-- src: actions[1] Adeyemi pass end y=4.2; actions[2] Raphinha pass start y=5.7 -->. Then Adeyemi comes inside and finds Dani Olmo on the edge of the area, and Olmo's pass is the one City never read<!-- src: actions[3] Adeyemi pass end x=77.7,y=39.8; actions[4] Olmo pass isAssist=true -->. Raphinha has gone from the touchline to the inside-right channel of the box<!-- src: actions[5] shot at x=89.3,y=40.8 -->. Left foot. Low, into the corner the data records as low-left, past Donnarumma<!-- src: SM[Raphinha,78].bodyPart=left-foot, goalMouthLocation=low-left; goalkeeper Gianluigi Donnarumma -->.

2-1<!-- src: INC.goal[78].homeScore=2, awayScore=1 -->.

That is the minute that settled a Champions League night at the Spotify Camp Nou<!-- src: META.venue, META.tournament -->, and it is worth slowing down, because it was not the minute Barça were winning.

<!-- intro: close-up then widen -->
![Goal card for Raphinha's 78th-minute winner: Rodri's switch to Adeyemi on the right, a pass exchange with Raphinha by the touchline, Adeyemi inside to Olmo, Olmo's assist and Raphinha's left-foot finish low to the left, xG 0.27 and xG on target 0.26](charts/01-goal-raphinha.png)
*The winner, Raphinha 78': six actions from Rodri's switch to Raphinha's left foot. Barcelona 2-1 Manchester City, Champions League 26/27 league phase, 8 Dec 2026.*

Look at the dotted blue line first, because it is the whole goal in one stroke: Olmo's pass, from the edge of the area to the spot where Raphinha shot. Then widen out to the two grey arrows on the right touchline. Raphinha's touchline pass and his shot are 28 metres apart in the data<!-- src: CD 01.derived.raphinha_pass_to_shot_m = 27.87, formula hypot((89.3-75.6)*1.05, (40.8-5.7)*0.68) -->, which is a long way to travel in a move that only has six recorded actions. The finish itself was no better than the chance. xG 0.27, xG on target 0.26<!-- src: SM[Raphinha,78].xg=0.2652, xgot=0.2644 -->. Raphinha did not need a perfect shot. He needed to be the one who got there.

## Thirty-Nine Minutes At 1-0, And Then Six Minutes That Belonged To City

<!-- intro: number first -->
Forty-six momentum readings in the first half, and 33 of them were Barça's<!-- src: CD 02.derived.first_half_points=46, first_half_positive=33 (MOM minutes 1..45.5) -->. That is the match the scoreline at half-time describes. The second half is a different shape.

![Match momentum by minute: Barcelona pressure in maroon above the line, City in blue below, with goals at 34, 73 and 78 and substitutions at 66 and 70 marked; every bar from 73 to 78 is blue](charts/02-momentum.png)
*Match momentum, minute by minute.*

The blue block between Haaland's marker and Raphinha's is the one to look at. It starts at 73' and runs unbroken to 78'<!-- src: MOM[73]=-11, [74]=-19, [75]=-17, [76]=-15, [77]=-35, [78]=-21 -->, the longest spell of City pressure in the second half<!-- src: consecutive negative MOM runs after 45.5: 53-55 (3), 66-67 (2), 73-78 (6), 86 (1), 88-90.5 (4) -->, and the first maroon bar after it is 79'<!-- src: MOM[79]=28 -->. Raphinha scored inside City's spell, not at the end of a Barça one. A caution: momentum is a model of attacking pressure, not a count of anything you could pause and verify. But it agrees with the shots.

<!-- intro: plain question -->
So where did the game go between Fermín López's opener and Haaland's equaliser?

![Goal timeline with a substitution rail: Fermín 34', Haaland 73', Raphinha 78'; City's substitutions at 50 and 66, Barcelona's at 70, 84 and 89](charts/03-goal-timeline.png)
*Goal timeline and substitutions.*

Mostly, into a long flat line. Thirty-nine minutes at 1-0<!-- src: 73-34 -->, broken only by substitutions. The rail under the axis tells the rest: Enzo Maresca changed three players at once at 66'<!-- src: INC.sub[66] x3: Semenyo for Doku, Lewis for Nunes, Cherki for Enzo Fernández -->, Hansi Flick answered with Marc Bernal for Anthony Gordon at 70'<!-- src: INC.sub[70] -->, and three minutes later City scored<!-- src: 73-70 -->.

<!-- intro: what usually happens, then different -->
You might expect a side that led at half-time on the back of a first half like this one to keep piling up chances after the break. This one did not.

![Cumulative expected goals for both teams by minute: Barcelona climb to 0.79 by half-time against City's 0.13, then the lines rise at a similar rate after the break, ending 1.34 to 0.82](charts/04-xg-race.png)
*Cumulative xG race; each step is one shot, with official team totals at the line ends.*

The maroon line does almost all its climbing before the dashed half-time marker: 0.79 xG to 0.13<!-- src: ST[1ST].expectedGoals.h=0.79, .a=0.13 -->. After it, the blue line climbs faster than the maroon. City won the second half on xG, 0.69 to 0.55<!-- src: ST[2ND].expectedGoals.a=0.69, .h=0.55 -->, and had more shots on target in it, four to two<!-- src: ST[2ND].shotsOnGoal.a=4, .h=2 -->. From the 66th minute City took four shots worth 0.39 xG; Barça took two, both Raphinha's, worth 0.36<!-- src: CD 04.away_from_66=0.3933 (SM City shots time>=66: Cherki 67', Haaland 73', Cherki 88', Khusanov 90+2'), CD 04.home_from_66=0.3616 (Raphinha 68', 78') -->. The winner was not a reward for control. It was one clean move in a period with very little of it.

## Fermín's Header, And A First Half Barça Should Have Closed

<!-- intro: consequence first -->
The goal that made all of this matter came from a header Donnarumma could not reach, and from a half Barça could have finished long before the break.

![Goal card for Fermín López's 34th-minute header: one action in the data, a header from about seven metres placed high to the right, xG 0.28 rising to 0.96 on target](charts/05-goal-fermin.png)
*Goal 1, Fermín López 34': a header from just outside the six-yard area.*

The build-up data holds a single action, Fermín's header from about seven metres<!-- src: len(INC.goal[34].footballPassingNetworkAction)=1; CD 05.shot_m=7.09 -->, with no assist credited<!-- src: INC.goal[34] has no assist1 -->. Look at the gap on the rail at the bottom of the card. The chance was 0.28 xG; the placement, high to the right, made it 0.96 on target<!-- src: SM[Fermín López,34].xg=0.2779, xgot=0.9622, goalMouthLocation=high-right -->. The placement added most of the goal's value. It was Barça's eighth shot of the night<!-- src: SM home shots with time<=34: 5,10,25,27,29,30,33,34 = 8 -->.

There should have been more. Barça had three big chances in the first half and scored one<!-- src: ST[1ST].bigChanceCreated.h=3, bigChanceScored.h=1, bigChanceMissed.h=2 -->. Ten shots to City's two<!-- src: ST[1ST].totalShotsOnGoal.h=10, .a=2 -->. Anthony Gordon and Rodri are each charged with a big chance missed<!-- src: LU.h.Anthony Gordon.bigChanceMissed=1, LU.h.Rodri.bigChanceMissed=1 -->, and here is where the numbers argue with themselves: Rodri's only shot was a header from a set piece at 30' rated at 0.04 xG<!-- src: SM[Rodri,30].xg=0.0371, bodyPart=head, situation=set-piece; LU.h.Rodri.totalShots=1 -->. A "big chance" by one measure, a long shot by another. Trust neither alone. What both agree on is that Barça's first half was good enough to be 2-0, and it was 1-0<!-- src: META.homeScoreHalftime=1, awayScoreHalftime=0 -->.

## Maresca's Triple Change, And Haaland's Header From A Set Piece

<!-- intro: number first -->
Eight of ten. That is how many aerial duels City won across the night<!-- src: ST[ALL].aerialDuelsPercentage.a=8, awayTotal=10 -->, and it is the most important number for understanding the equaliser.

![Goal card for Haaland's 73rd-minute header: a set-piece header from about five metres, low to the left, xG 0.25 rising to 0.86 on target](charts/06-goal-haaland.png)
*City's goal, Erling Haaland 73': a set-piece header from about five metres.*

The data records one action: Haaland's header, from about five metres, from a set piece, with no assist credited<!-- src: len(INC.goal[73].footballPassingNetworkAction)=1; CD 06.shot_m=4.74; SM[Erling Haaland,73].situation=set-piece; no assist1 -->. 0.25 xG, 0.86 on target<!-- src: SM[Erling Haaland,73].xg=0.2458, xgot=0.8606 -->, low into the corner<!-- src: goalMouthLocation=low-left -->. It came seven minutes after Maresca's triple change<!-- src: 73-66 -->, and the change mattered: Antoine Semenyo, Rico Lewis and Rayan Cherki came on for Jérémy Doku, Matheus Nunes and Enzo Fernández<!-- src: INC.sub[66] -->. City's first sub had already come at 50', Nico O'Reilly for Elliot Anderson<!-- src: INC.sub[50] -->. Both of City's booked midfielders were among those taken off: Anderson had been booked at 16' and Enzo at 30'<!-- src: INC.card[16] Elliot Anderson yellow, INC.card[30] Enzo Fernández yellow -->. Caution as much as ambition, I think.

Barça won two of the ten aerial duels<!-- src: ST[ALL].aerialDuelsPercentage.h=2, homeTotal=10 -->. A team that loses that many in the air is going to concede from a dead ball sooner or later, and Barça had already scored their own goal with a header. The difference is that Fermín's came from open play<!-- src: SM[Fermín López,34].situation=regular -->.

## A 4-3-3 On The Teamsheet, Olmo And Fermín Level In Practice

<!-- intro: close-up then widen -->
Start with Rodri's dot, number 16, because everything Barça did with the ball went through that spot.

![Average positions of both teams, each attacking upward: Rodri the deepest Barcelona midfielder with Olmo and Fermín level ahead of him, Adeyemi wide right, Gordon wide left and Raphinha between them; City's Haaland highest with Doku and Ndiaye wide](charts/07-average-positions.png)
*Average positions from each player's touches, both teams attacking upward.*

Barça were listed in a 4-3-3<!-- src: META.homeFormation -->, but the average positions do not show a single pivot with two eights either side in a neat triangle. Rodri is the deepest midfielder, at 44 per cent of the way up the pitch<!-- src: AP.h.Rodri.X=44.4 -->. Olmo and Fermín sit almost level ahead of him, at 53 and 54<!-- src: AP.h.Dani Olmo.X=52.6, AP.h.Fermín López.X=53.5 -->, Olmo to the left of centre, Fermín in it<!-- src: AP.h.Dani Olmo.Y=60.1, AP.h.Fermín López.Y=49.7 (Y>50 = left in the attacking frame) -->. Then widen to the front three. Adeyemi on the right<!-- src: AP.h.Karim Adeyemi.Y=25.3 -->, Gordon on the left<!-- src: AP.h.Anthony Gordon.Y=80.0 -->, and Raphinha not on either wing but between them, right of centre<!-- src: AP.h.Raphinha.Y=41.8, X=62.5 -->. That is where the winner came from: Raphinha drifting to the touchline to combine, then arriving in the space his average says he lived in.

This was a team without Lamine Yamal, Pedri and Frenkie de Jong, all listed as missing<!-- src: LU.h.missing.Lamine Yamal=missing, Pedri=missing, Frenkie de Jong=missing -->. Flick did not try to rebuild the Lamine role. He put Adeyemi there and let Raphinha float.

City were a listed 4-2-3-1<!-- src: META.awayFormation -->, with Haaland the highest player on the pitch on average<!-- src: AP.a.Erling Haaland.X=67.4, max of all starters' averageX both sides --> and Matheus Nunes pushed high on their right until he came off<!-- src: AP.a.Matheus Nunes.X=55.4, Y=15.0; INC.sub[66] -->.

<!-- intro: what usually happens, then the same -->
You would expect the side with 58 per cent of the ball to spend more of its time in the final third. On the heatmaps, the share is the same.

![Team heatmaps for both sides, attacking upward: Barcelona's 793 heatmap points and City's 638, both with roughly a fifth of their points in the final third](charts/08-team-heatmaps.png)
*Team heatmaps from outfield players' heatmap points, both teams attacking upward.*

22.6 per cent of Barça's heatmap points were in the final third and 22.4 per cent of City's<!-- src: CD 08.home_final_third_pct=22.6, away_final_third_pct=22.4; formula share of TH playerPoints with x>66.7 -->. Barça had more of the ball, 58 per cent to 42<!-- src: ST[ALL].ballPossession.h=58, .a=42 -->, and spent more of it in their own third, 34.4 per cent of points against City's 29.6<!-- src: CD 08.home_own_third_pct=34.4, away_own_third_pct=29.6 -->. These are heatmap points, not touches, so treat them as a picture of where each side lived rather than a count. The picture says possession did not push City back.

## Sixteen Shots, Six On Target, And Eight Lost Headers

<!-- intro: number first -->
Sixteen shots to eight<!-- src: ST[ALL].totalShotsOnGoal.h=16, .a=8 -->. Six on target each<!-- src: ST[ALL].shotsOnGoal.h=6, .a=6 -->. Those two numbers are the match statistics card in one line.

![Match statistics comparison: possession 58 to 42, xG 1.34 to 0.82, big chances 4 to 3, shots 16 to 8, shots on target 6 to 6, goalkeeper saves 5 to 4, passes 556 to 402, corners 5 to 4, fouls 14 to 18](charts/09-match-statistics.png)
*Match statistics.*

Barça had the ball, 556 passes to 402<!-- src: ST[ALL].passes.h=556, .a=402 -->, the xG, 1.34 to 0.82<!-- src: ST[ALL].expectedGoals -->, and the big chances, four to three<!-- src: ST[ALL].bigChanceCreated.h=4, .a=3 -->. Look at the one row where the bars are the same length: shots on target. Twice the volume did not produce twice the work for the goalkeeper. Four of Barça's shots were blocked, none of City's<!-- src: ST[ALL].blockedScoringAttempt.h=4, .a=0 -->, and six more went wide<!-- src: ST[ALL].shotsOffGoal.h=6 -->.

<!-- intro: consequence first -->
The equaliser came from a set piece, and the reason a set piece was always dangerous is on the top row of the next chart.

![The fights: aerial duels won 2 to 8, ground duels won 44 to 41, duels won 48 per cent to 52, tackles 18 to 23, dribbles completed 9 to 4, interceptions 7 to 5, recoveries 54 to 53, clearances 21 to 17, accurate long balls 18 to 26](charts/10-duels.png)
*Duels and defending.*

Two aerial duels won to eight<!-- src: ST[ALL].aerialDuelsPercentage.h=2, .a=8 -->. On the ground Barça edged it, 44 to 41 of 85<!-- src: ST[ALL].groundDuelsPercentage.h=44, .a=41, totals 85 -->, and they completed nine dribbles to City's four<!-- src: ST[ALL].dribblesPercentage.h=9, .a=4 -->. City made more tackles, 23 to 18, and won 52 per cent of all duels<!-- src: ST[ALL].totalTackle.h=18, .a=23; ST[ALL].duelWonPercent.a=52 -->. They also went long more often and more accurately, 26 of 52 against 18 of 44<!-- src: ST[ALL].accurateLongBalls.a=26, awayTotal=52; .h=18, homeTotal=44 -->. On these numbers, when City could not play through Barça they went over them, and that is where Barça were weakest.

<!-- intro: plain question -->
How much did Barça actually deserve, on chance quality?

![xG comparison card: xG 1.34 to 0.82, xG on target 1.77 to 1.49, big chances 4 to 3, big chances missed 2 to 2, shots 16 to 8, shots on target 6 to 6, shots inside the box 13 to 6, touches in the box 20 to 20; xG by half 0.79 to 0.13 and 0.55 to 0.69; goals minus xG +0.66 and +0.18](charts/11-xg-card.png)
*xG comparison, with xG by half and goals minus xG.*

About what they got. Two goals from 1.34 xG<!-- src: META.homeScore=2; ST[ALL].expectedGoals.h=1.34 -->, one for City from 0.82<!-- src: META.awayScore=1; ST[ALL].expectedGoals.a=0.82 -->. Read the bottom panel left to right and the story is the one the xG race told: a big first-half gap, a second half City shaded. The row worth pausing on is touches in the box, 20 each<!-- src: ST[ALL].touchesInOppBox.h=20, .a=20 -->. Barça took 13 shots from inside the area to City's six<!-- src: ST[ALL].totalShotsInsideBox.h=13, .a=6 --> from the same number of touches there. They were quicker to shoot. City were more selective, and their xG on target, 1.49<!-- src: ST[ALL].expectedGoalsOnTarget.a=1.49 -->, was nearly double their xG.

<!-- intro: close-up then widen -->
Find the three gold rings first.

![Shot map for both teams with circle size by xG: Barcelona's 16 shots clustered inside City's box on the right, City's 8 on the left, the three goals ringed in gold, all inside the penalty area](charts/12-shot-map.png)
*Shot map, circle area by xG.*

All three goals came from inside the box<!-- src: SM goal shots: Fermín x=5.7, Haaland x=3.0, Raphinha x=10.7 from the goal line (box depth 15.7 units) -->, two of them from within touching distance of the six-yard line. Then widen out to the scatter on the right. Barça's shots are many and small; the largest non-goal circle is Gordon's at 5', 0.13 xG<!-- src: SM[Anthony Gordon,5].xg=0.1269, max of home non-goal xg -->. City's biggest miss was Iliman Ndiaye's at 65', 0.18<!-- src: SM[Iliman Ndiaye,65].xg=0.1827, shotType=miss -->, a minute before the triple change. And City are credited with hitting the woodwork twice<!-- src: ST[ALL].hitWoodwork.a=2 -->, once each by Enzo Fernández and Abdukodir Khusanov<!-- src: LU.a.Enzo Fernández.hitWoodwork=1, LU.a.Abdukodir Khusanov.hitWoodwork=1 -->; Khusanov's only shot came in stoppage time<!-- src: SM[Abdukodir Khusanov,90].addedTime=2; LU.a.Abdukodir Khusanov.totalShots=1 -->. The margin at the end was thinner than the shot count suggests.

<!-- intro: what usually happens, then different -->
Normally the side that dominates the ball also dominates the fights. This radar splits in two.

![Team performance radar normalised to the higher value on each axis: Barcelona ahead on possession, xG, final-third entries and pass accuracy; City ahead on tackles and duel win rate; level on shots on target](charts/13-team-radar.png)
*Team performance radar, each axis normalised to the higher of the two teams.*

The maroon shape reaches the edge on possession, xG, final-third entries, 42 to 30<!-- src: ST[ALL].finalThirdEntries.h=42, .a=30 -->, and pass accuracy, 88.3 per cent to 84.3<!-- src: CD 13 pass accuracy = accuratePasses/passes*100: 491/556=88.3, 339/402=84.3 -->. The blue reaches it on tackles and duel win rate. Barça controlled the game with the ball. City competed with it on everything else, and in the minutes between 66' and 78', that was enough to make it level.

## Raphinha's Seven Shots

<!-- intro: number first -->
Seven shots<!-- src: LU.h.Raphinha.totalShots=7 -->. No Barça player took more than three apart from him<!-- src: LU.h.*.totalShots: next highest Karim Adeyemi 3 -->.

![Raphinha percentile pizza among Barcelona's 14 outfield players who played: goals 1, xG 0.55, xG on target 0.56, shots 7, xA 0.31, big chances created 1, match rating 8.0 and shots on target 2 all in the top tier; pass accuracy 70 per cent below the 50th percentile](charts/14-raphinha-pizza.png)
*Raphinha's match, percentile rank among Barcelona's 14 outfield players who played (raw match totals).*

Every slice but one is maroon. Raphinha led Barça in shots, xG, 0.55<!-- src: LU.h.Raphinha.expectedGoals=0.5534 -->, and rating, 8.0, the highest of the match<!-- src: LU.h.Raphinha.rating=8; BP[0] Raphinha 8.0, only 8.0 on the leaderboard -->. He also created: 0.31 xA and a big chance<!-- src: LU.h.Raphinha.expectedAssists=0.3055, bigChanceCreated=1 -->. The grey slice is pass accuracy, 70 per cent<!-- src: LU.h.Raphinha accuratePass 19 / totalPass 27 = 70.4% -->, and it is not alone in his numbers: he lost possession 20 times, more than anyone in the squad<!-- src: LU.h.Raphinha.possessionLostCtrl=20, max among LU.h (CD 17 row Possession lost next best = Raphinha 20 vs Adeyemi 15) -->. That is the bargain with this Raphinha. He tries things in the last third, and most of them do not come off. Two of seven shots on target<!-- src: LU.h.Raphinha.onTargetScoringAttempt=2 -->. One of them won the game.

A note on the chart: these are percentiles inside one squad on one night, 14 players<!-- src: CD 14.set n=14 -->, most of whom are not paid to shoot. They say Raphinha was the most dangerous Barça player against City, not where he sits in Europe.

## Olmo, The Pass Before The Shot

<!-- intro: consequence first -->
The winner happened because of one pass, and the creators chart says it was not a one-off.

![Who created for Barcelona: Olmo first on expected assists with 0.43 and on big chances created with 2; Fermín López top on key passes with 3](charts/15-creators.png)
*Barcelona's creators: expected assists, key passes and big chances created.*

Olmo's 0.43 xA was 38 per cent of Barça's total and the highest on the pitch<!-- src: LU.h.Dani Olmo.expectedAssists=0.4343; CD 15.team_xA_sum=1.1294, olmo_share_of_team_xA=0.3846; max over LU.h and LU.a expectedAssists (next: Raphinha 0.31, Semenyo 0.19) -->. He created two big chances<!-- src: LU.h.Dani Olmo.bigChanceCreated=2 -->, completed 46 of 50 passes<!-- src: LU.h.Dani Olmo.accuratePass=46, totalPass=50 -->, and was fouled four times<!-- src: LU.h.Dani Olmo.wasFouled=4 -->. Fermín had more key passes, three<!-- src: LU.h.Fermín López.keyPass=3 -->, but the quality of the chance at the end of each pass was Olmo's. In honesty, he also had a bad moment: he is charged with an error that led to a City shot<!-- src: LU.h.Dani Olmo.errorLeadToAShot=1 -->, one of Barça's two<!-- src: ST[ALL].errorsLeadToShot.h=2 -->.

<!-- intro: plain question -->
Who on the pitch both made chances and got on the end of them?

![Creator versus finisher scatter of expected assists against expected goals for every outfield player: Olmo furthest right, Raphinha highest and furthest towards the top-right corner, Haaland the highest City player](charts/16-creator-finisher.png)
*Creator versus finisher: expected assists against expected goals, every outfield player who played.*

Only one player is near the top-right corner, and it is Raphinha, 0.55 xG and 0.31 xA<!-- src: LU.h.Raphinha.expectedGoals=0.5534, expectedAssists=0.3055 -->. Olmo is out on his own to the right, a pure creator<!-- src: LU.h.Dani Olmo.expectedAssists=0.4343, expectedGoals=0.057 -->. Haaland is City's highest dot, 0.36 xG<!-- src: LU.a.Erling Haaland.expectedGoals=0.359 -->, from two shots, both on target<!-- src: LU.a.Erling Haaland.totalShots=2, onTargetScoringAttempt=2 -->. He touched the ball 24 times<!-- src: LU.a.Erling Haaland.touches=24 -->. He needed one of them.

## Adeyemi Carried, Rodri Recycled, Fermín Fought

<!-- intro: close-up then widen -->
Look at Adeyemi's first two bars, because they are the reason the winner started on the right.

![Karim Adeyemi against the best figure from any other Barcelona outfield player: 8 progressive carries to Gordon's 4, 322 metres of carries to Cubarsí's 150, 180 metres of progressive carries to Gordon's 79, 5 dribbles to Raphinha's 2; behind Olmo on xA, Raphinha on xG and shots, Fermín and Gerard Martín on duels won](charts/17-adeyemi.png)
*Karim Adeyemi's 84 minutes against the next best Barcelona outfield player on each metric (raw totals).*

Eight progressive carries, twice anyone else's<!-- src: LU.h.Karim Adeyemi.progressiveBallCarriesCount=8; next Anthony Gordon 4 -->. 322 metres with the ball at his feet<!-- src: LU.h.Karim Adeyemi.totalBallCarriesDistance=321.8; next Pau Cubarsí 149.6 -->, 180 of them progressive<!-- src: LU.h.Karim Adeyemi.totalProgressiveBallCarriesDistance=179.5 -->. Five of ten dribbles completed<!-- src: LU.h.Karim Adeyemi.wonContest=5, totalContest=10 -->. Widen out and the bottom half of the chart is where he falls behind: Raphinha shot more, Olmo created more. Adeyemi's job was to carry Barça up the right, and his 7.5 rating was the joint second-best of the night<!-- src: LU.h.Karim Adeyemi.rating=7.5; BP: 8.0 Raphinha, then 7.5 Haaland and Adeyemi -->. He also gave the ball away 15 times<!-- src: LU.h.Karim Adeyemi.possessionLostCtrl=15 -->. Carriers do.

<!-- intro: number first -->
Sixty-nine passes, 64 completed<!-- src: LU.h.Rodri.totalPass=69, accuratePass=64 -->. Eleven recoveries<!-- src: LU.h.Rodri.ballRecovery=11 -->. That was Rodri against the club he left.

![Barcelona midfield per 90 minutes: Rodri highest on passes, pass accuracy and recoveries; Fermín highest on tackles, duels won and key passes; Olmo highest on xA; Bernal's 20 minutes shown as a small sample](charts/18-midfield-matrix.png)
*The midfield per 90 minutes, minutes played in brackets.*

Read the matrix by its darkest cells. Rodri's are in the passing and recovery columns, Fermín's in the fighting ones: 7.5 tackles and 8.6 duels won per 90<!-- src: CD 18 Fermín López Tackles p90=7.5 (7*90/84), Duels won p90=8.571 (8*90/84) -->, from seven tackles in 84 minutes<!-- src: LU.h.Fermín López.totalTackle=7, minutesPlayed=84 -->. Olmo's darkest cells are pass accuracy and the one that matters most, xA per 90<!-- src: CD 18 Dani Olmo xA p90=0.439 -->. Three midfielders, three different jobs, and between them they made the shape on the teamsheet irrelevant. Fermín's row also carries the cost of his evening: 17 possessions lost<!-- src: LU.h.Fermín López.possessionLostCtrl=17 --> and six fouls<!-- src: LU.h.Fermín López.fouls=6 -->. Bernal's 20 minutes<!-- src: LU.h.Marc Bernal.minutesPlayed=20 --> are too few to read as anything but a substitute holding a position.

## Two Benches, And The Goalkeeper Who Kept City To One

<!-- intro: what usually happens, then different -->
Usually a home side defending a lead gets the better of the substitutions. Here the visitors' bench did more.

![What came off and what came on, xG plus xA for each substitution: City's Semenyo and Cherki added more than the starters they replaced; Barcelona's four substitutes added almost nothing in attack](charts/19-bench-impact.png)
*Substitutions: xG plus xA of each starter taken off and the substitute who replaced him (raw totals, minutes in brackets).*

City's four substitutes produced 0.30 xG plus xA; Barça's four produced 0.01<!-- src: CD 19.city_subs_on_sum=0.3041, barca_subs_on_sum=0.0095; formula sum(expectedGoals+expectedAssists) of players coming on -->. Semenyo's gold bar is the longest of any substitute: 0.19 xA and a big chance created in 24 minutes<!-- src: LU.a.Antoine Semenyo.expectedAssists=0.187, bigChanceCreated=1, minutesPlayed=24 -->, all ten of his passes completed<!-- src: LU.a.Antoine Semenyo.accuratePass=10, totalPass=10 -->. Cherki took two shots<!-- src: LU.a.Rayan Cherki.totalShots=2 -->. That is the bench that shaped the last 24 minutes<!-- src: 90 - 66 (INC.sub[66]); = LU.a.Antoine Semenyo.minutesPlayed 24 -->, and the fairest way to describe the result is that Barça survived it rather than managed it. To be fair to Flick, his changes were not built for threat. Bernal came on for Gordon at 70', with Barça ahead and the momentum reading theirs<!-- src: INC.sub[70]; MOM[70]=30; score 1-0 at 70' (INC.goal[34], next goal 73') -->, and the later changes came with the lead to hold.

One reason the night ended 2-1 and not level is the player nobody will write the headline about. Joan García made five saves<!-- src: LU.h.Joan García.saves=5 -->, four of them from shots inside the box<!-- src: LU.h.Joan García.savedShotsFromInsideTheBox=4 -->, and is credited with 0.49 goals prevented<!-- src: LU.h.Joan García.goalsPrevented=0.488 -->. Donnarumma, at the other end, was at minus 0.23<!-- src: LU.a.Gianluigi Donnarumma.goalsPrevented=-0.228 -->. City put six shots on target and scored with one<!-- src: ST[ALL].shotsOnGoal.a=6; META.awayScore=1 -->. Ayyoub Bouaddi deserves a line too, on the losing side: 7.0, five of seven duels won and three tackles in City's midfield<!-- src: LU.a.Ayyoub Bouaddi.rating=7, duelWon=5, duelLost=2, totalTackle=3 -->.

## Back Inside The 78th Minute

<!-- intro: consequence first -->
Three points, and a first half that will be forgotten by the weekend.

![Score card: Barcelona 2-1 Manchester City at the Spotify Camp Nou, half-time 1-0, goals Fermín 34', Haaland 73', Raphinha 78'; Barcelona xG 1.34, 16 shots, 4 big chances, 58 per cent possession](charts/20-score-card.png)
*Barcelona 2-1 Manchester City, Champions League 26/27 league phase, 8 Dec 2026.*

Go back to Rodri on the ball in the 78th minute, and the minute reads differently now. City were on top<!-- src: MOM[73..78] negative -->. They had won the air<!-- src: ST[ALL].aerialDuelsPercentage.a=8 of 10 -->, won the second half on xG<!-- src: ST[2ND].expectedGoals 0.55 v 0.69 -->, and brought on the better bench<!-- src: CD 19 sums -->. What Barça still had was a structure built in the first half: Adeyemi stretching the right, Raphinha free to drift towards him, Olmo arriving between the lines. Rodri's switch went to the one side of the pitch Adeyemi had been carrying up all night<!-- src: AP.h.Karim Adeyemi.Y=25.3; CD 17 progressive carries 8 -->. Olmo's pass went to the one player who was always going to be there<!-- src: LU.h.Raphinha.totalShots=7 -->.

Olmo told Goal afterwards that the team lost control a little after Haaland's goal<!-- paraphrase, unverified snippet: sweep.md item 19 (Goal, en-za); not quoted -->. The momentum says the same<!-- src: MOM[73..78] -->. What it cannot show is that losing control and losing the game are different things, and the difference on Tuesday was five passes and a left foot<!-- src: INC.goal[78] 5 pass actions + goal, assist1 Dani Olmo; SM[Raphinha,78].bodyPart=left-foot -->. Maresca, for his part, felt the defeat was too much punishment for City's effort<!-- paraphrase, unverified snippet: sweep.md item 10 (EFE/Yahoo); not quoted -->. On the second half alone, he has a case. On the whole night, Barça made more and better chances<!-- src: ST[ALL].expectedGoals 1.34 v 0.82; bigChanceCreated 4 v 3 -->.

For Málaga away on Saturday<!-- src: NEXT[0] Málaga CF v FC Barcelona, LaLiga, 2026-12-12T17:30:00Z (a Saturday) -->, the prescription writes itself. You keep Adeyemi on the right and let Raphinha roam, because that pairing made the winner. You keep Olmo between the lines. And you spend some of the training week on defending set pieces, because two aerial duels won out of ten<!-- src: ST[ALL].aerialDuelsPercentage.h=2, homeTotal=10 --> will not hold up every week. Barça won a game in which they were second best after Maresca's changes<!-- src: from 66': xG 0.39 v 0.36 (CD 04), MOM 73-78 City -->. On a Champions League night, that counts as a skill.
