<!--
TRACE CONVENTIONS (hidden; every raw file is a get-dataset-items response, item = items[0])
raw/statistics.json:statistics[P].KEY.home|away  = items[0].statistics[period=P].groups[].statisticsItems[key=KEY].homeValue|awayValue
raw/lineups.json:home|away.NAME.STAT             = items[0].lineups.<side>.players[player.name=NAME].statistics.STAT
raw/shotmap.json:shotmap[NAME,MIN].FIELD         = items[0].shotmap[player.name=NAME, time=MIN].FIELD
raw/incidents.json:goal[MIN].…                   = items[0].incidents[incidentType=goal,time=MIN]
raw/averagePositions.json:home|away.NAME.averageX = items[0].averagePositions.<side>[player.name=NAME].averageX
raw/team-2817-standings+seasonStatistics+squad.json:season.KEY = items[0] LaLiga seasonStatistics block (matches=16)
Chart numbers: review/chart-data/NN.json (each carries its own source paths and formulas).
-->

# Barça vs Celta: The rotated XI built the win, Raphinha's 34 minutes turned it into a rout
<!-- src: 34 = raw/lineups.json:home.Raphinha.minutesPlayed -->

**Standfirst:** Lamine out, Pedri and Raphinha on the bench, Manchester City on Tuesday. Flick's rotated XI made the chances and a 2-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal --> lead; Raphinha needed 34<!-- src: raw/lineups.json:home.Raphinha.minutesPlayed --> minutes and 17<!-- src: raw/lineups.json:home.Raphinha.touches --> touches to finish the job

---

Here is the question every Barça fan carried into Saturday night, and it is a simple one.

Lamine Yamal is injured<!-- src: raw/lineups.json:items[0].lineups.home.missingPlayers[player.name=Lamine Yamal].description=Muscle Injury -->. Manchester City come to Barcelona on Tuesday<!-- src: raw/team-2817-lastMatches+nextMatches+squad.json:nextMatches[id=16938782] FC Barcelona v Manchester City, UCL, 2026-12-08T20:00:00Z -->. Hansi Flick left Pedri and Raphinha on the bench<!-- src: raw/lineups.json:home.Pedri/Raphinha.substitute=true -->. Can Barça rest the two players who make this team tick, three<!-- src: 8 Dec minus 5 Dec, from nextMatches[id=16938782].startTime and raw/meta.json date --> days before the biggest night of their autumn, and still win comfortably?

The scoreline says yes. 4-1<!-- src: raw/meta.json:items[0].homeScore/awayScore -->, a goal from Gavi, a goal from Anthony Gordon, two from Raphinha off the bench. But a scoreline is a verdict without the evidence, and the evidence here arrives in a particular order. It tells you which parts of the answer belong to the players who started and which belong to the two who were saved for City. That order is how this piece runs.

## Three Days Before City, Flick Picks A Team To Survive Celta

Start with Rodri, because the evening started with him. With Pedri on the bench, the job of making Barça's possession mean something fell to the man at the base of a midfield three with Gavi and Fermín López either side. He completed 63<!-- src: raw/lineups.json:home.Rodri.accuratePass --> of 65<!-- src: raw/lineups.json:home.Rodri.totalPass --> passes in his 72<!-- src: raw/lineups.json:home.Rodri.minutesPlayed --> minutes, 31<!-- src: raw/lineups.json:home.Rodri.accurateOppositionHalfPasses --> of 32<!-- src: raw/lineups.json:home.Rodri.totalOppositionHalfPasses --> in Celta's half, 7<!-- src: raw/lineups.json:home.Rodri.accurateLongBalls --> of 8<!-- src: raw/lineups.json:home.Rodri.totalLongBalls --> long balls. That is not a deputy's evening. That is a pivot running the circulation.

Around him the shape was a listed 4-3-3<!-- src: raw/meta.json:items[0].homeFormation --> with two changes of character up front. Karim Adeyemi took Lamine's right touchline. Gabriel Jesus played through the middle in Raphinha's absence, with Gordon wide on the left. João Cancelo started at left-back, Eric García and Pau Cubarsí in the middle, Jules Koundé on the right. Claudio Giráldez sent Celta out in a listed 3-4-3<!-- src: raw/meta.json:items[0].awayFormation -->, with Javier Rueda high on their right and Ilaix Moriba in the middle of everything.

<!-- intro: one player in close-up, then the chart widening to the team -->
![Average positions of both teams, each attacking upward: Rodri central for Barcelona with Adeyemi wide right and Gordon wide left; Celta's Rueda high on their right](charts/01-average-positions.png)
*Average positions from each player's touches, both teams attacking upward. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Adeyemi's average position sat at 64<!-- src: raw/averagePositions.json:home.Karim Adeyemi.averageX (63.79, rounded) --> per cent of the way up the pitch and hard to the right, Gordon's at 69<!-- src: raw/averagePositions.json:home.Anthony Gordon.averageX (69.08, rounded) --> on the left. Two genuine wingers, stretching a back three. Jesus, meanwhile, touched the ball 18<!-- src: raw/lineups.json:home.Gabriel Jesus.touches --> times in 56<!-- src: raw/lineups.json:home.Gabriel Jesus.minutesPlayed --> minutes. Remember that number. It matters later.

## Forty-Two Minutes Of Knocking Before Gavi Kicked The Door In

There was a moment in the fourth<!-- src: raw/incidents.json:incidents[incidentType=varDecision].time=4 --> minute that could have changed the shape of the night. A VAR review looked at a penalty decision involving Adeyemi; the decision was not confirmed<!-- src: raw/incidents.json:incidents[incidentType=varDecision,time=4].incidentClass=penaltyAwarded, confirmed=false -->, and no penalty kick appears anywhere in the night's shot list<!-- src: raw/shotmap.json:shotmap[].situation (no penalty situation among 29 shots) -->. So Barça had to do it the long way.

Did they dominate the first half, or just have the ball?

<!-- intro: a plain question answered by the chart -->
![Match momentum bars by minute: Barcelona pressure for most of both halves, with short Celta spells around the 26th and 37th minutes and a late Celta surge](charts/02-momentum.png)
*Match momentum, minute by minute. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

They dominated. Barça were on top in 39<!-- src: review/chart-data/02.json:derived.first_half_minutes_positive (from raw/momentum.json:graphPoints, value>0, minute<=45.5) --> of the 46<!-- src: review/chart-data/02.json:derived.first_half_points --> first-half momentum readings, with 69<!-- src: raw/statistics.json:statistics[1ST].ballPossession.home --> per cent of the ball and 11<!-- src: raw/statistics.json:statistics[1ST].totalShotsOnGoal.home --> shots to Celta's 3<!-- src: raw/statistics.json:statistics[1ST].totalShotsOnGoal.away -->. The short blue spells were real, though. Moriba's chance in the 37th<!-- src: raw/shotmap.json:shotmap[Ilaix Moriba,37].time --> minute was worth 0.32<!-- src: raw/shotmap.json:shotmap[Ilaix Moriba,37].xg (0.317) --> and went over. Rueda forced Joan García into a save in the 24th<!-- src: raw/shotmap.json:shotmap[Javier Rueda,24].shotType=save -->.

Pressure is not the same as chances, and this is where the rotated XI's first half needs auditing. Barça's 11<!-- src: raw/statistics.json:statistics[1ST].totalShotsOnGoal.home --> first-half shots added up to 0.96<!-- src: raw/statistics.json:statistics[1ST].expectedGoals.home --> xG, against Celta's 0.51<!-- src: raw/statistics.json:statistics[1ST].expectedGoals.away -->.

<!-- intro: number first, then the chart -->
![Cumulative xG step lines: Barcelona climbing steadily to 0.96 by half-time and then sharply in the second half to 3.33; Celta finishing on 1.03](charts/03-xg-race.png)
*Cumulative xG race, each step one shot. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The best of them fell to Gordon in the 29th<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,29].time --> minute, a chance worth 0.39<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,29].xg (0.393) --> that he put wide. Adeyemi's 39th<!-- src: raw/shotmap.json:shotmap[Karim Adeyemi,39].time -->-minute effort, worth 0.16<!-- src: raw/shotmap.json:shotmap[Karim Adeyemi,39].xg (0.157) -->, went high. A rotated side was doing the hard part, getting into the box, and fluffing the easy part.

Then Gavi decided he had seen enough. The goal came in the 42nd<!-- src: raw/incidents.json:goal[42].time --> minute from a position the model barely rated.

<!-- intro: the consequence first, then the chart that explains it -->
![Goal card for Gavi's 42nd-minute goal: a single unassisted right-footed shot from about 22 metres into the bottom right corner, xG 0.06, xGOT 0.49](charts/04-goal-gavi.png)
*Goal 1: Gavi, 42'. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The move data holds one action, the shot itself: no pass recorded before it, no assist<!-- src: raw/incidents.json:goal[42].footballPassingNetworkAction (1 action, eventType goal); assist1 absent -->, struck from about 22<!-- src: review/chart-data/04.json:shot_m (hypot((100-79.9)*1.05,(39.7-50)*0.68)=22.2) --> metres. Its xG was 0.06<!-- src: raw/shotmap.json:shotmap[Gavi,42].xg (0.0588) -->; the placement lifted it to 0.49<!-- src: raw/shotmap.json:shotmap[Gavi,42].xgot (0.4943) --> on target. The data also charges Álvaro Núñez with an error leading to a goal<!-- src: raw/lineups.json:away.Álvaro Núñez.errorLeadToAGoal=1 -->, and this was the only goal of his 45<!-- src: raw/lineups.json:away.Álvaro Núñez.minutesPlayed --> minutes. Accounts in the press disagreed on how the goal came about. The numbers settle one thing at least: it was a shot from range in open play<!-- src: raw/shotmap.json:shotmap[Gavi,42].situation=regular -->, not a penalty.

Gavi was rated 8.0<!-- src: raw/lineups.json:home.Gavi.rating --> for his 56<!-- src: raw/lineups.json:home.Gavi.minutesPlayed --> minutes, both his shots were on target<!-- src: raw/lineups.json:home.Gavi.onTargetScoringAttempt=2, totalShots=2 -->, and he never needed Pedri's permission to try something.

## The Double Change, And The Goal That Did Not Need It

Celta changed three men at half-time<!-- src: raw/incidents.json:incidents[incidentType=substitution,time=46,isHome=false] (3 entries) -->, Swedberg, Hugo Álvarez and Javi Galán on for Núñez, Driouech and Marcos Alonso. Flick waited. At 56<!-- src: raw/incidents.json:incidents[incidentType=substitution,time=56,isHome=true] --> minutes Pedri replaced Gavi and Raphinha replaced Jesus.

You would expect the next goal to carry the fingerprints of the men who just came on. That is usually how the story of a double change gets told.

<!-- intro: what usually happens, then the chart showing this match was different -->
![Goal timeline with substitutions: Barcelona goals at 42, 57, 68 and 81 minutes, Celta's at 89; Barcelona's double change at 56 minutes](charts/05-goal-timeline.png)
*Goal timeline with substitutions. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The goal came one minute later<!-- src: raw/incidents.json:goal[57].time minus substitution time 56 -->, and neither Pedri nor Raphinha touched it. Anthony Gordon's 2-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal --> was built from the back by the starters: Cubarsí, Joan García, Rodri, Eric García, then Cancelo's long ball down the left<!-- src: raw/incidents.json:goal[57].footballPassingNetworkAction[0..4] (Cubarsí, Joan García, Rodri, Eric García, Cancelo isAssist) -->.

That ball travelled about 43<!-- src: review/chart-data/06.json actions: Cancelo pass x 39.8→81.2, (81.2-39.8)*1.05=43.5 m forward --> metres forward. Gordon carried it 14<!-- src: review/chart-data/06.json:carry_m (14.1) --> metres, cut inside and finished from a chance worth 0.03<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,57].xg (0.0318) -->.

<!-- intro: number first, then the chart -->
![Goal card for Gordon's 57th-minute goal: five passes from Barcelona's box, Cancelo's long ball down the left, a 14-metre carry and a low right-footed finish, xG 0.03, xGOT 0.69](charts/06-goal-gordon.png)
*Goal 2: Anthony Gordon, 57'. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The finish raised it to 0.69<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,57].xgot (0.6949) --> xGOT. Trite to say a winger made something from nothing. Sure. But that is what the numbers say he did, twenty-eight<!-- src: 57 minus 29 (raw/shotmap.json:shotmap[Anthony Gordon,29]) --> minutes after missing the chance the model liked best in the first half. Gordon finished on a 7.9<!-- src: raw/lineups.json:home.Anthony Gordon.rating --> rating with 10<!-- src: raw/lineups.json:home.Anthony Gordon.progressiveBallCarriesCount --> progressive carries.

So the first part of the answer: the rotated XI built a 2-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal --> lead on its own.

## Thirty-Four Minutes, Seventeen Touches, Two Goals

Which leaves the obvious next question. If the starters had the game, what did resting Raphinha and then sending him on actually buy?

<!-- intro: a plain question answered by the chart -->
![Goal card for Raphinha's 68th-minute goal: Raphinha's pass into the right channel, Fermín López's return ball across the edge of the box, a left-footed first-time finish from about 15 metres](charts/07-goal-raphinha-1.png)
*Goal 3: Raphinha, 68'. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

It bought a goal he made for himself. Raphinha started the move with a pass into the right channel, Fermín López returned it across the edge of the area, and Raphinha finished with his left foot from about 15<!-- src: review/chart-data/07.json:shot_m (14.6) --> metres<!-- src: raw/incidents.json:goal[68].footballPassingNetworkAction (Raphinha pass, Fermín López pass isAssist, Raphinha goal left-foot) -->. A 0.15<!-- src: raw/shotmap.json:shotmap[Raphinha,68].xg (0.1457) --> chance. Twelve<!-- src: goal[68].time 68 minus substitution time 56 --> minutes after coming on.

The fourth goal was a tap-in from under two<!-- src: review/chart-data/08.json:shot_m (1.68) --> metres, and almost all of it was made by someone else. Pedri, Fariñas, Cubarsí, then Gerard Martín's long pass to Adeyemi on the left<!-- src: raw/incidents.json:goal[81].footballPassingNetworkAction[0..3] -->. Radu came out to meet him, a long way out: the goalkeeper was recorded about 22<!-- src: raw/incidents.json:goal[81].footballPassingNetworkAction[5].gkCoordinates.x=79 → (100-79)*1.05=22.1 m --> metres from his line. Adeyemi was already beyond him when he shot<!-- src: same action, playerCoordinates.x=88.5 > gkCoordinates.x=79 -->.

<!-- intro: the consequence first, then the chart that explains it -->
![Goal card for Raphinha's 81st-minute goal: Gerard Martín's long pass, Adeyemi's 19-metre carry past the advancing Radu, his shot across goal turned in by Raphinha from under two metres; xG 1.00](charts/08-goal-raphinha-2.png)
*Goal 4: Raphinha, 81'. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

His shot across goal is logged as the assist<!-- src: raw/incidents.json:goal[81].footballPassingNetworkAction[5].eventType=miss, isAssist=true -->, and Raphinha met it under two<!-- src: review/chart-data/08.json:shot_m (1.68) --> metres from the line. The chance was worth 0.997<!-- src: raw/shotmap.json:shotmap[Raphinha,81].xg (0.9971) -->. The xG belongs to Raphinha. Most of the goal belongs to Adeyemi.

Raphinha's night, then, in numbers: 34<!-- src: raw/lineups.json:home.Raphinha.minutesPlayed --> minutes, 17<!-- src: raw/lineups.json:home.Raphinha.touches --> touches, 8<!-- src: raw/lineups.json:home.Raphinha.accuratePass --> passes and all 8<!-- src: raw/lineups.json:home.Raphinha.totalPass --> completed, 3<!-- src: raw/lineups.json:home.Raphinha.totalShots --> shots, 2<!-- src: raw/lineups.json:home.Raphinha.goals --> goals, 1.19<!-- src: raw/lineups.json:home.Raphinha.expectedGoals (1.1851) --> xG, and the match's top rating, 8.4<!-- src: raw/meta.json:items[0].playerOfTheMatchRating -->.

<!-- intro: number first, then the chart -->
![Percentile pizza for Raphinha within Barcelona's 15 outfield players who played: top of the squad for goals, xG, xG on target, shots on target, rating and pass accuracy; bottom for touches, key passes and minutes](charts/09-raphinha-pizza.png)
*Raphinha against the rest of the Barça squad, raw match totals. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The honesty check belongs here. Against the 15<!-- src: review/chart-data/09.json:set (Barcelona outfield players with minutesPlayed>0) --> Barça outfield players who played, Raphinha ranks first for goals, xG and on-target xG, and near the bottom for touches and key passes. He did not run this match. He ended it. A ranking built on raw totals rewards the man who played 90<!-- src: full match length; Fermín López minutesPlayed=90 --> and punishes the man who played 34<!-- src: raw/lineups.json:home.Raphinha.minutesPlayed -->; Raphinha's beat the full-match men anyway.

Did the bench really outweigh the men it replaced, or does one striker's finishing flatter the whole group?

<!-- intro: a plain question answered by the chart -->
![Paired bars of xG plus xA for each starter taken off and the substitute who replaced him: Raphinha 1.19 against Jesus 0.10, Pedri 0.00 against Gavi 0.22, Olmo 0.01 against Gordon 0.69](charts/10-bench-impact.png)
*Starters off against substitutes on, xG plus xA with minutes played. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

One striker's finishing, mostly. Raphinha's 1.19<!-- src: review/chart-data/10.json:pairs[Raphinha].on_xg+on_xa (1.1851+0.0023) --> of xG plus xA dwarfs Gabriel Jesus's 0.10<!-- src: review/chart-data/10.json:pairs[Gabriel Jesus].off_xg+off_xa (0.0861+0.0143) --> from those 18<!-- src: raw/lineups.json:home.Gabriel Jesus.touches --> touches. That was the problem Flick solved at 56<!-- src: raw/incidents.json:substitution time=56 --> minutes. Every other substitute produced less than the starter he replaced, in far fewer minutes. Olmo's 0.01<!-- src: review/chart-data/10.json:pairs[Dani Olmo] (0.0111) --> against Gordon's 0.69<!-- src: review/chart-data/10.json:pairs[Anthony Gordon] (0.4748+0.2177) --> is a fair summary of 18<!-- src: raw/lineups.json:home.Dani Olmo.minutesPlayed --> minutes that began at 3-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal -->. From the 57th<!-- src: raw/incidents.json:goal[57].time --> minute on, Barça had 7<!-- src: raw/shotmap.json:shotmap[isHome,time>=57] count --> shots worth 2.23<!-- src: raw/shotmap.json:shotmap[isHome,time>=57] sum xg = 2.226 --> xG; Raphinha took 3<!-- src: raw/shotmap.json:shotmap[Raphinha] count --> of them, worth 1.19<!-- src: raw/shotmap.json:shotmap[isHome,time>=57] count=7, sum xg=2.226; Raphinha subset 3 shots, 1.185 -->.

## Adeyemi Did Lamine's Job And Everybody Else's, Except Score

Lamine's absence is usually measured by what Barça stop creating down the right. On Saturday the right side kept creating, because Adeyemi turned up with a full set of tools and one blunt one.

<!-- intro: what usually happens, then the chart showing this match was different -->
![Adeyemi against the next-best Barcelona player on ten metrics: first for key passes (6), big chances created (2), xA (0.48), carry distance and dribbles; level for shots, progressive carries and possession lost; second for xG behind Raphinha](charts/11-adeyemi.png)
*Karim Adeyemi against the best of the rest of the Barça squad. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Six<!-- src: raw/lineups.json:home.Karim Adeyemi.keyPass --> key passes, double the next man. Two<!-- src: raw/lineups.json:home.Karim Adeyemi.bigChanceCreated --> big chances created. 0.48<!-- src: raw/lineups.json:home.Karim Adeyemi.expectedAssists (0.4825) --> xA. Ten<!-- src: raw/lineups.json:home.Karim Adeyemi.progressiveBallCarriesCount --> progressive carries covering a total carry distance of 387<!-- src: raw/lineups.json:home.Karim Adeyemi.totalBallCarriesDistance (387.38) --> metres. And four<!-- src: raw/lineups.json:home.Karim Adeyemi.totalShots --> shots worth 1.13<!-- src: raw/lineups.json:home.Karim Adeyemi.expectedGoals (1.1257) --> xG with none on target<!-- src: raw/lineups.json:home.Karim Adeyemi.onTargetScoringAttempt=0 -->, including the best chance of the night after Raphinha's tap-in, a 0.58<!-- src: raw/shotmap.json:shotmap[Karim Adeyemi,90].xg (0.5816) --> in stoppage time that went over. He also lost the ball 19<!-- src: raw/lineups.json:home.Karim Adeyemi.possessionLostCtrl --> times. The 7.4<!-- src: raw/lineups.json:home.Karim Adeyemi.rating --> rating splits the difference between those two truths.

The number is fair; the way he earned it is the story.

Fermín López deserves the paragraph nobody will give him. Three<!-- src: raw/lineups.json:home.Fermín López.keyPass --> key passes, the assist for the third goal, 0.26<!-- src: raw/lineups.json:home.Fermín López.expectedAssists (0.2589) --> xA, 151<!-- src: raw/lineups.json:home.Fermín López.totalProgression (151.2) --> metres of ball progression, a full 90<!-- src: raw/lineups.json:home.Fermín López.minutesPlayed --> minutes, and a 7.6<!-- src: raw/lineups.json:home.Fermín López.rating -->. He was not the only one making things.

<!-- intro: one player in close-up, then the chart widening to the team -->
![Barcelona creators in three panels, xA, key passes and big chances created: Adeyemi first in all three, Fermín López second for xA and key passes; Joan García and Gerard Martín each with a big chance created](charts/12-creators.png)
*Who created for Barça: xA, key passes, big chances created. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Barça's five<!-- src: raw/statistics.json:statistics[ALL].bigChanceCreated.home --> big chances came from four creators: Adeyemi two, Fermín, Gerard Martín in his 18<!-- src: raw/lineups.json:home.Gerard Martín.minutesPlayed --> minutes, and Joan García<!-- src: raw/lineups.json:home.*.bigChanceCreated (Adeyemi 2, Fermín López 1, Gerard Martín 1, Joan García 1; sum 5) -->. A goalkeeper on that list is unusual enough to mention.

Two Barça players stand apart from everyone else on the pitch, one as creator and finisher, one as pure finisher. Adeyemi's 0.48<!-- src: raw/lineups.json:home.Karim Adeyemi.expectedAssists --> xA with 1.13<!-- src: raw/lineups.json:home.Karim Adeyemi.expectedGoals --> xG; Raphinha's 1.19<!-- src: raw/lineups.json:home.Raphinha.expectedGoals --> xG with almost nothing created<!-- src: raw/lineups.json:home.Raphinha.expectedAssists (0.0023) -->.

<!-- intro: number first, then the chart -->
![Scatter of xA against xG for every outfield player: Adeyemi alone top right, Raphinha top left, Gordon in the middle, Celta's Rueda and Moriba the best of the visitors](charts/13-creator-finisher.png)
*Creator against finisher, xA and xG per player, both teams. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Celta's most dangerous men were Rueda and Moriba, around 0.36<!-- src: raw/lineups.json:away.Javier Rueda.expectedGoals (0.3679); away.Ilaix Moriba.expectedGoals (0.3556) --> xG each. Both deserve better than this scoreline. Rueda had a 7.3<!-- src: raw/lineups.json:away.Javier Rueda.rating --> rating; Moriba made 6<!-- src: raw/lineups.json:away.Ilaix Moriba.totalTackle --> tackles and won 10<!-- src: raw/lineups.json:away.Ilaix Moriba.duelWon --> duels.

## Celta Won The Fights And Lost The Game

Here is the consequence before the cause. Barça won by three goals while losing the physical contest.

<!-- intro: the consequence first, then the chart that explains it -->
![Match statistics comparison: possession 64 to 36, xG 3.33 to 1.03, big chances 5 to 3, shots 21 to 8, on target 6 to 5, saves 4 to 2, corners 2 to 3, fouls 14 each](charts/14-match-statistics.png)
*Match statistics, normalised to the higher value in each row. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The headline numbers are Barça's: 64<!-- src: raw/statistics.json:statistics[ALL].ballPossession.home --> per cent of the ball, 21<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.home --> shots to 8<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.away -->, 3.33<!-- src: raw/statistics.json:statistics[ALL].expectedGoals.home --> xG to 1.03<!-- src: raw/statistics.json:statistics[ALL].expectedGoals.away -->. But Celta made 23<!-- src: raw/statistics.json:statistics[ALL].totalTackle.away --> tackles to Barça's 10<!-- src: raw/statistics.json:statistics[ALL].totalTackle.home -->, won 56<!-- src: raw/statistics.json:statistics[ALL].duelWonPercent.away --> per cent of the duels and 41<!-- src: raw/statistics.json:statistics[ALL].groundDuelsPercentage.away (41/70) --> of the 70<!-- src: raw/statistics.json:statistics[ALL].groundDuelsPercentage.awayTotal --> ground duels.

So where did the gap between those two pictures come from?

<!-- intro: a plain question answered by the chart -->
![Team performance radar: Barcelona larger on possession, xG, shots on target and pass accuracy; Celta larger on final third entries, tackles and duel win percentage](charts/15-team-radar.png)
*Team performance radar, each axis normalised to the higher team. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

It came from what each side did once it got forward. Celta actually entered the final third more often, 51<!-- src: raw/statistics.json:statistics[ALL].finalThirdEntries.away --> times to 38<!-- src: raw/statistics.json:statistics[ALL].finalThirdEntries.home -->, and in the second half the gap was 34<!-- src: raw/statistics.json:statistics[2ND].finalThirdEntries.away --> to 16<!-- src: raw/statistics.json:statistics[2ND].finalThirdEntries.home -->. But they arrived by long ball, completing 13<!-- src: raw/statistics.json:statistics[ALL].accurateLongBalls.away --> of 44<!-- src: raw/statistics.json:statistics[ALL].accurateLongBalls.awayTotal -->, and they touched the ball in Barça's box 12<!-- src: raw/statistics.json:statistics[ALL].touchesInOppBox.away --> times. Barça touched it in Celta's 39<!-- src: raw/statistics.json:statistics[ALL].touchesInOppBox.home --> times. Entries are a measure of territory. Touches in the box are a measure of threat.

Give Giráldez his due. After his three half-time changes the game's geography did shift. Celta's share of the ball rose from 31<!-- src: raw/statistics.json:statistics[1ST].ballPossession.away --> per cent to 41<!-- src: raw/statistics.json:statistics[2ND].ballPossession.away -->, their shots from 3<!-- src: raw/statistics.json:statistics[1ST].totalShotsOnGoal.away --> to 5<!-- src: raw/statistics.json:statistics[2ND].totalShotsOnGoal.away -->. What did not change was the quality: 0.51<!-- src: raw/statistics.json:statistics[1ST].expectedGoals.away --> xG before the break, 0.52<!-- src: raw/statistics.json:statistics[2ND].expectedGoals.away --> after it. More of the ball, the same threat, and a lot more space behind them for Adeyemi and Gordon to run into. Whether the changes or the scoreline opened that space, Celta paid for it. We have seen Barça sides punished for leaving those spaces open. Not this time.

A team rotated for a Champions League night usually plays it safer, with the ball spread through the middle and the risks kept for Tuesday. This one did not.

<!-- intro: what usually happens, then the chart showing this match was different -->
![Team heatmaps, both teams attacking upward: Barcelona's heaviest zone deep on the left through Cancelo and Eric García, with a second hot zone on the right; Celta's heaviest zone high on their right where Rueda played](charts/16-team-heatmaps.png)
*Team heatmaps from outfield players' heatmap points, all 90 minutes. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Barça's play leaned down the left, where Cancelo's 98<!-- src: raw/lineups.json:home.João Cancelo.touches --> touches and Eric García's 98<!-- src: raw/lineups.json:home.Eric García.touches --> lived. That is also where it got loose: Cancelo lost the ball 19<!-- src: raw/lineups.json:home.João Cancelo.possessionLostCtrl --> times and lost 12<!-- src: raw/lineups.json:home.João Cancelo.duelLost --> duels, and took a 6.2<!-- src: raw/lineups.json:home.João Cancelo.rating --> for it alongside his assist. Celta's heatmap points piled up high on their right, Rueda's side. Their threat came from where Barça's risk sat.

The shots tell the rest. Barça took 14<!-- src: raw/statistics.json:statistics[ALL].totalShotsInsideBox.home --> of their 21<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.home --> shots inside the box.

<!-- intro: number first, then the chart -->
![Shot map of both teams, circles sized by xG: Barcelona's 21 shots clustered in and around Celta's box, including Raphinha's near-certain finish on the line; Celta's 8 shots, with Swedberg's goal from close range](charts/17-shot-map.png)
*Shot map, both teams, circle area equal to xG. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Four of Barça's five best chances fell to Adeyemi and Gordon<!-- src: review/chart-data/17.json shots sorted by xg (home): Raphinha 0.997, Adeyemi 0.582, Gordon 0.393, Adeyemi 0.364, Adeyemi 0.157 -->. Neither scored any of them.

The goalkeepers tell a different story again. Joan García made 4<!-- src: raw/lineups.json:home.Joan García.saves --> saves and finished slightly ahead on goals prevented, 0.07<!-- src: raw/lineups.json:home.Joan García.goalsPrevented (0.0748) -->. Radu made 2<!-- src: raw/lineups.json:away.Ionuț Radu.saves --> and finished on minus 1.26<!-- src: raw/lineups.json:away.Ionuț Radu.goalsPrevented (-1.2554) -->, with a 5.8<!-- src: raw/lineups.json:away.Ionuț Radu.rating --> rating. The same audit runs across both teams.

<!-- intro: one player in close-up, then the chart widening to the team -->
![xG comparison card: xG 3.33 to 1.03, xGOT 2.74 to 1.07, big chances 5 to 3, big chances missed 3 each; by half, 0.96 to 0.51 then 2.37 to 0.52; goals minus xG plus 0.67 to minus 0.03](charts/18-xg-card.png)
*xG comparison by half, with goals minus xG. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

The audit on this one cuts both ways. Barça scored 0.67<!-- src: review/chart-data/18.json:halves[2] (4 - 3.33) --> more than their xG, but their xGOT, 2.74<!-- src: raw/statistics.json:statistics[ALL].expectedGoalsOnTarget.home -->, was lower than their xG: across 21<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.home --> shots, 14<!-- src: raw/statistics.json:statistics[ALL].shotsOffGoal.home --> of them off target, the placement cost them about 0.59<!-- src: xGOT 2.74 - xG 3.33 (raw/statistics.json ALL expectedGoalsOnTarget/expectedGoals home) -->. Gavi and Gordon placed two low-value shots superbly (0.06<!-- src: raw/shotmap.json:shotmap[Gavi,42].xg --> to 0.49<!-- src: raw/shotmap.json:shotmap[Gavi,42].xgot -->, 0.03<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,57].xg --> to 0.69<!-- src: raw/shotmap.json:shotmap[Anthony Gordon,57].xgot -->). The over-performance belongs to the goalkeeper: Barça scored 4<!-- src: raw/meta.json:items[0].homeScore --> from 2.74<!-- src: raw/statistics.json:statistics[ALL].expectedGoalsOnTarget.home --> xGOT, and Radu finished on minus 1.26<!-- src: raw/lineups.json:away.Ionuț Radu.goalsPrevented (-1.2554); 4 - 2.7446 = 1.2554 -->. Both sides missed three<!-- src: raw/statistics.json:statistics[ALL].bigChanceMissed.home/away (3 and 3) --> big chances. Barça simply made two more of them and turned the second half into 2.37<!-- src: raw/statistics.json:statistics[2ND].expectedGoals.home --> xG to 0.52<!-- src: raw/statistics.json:statistics[2ND].expectedGoals.away -->.

## The Goal At The End, And Pedri's Quiet Return

At 4-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal --> in the 89th<!-- src: raw/incidents.json:goal[89].time --> minute, Celta finally got one.

<!-- intro: the consequence first, then the chart that explains it -->
![Goal card for Swedberg's 89th-minute goal: Celta move through midfield, Swedberg carries and releases Rueda on the right, Joan García saves, Swedberg scores the rebound from about 16 metres; xG 0.10, xGOT 0.29](charts/19-goal-swedberg.png)
*Celta's goal: Williot Swedberg, 89'. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Javi Rodríguez and Moriba moved it through midfield, Swedberg carried and released Rueda, Joan García saved from Rueda and Swedberg followed in<!-- src: raw/incidents.json:goal[89].footballPassingNetworkAction (9 actions: Javi Rodríguez, Moriba, Swedberg, Rueda save, Swedberg goal) -->. The rebound was worth 0.10<!-- src: raw/shotmap.json:shotmap[Williot Swedberg,89].xg (0.0954) -->. None of Celta's three big chances went in<!-- src: raw/statistics.json:statistics[ALL].bigChanceScored.away=0 -->; this did. It was the ending a 45<!-- src: raw/lineups.json:away.Williot Swedberg.minutesPlayed -->-minute shift deserved: Swedberg also created two<!-- src: raw/lineups.json:away.Williot Swedberg.bigChanceCreated --> big chances and took Celta's best rating, 7.5<!-- src: raw/lineups.json:away.Williot Swedberg.rating -->.

It cost nothing in the table, but the last stretch was Celta's. The final momentum reading was their strongest of the night<!-- src: raw/momentum.json:graphPoints[minute=90.5].value=-72 (minimum of series) -->. Barça had switched off, which is understandable at 4-0<!-- src: raw/incidents.json:incidents[incidentType=goal] homeScore/awayScore after each goal --> and still worth noting three days before City.

Pedri was on the pitch for all of it. What did his 34<!-- src: raw/lineups.json:home.Pedri.minutesPlayed --> minutes look like?

<!-- intro: a plain question answered by the chart -->
![Per-90 matrix for Rodri, Gavi, Fermín López, Pedri and Olmo with minutes: Rodri highest for passing volume, accuracy and progression; Pedri high on recoveries, negative on progression and zero key passes; small samples flagged](charts/20-midfield-matrix.png)
*The midfield per 90 minutes, with minutes played. Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Quiet, and deep. Pedri completed 26<!-- src: raw/lineups.json:home.Pedri.accuratePass --> of 28<!-- src: raw/lineups.json:home.Pedri.totalPass --> passes, made 6<!-- src: raw/lineups.json:home.Pedri.ballRecovery --> recoveries, created nothing, and his average position, 36<!-- src: raw/averagePositions.json:home.Pedri.averageX (35.54) --> per cent of the way up the pitch, sat well behind Rodri's 48<!-- src: raw/averagePositions.json:home.Rodri.averageX (47.66) -->. His ball progression came out negative<!-- src: raw/lineups.json:home.Pedri.totalProgression (-20.7) -->. A 6.5<!-- src: raw/lineups.json:home.Pedri.rating --> rating. Thirty-four<!-- src: raw/lineups.json:home.Pedri.minutesPlayed --> minutes is a small sample and per-90 numbers inflate it. My reading, and I may be wrong: this was Pedri managing a lead and his own legs, which is exactly what a rest night is for. It was not Pedri deciding a game.

## So, Can Barça Afford To Rest Them?

What usually happens when Barça take Pedri, Raphinha and Lamine out of the starting XI? There is not enough of a sample to say. What happened here is easier to measure against what this team does every week.

<!-- intro: what usually happens, then the chart showing this match was the same -->
![This match against Barcelona's LaLiga 26/27 per-match average: goals 4 against 3.88, xG 3.33 against 3.24, shots 21 against 20.5, big chances 5 against 5.9, possession 64 against 68.6, shots against 8 against 7.3, goals against 1 against 1.13](charts/21-season-norm.png)
*This match against Barça's LaLiga per-match average (16 matches, this one included). Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

Almost to the decimal, this was a normal Barça league night. 3.33<!-- src: raw/statistics.json:statistics[ALL].expectedGoals.home --> xG against a season average of 3.24<!-- src: raw/team-2817-standings+seasonStatistics+squad.json:season.expectedGoals/matches (51.7822/16=3.236) -->. 21<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.home --> shots against 20.5<!-- src: season.shots/matches (328/16) -->. Four<!-- src: raw/meta.json:items[0].homeScore --> goals against 3.88<!-- src: season.goalsScored/matches (62/16) -->. Possession a little lower, 64<!-- src: raw/statistics.json:statistics[ALL].ballPossession.home --> against 68.6<!-- src: season.averageBallPossession (68.625) -->, and Celta got slightly more shots, 8<!-- src: raw/statistics.json:statistics[ALL].totalShotsOnGoal.away --> against a 7.3<!-- src: season.shotsAgainst/matches (116/16=7.25, half-up) --> average. One match does not prove depth. It does show that the rotated XI did not drop the level.

That is why the table reads 45<!-- src: raw/team-2817-standings+seasonStatistics+squad.json:standings.rows[FC Barcelona].points --> points from 16<!-- src: standings.rows[FC Barcelona].matches --> matches, 15<!-- src: standings.rows[FC Barcelona].wins --> wins, nine<!-- src: 45-36 --> clear of Real Madrid on 36<!-- src: standings.rows[Real Madrid].points; gap 45-36=9 -->, who have played one game fewer<!-- src: standings.rows[Real Madrid].matches=15 -->.

<!-- intro: number first, then the chart -->
![Score card: Barcelona 4-1 Celta Vigo at Spotify Camp Nou, half-time 1-0; Barcelona xG 3.33, 21 shots, 5 big chances, 2 corners](charts/22-score-card.png)
*Barcelona 4-1 Celta Vigo, LaLiga 26/27, 5 Dec 2026.*<!-- src: raw/meta.json:items[0] homeScore/awayScore, season, date -->

So, the answer. Yes, Barça can rest Pedri and Raphinha three days before Manchester City and still win comfortably, but be precise about who made it comfortable. The rotated XI made the chances, held the ball, scored the first two and matched the season's numbers almost exactly; Adeyemi did Lamine's creative work down the right, Rodri ran the middle, Gavi and Gordon scored what the model said they should not. What the rest bought was 56<!-- src: raw/incidents.json:substitution time=56 (minutes before both came on) --> minutes of Pedri's and Raphinha's legs, and what Raphinha's 34<!-- src: raw/lineups.json:home.Raphinha.minutesPlayed --> bought was the finishing the starters lacked. The bill was small: a late goal, a soft last ten minutes, a Pedri cameo that created nothing.

You keep Adeyemi on that right side on Tuesday. You ask Rodri, or Pedri, to do for ninety minutes against City what Rodri did for seventy-two<!-- src: raw/lineups.json:home.Rodri.minutesPlayed --> against Celta. And we will need Raphinha for a lot longer than thirty-four<!-- src: raw/lineups.json:home.Raphinha.minutesPlayed --> minutes.

Then Málaga away on Saturday<!-- src: raw/team-2817-lastMatches+nextMatches+squad.json:nextMatches[id=16462535].startTime 2026-12-12T17:30:00Z -->, and the question gets asked all over again.
