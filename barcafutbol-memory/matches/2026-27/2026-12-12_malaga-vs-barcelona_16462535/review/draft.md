---
title: "Barca win 6-0 at Málaga. Six goals from seven big chances, and a 15-minute spell the scoreline forgets"
standfirst: "Fermín twice, Raphinha from the spot, Gabriel Jesus twice off the bench and Adeyemi to finish it. What the 0-6 says, what it hides, and who it flatters"
meta_title: "Málaga 0-6 Barça: six goals from seven big chances"
meta_description: "Málaga 0-6 Barcelona match review: 4.41 xG to 1.00, a bench that scored twice, Adeyemi's 9.6 and the spell after the hour the scoreline forgets."
slug: malaga-0-6-barcelona-match-review
date: 2026-12-13
author: Dev Das
structure: THE LEDGER
tags:
  - "Match review"
  - "LaLiga"
  - "Málaga vs Barca"
  - "Karim Adeyemi"
  - "Fermín López"
  - "Gabriel Jesus"
  - "Gerard Martín"
  - "Dani Olmo"
  - "Raphinha"
  - "Alejandro Balde"
  - "Hansi Flick"
---
<!--
TRACE CONVENTIONS (hidden). Every raw file is a get-dataset-items response; item = items[0]. Barcelona = AWAY side.
ST[P].KEY.b|m   = raw/review/statistics-incidents-lineups.json:items[0].statistics[period=P].groups[].statisticsItems[key=KEY].awayValue (b, Barcelona) | homeValue (m, Málaga)
LU.b|m.NAME.K   = raw/review/statistics-incidents-lineups.json:items[0].lineups.<away|home>.players[player.name=NAME].statistics.K
LU.missing      = ...lineups.<side>.missingPlayers[]
INC.goal[MIN]   = ...incidents[incidentType=goal,time=MIN] (player, assist1, footballPassingNetworkAction with xg/xgot)
INC.sub[MIN] / INC.card[MIN]
SM[NAME,MIN].F  = raw/review/shotmap-momentum-averagePositions-bestPlayers.json:items[0].shotmap[player.name=NAME,time=MIN].F
MOM             = same file .momentum.graphPoints (raw positive = Málaga; chart negated)
AP.b|m.NAME.X|Y = same file .averagePositions.<away|home>[player.name=NAME].averageX|averageY
META.F          = raw/review/meta.json:items[0].F
TBL.NAME.F      = raw/review/team-2817-postmatch-noSquad.json:items[0].standings.tables[0].rows[team.name=NAME].F
NEXT[i]         = raw/review/team-2817-postmatch-noSquad.json:items[0].nextMatches[i]
CD NN.F         = review/chart-data/NN.json (each states its raw source and formula); derived figures computed in review/chart-lib/build_charts.py
SWEEP #         = review/sweep.md item (all SNIPPET status)
-->

# Barca win 6-0 at Málaga. Six goals from seven big chances, and a 15-minute spell the scoreline forgets

**Standfirst:** Fermín twice, Raphinha from the spot, Gabriel Jesus twice off the bench and Adeyemi to finish it. What the 0-6 says, what it hides, and who it flatters

---

Start with what the scoreline says, because on this occasion it says a lot. Málaga 0, Barcelona 6<!-- src: META.homeScore=0, awayScore=6 -->. Away from home, three goals before half-time and three in the last 15 minutes<!-- src: META.homeScoreHalftime 0, awayScoreHalftime 3; INC.goal 76, 80, 85 (>= 76' = last 15 minutes of 90) -->, against the side rooted to the bottom of LaLiga with five points from 16 games<!-- src: TBL.Málaga CF position=20, points=5, matches=16 -->. It takes Barça to 48 points from 17 matches, 11 clear of Real Madrid, who have played one game fewer<!-- src: TBL.FC Barcelona points=48, matches=17; TBL.Real Madrid points=37, matches=16; 48-37=11 -->.

Sixteen wins in 17 league games<!-- src: TBL.FC Barcelona wins=16, draws=0, losses=1, matches=17 -->.

That is the headline column of the ledger, and nobody at La Rosaleda would argue with it. But a 0-6 is also the kind of result that stops people looking. It smooths over a second half that was not as one-way as the first, a bench that did more than a bench should, a goalkeeper at the other end who will not enjoy the replay, and one player of ours whose numbers say something different from his two goals.

So let us read the ledger line by line.

## Six From Seven: What 4.41 xG Actually Bought

The number first. Barça carved out seven big chances and buried six of them<!-- src: ST[ALL].bigChanceCreated.b=7; bigChanceScored.b=6; bigChanceMissed.b=1 -->. Their 21 shots were worth 4.41 expected goals; Málaga's seven were worth 1.00<!-- src: ST[ALL].totalShotsOnGoal b=21 m=7; expectedGoals b=4.41 m=1.00 -->.

<!-- intro: the number first, then the chart that carries it -->
![xG comparison card, Barcelona against Málaga: xG 4.41 to 1.00, xG on target 4.18 to 0.41, big chances 7 to 3, big chances missed 1 to 3, shots 21 to 7, shots on target 12 to 2, shots inside the box 15 to 4, woodwork 0 to 1; by half 2.38 to 0.29 and 2.04 to 0.71; goals minus xG +1.59 and -1.00](charts/01-xg-card.png)
*xG comparison. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

The honest reading starts with the gap between six and 4.41. Barça scored 1.59 goals more than their chances were worth<!-- src: CD 01 halves "Goals minus xG" +1.59 = 6 - 4.41 -->. That is finishing above the chances, and a model would expect fewer than six goals from this night most of the time. But it is not a fluke either. Twelve shots on target from 21, and 4.18 xG on target<!-- src: ST[ALL].shotsOnGoal.b=12; expectedGoalsOnTarget.b=4.18 -->: the shots that reached the goal were good shots, well struck. Málaga's goalkeeper made five saves and still conceded 1.82 goals more than an average keeper would have been expected to<!-- src: ST[ALL].goalkeeperSaves.m=5; goalsPrevented.m=-1.8241 (LU.m.Alfonso Herrero.goalsPrevented=-1.8241) -->. That is a column on his side of the ledger, not ours.

Málaga's column reads the other way. Three big chances, none scored, one shot against the woodwork, and 0.41 xG on target from 1.00 xG<!-- src: ST[ALL].bigChanceCreated.m=3, bigChanceScored.m=0, bigChanceMissed.m=3, hitWoodwork.m=1, expectedGoalsOnTarget.m=0.41 -->. A side that makes three big chances usually scores one of them. Málaga did not.

Where did Barça's shots come from? Almost all from one place.

<!-- intro: a plain question, answered by the chart -->
![Shot map of both teams, circles sized by xG: Barcelona's 21 shots cluster in and around Málaga's penalty area with six gold-ringed goals all inside the box; Málaga's seven shots are spread around Barcelona's area](charts/03-shot-map.png)
*Shot map, both teams. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Fifteen of the 21 came from inside the box, and all six goals did<!-- src: ST[ALL].totalShotsInsideBox.b=15; goal coordinates SM[*].playerCoordinates x<=11.5 inside the area, CD 03.shots (goal=true) -->. The 41 touches in Málaga's penalty area against their 14 in ours<!-- src: ST[ALL].touchesInOppBox b=41 m=14 --> say the same thing from a different angle: Barça lived in the box. Six of the seven big chances were scored because six of them were close enough to be scored. The finishing was good. The chance creation was better.

## Three Before the Break: The First-Half Column

The consequence first: by half-time Barça had 2.38 xG to Málaga's 0.29 and a three-goal lead<!-- src: ST[1ST].expectedGoals b=2.38 m=0.29; META half-time 0-3 -->. Here is how they built it.

<!-- intro: the consequence first, then the chart that explains it -->
![Cumulative xG race: Barcelona's line climbs in steps through both halves to 4.41 with six goal markers, Málaga's stays near zero until a jump after the hour and finishes at 1.00](charts/02-xg-race.png)
*Cumulative xG race. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

The first goal came at 15 minutes and it was the most Barça goal of the night<!-- src: INC.goal[15] -->. Rodri, Koundé and Rodri again moved the ball across the edge of the box, Gerard Martín crossed from the left, and Raphinha's header flashed across the face of goal instead of towards the net<!-- src: INC.goal[15].footballPassingNetworkAction: Rodri pass, Koundé pass, Rodri pass, Gerard Martín cross, Raphinha eventType=miss isAssist=true, Fermín goal -->. Fermín López pounced first from about eight metres out<!-- src: INC.goal[15] goal playerCoordinates x=7.6,y=52.8 -> hypot((7.6)*1.05,(2.8)*0.68)=8.2 m; CD 06.shot_m -->. A miss that became an assist.

![Goal card for Fermín López's 15th-minute goal: Rodri and Koundé's passes across the edge of the box, Gerard Martín's cross from the left, Raphinha's header across goal and Fermín's right-foot finish from about eight metres, xG 0.55 and xG on target 0.74](charts/06-goal-fermin-15.png)
*Goal 1, Fermín López 15'. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

<!-- intro: a plain question, answered by the chart -->
And the second? It came 18 minutes later, and it started on the other side<!-- src: INC.goal[33]; 33-15=18 -->. Olmo and Koundé worked it on the right, Rodri switched it to Gerard Martín on the left, and Martín's pass from the left of the box found Fermín's head about five metres out<!-- src: INC.goal[33].footballPassingNetworkAction: Olmo pass, Koundé pass, Olmo pass, Rodri pass (to x=10.5,y=30.9), Gerard Martín pass isAssist, Fermín goal bodyPart=head at x=4.8 -> 5.4 m; CD 07.shot_m -->. Two goals, both from Martín's side, both finished by a midfielder arriving where a centre-forward usually stands.

![Goal card for Fermín López's 33rd-minute header: Olmo and Koundé on the right, Rodri's switch to Gerard Martín, Martín's pass from the left of the box and Fermín's header from about five metres, xG 0.52 and xG on target 0.88](charts/07-goal-fermin-33.png)
*Goal 2, Fermín López 33'. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

<!-- intro: the number first -->
The biggest single chance of the night was the one that needed no build-up at all: 0.79 xG<!-- src: SM[Raphinha,45].xg=0.7884, max xg over all shots in SM (next 0.649 Adeyemi 83') -->. The third goal came in the fourth minute of first-half stoppage time, a penalty, which Raphinha put away low<!-- src: INC.goal[45] addedTime=4, incidentClass=penalty, player Raphinha; SM[Raphinha,45].goalMouthLocation=low-left -->. Alfonso Herrero had been booked two minutes earlier<!-- src: INC.card[45] addedTime=2, player Alfonso Herrero, reason Foul -->.

![Goal card for Raphinha's penalty in the fourth minute of first-half stoppage time, left foot, low, xG 0.79 and xG on target 0.85](charts/08-goal-raphinha-pen.png)
*Goal 3, Raphinha 45+4' (penalty). Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

At that point the game was settled: three goals before the break, and 0.29 xG for Málaga at the other end. What the first half adds to the ledger is control: 471 Barça passes to Málaga's 113 before the interval, and 11 shots to three<!-- src: ST[1ST].passes b=471 m=113; totalShotsOnGoal b=11 m=3 -->.

The second half did not undo any of that. Rodri did not come out for it; Marc Bernal did, and completed 60 of his 62 passes<!-- src: INC.sub[46] Marc Bernal for Rodri; LU.b.Marc Bernal accuratePass=60 totalPass=62, minutesPlayed=45 -->. Barça kept the same 80% of the ball after the break and added 2.04 xG to Málaga's 0.71<!-- src: ST[2ND].ballPossession b=80; ST[2ND].expectedGoals b=2.04 m=0.71 -->. Ten shots to four<!-- src: ST[2ND].totalShotsOnGoal b=10 m=4 -->. On paper, a second half almost as one-sided as the first.

On the pitch it had a different texture, and that is the next line of the ledger.

## The Spell the Scoreline Forgets

Here is the line the 0-6 erases.

In a rout you expect the losing side to fade. Málaga did the opposite for about a quarter of an hour.

<!-- intro: what usually happens in this kind of match, then the chart that shows this one was different -->
![Match momentum by minute: Barcelona's bars dominate both halves, with a cluster of Málaga bars between the hour and the 70th minute peaking at the 64th minute; goal markers for Fermín 15' and 33', Raphinha 45+4', Jesus 76' and 80', Adeyemi 85'](charts/04-momentum.png)
*Match momentum. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Of the 92 minute-by-minute momentum readings, 83 favoured Barça<!-- src: CD 04.derived n_points=92, positive_barca=83 -->. Seven of the other nine came after half-time, and Málaga's strongest came in the 64th minute<!-- src: CD 04.derived first_half_points=46, first_half_positive=44 -> 2 first-half Málaga/zero readings, 7 after; peak_malaga minute 64 -->. That was the spell of Adrián Niño's chance, a 0.56 xG shot that came back off the post in the 63rd minute<!-- src: SM[Adrián Niño,63] shotType=post, xg=0.561, situation=fast-break -->, and of David Larrubia's shot four minutes later that Joan García saved<!-- src: SM[David Larrubia,67] shotType=save, xg=0.032, xgot=0.336 -->.

Between the 63rd and 78th minutes, Málaga created 0.71 of their 1.00 xG<!-- src: SM isHome=true shots at 63 (0.561), 67 (0.032), 78 (0.014), 78 (0.108) sum=0.715; CD 02.malaga_55_to_78=0.7145 (no Málaga shots between 55 and 62) -->.

At 0-3 it cost nothing. Against a side with a striker in form, that spell is probably a goal, and the next question is whether a 1-3 changes the night. Joan García's two saves and his 0.41 goals prevented belong in our column<!-- src: LU.b.Joan García.saves=2, goalsPrevented=0.4149 -->, and so does the fact that Málaga's chances came mostly from fast breaks<!-- src: SM isHome=true situation=fast-break: 3' Chupete, 41' Lorenzo, 63' Niño, 67' Larrubia (4 of 7) -->. Four of their seven shots began that way. When Barça lose the ball high, the space behind is real.

There is a second sign in the data that Málaga were aiming at that space. They were caught offside seven times, five of them after the break<!-- src: ST[ALL].offsides m=7; ST[2ND].offsides m=5; ST[1ST].offsides m=2 -->. A side that runs in behind a high line will be flagged often, and it only needs to time one run right. Flick's back line held its nerve and its position. You would want it tested against a better finisher before calling it solved.

Málaga also made 26 tackles to Barça's 15<!-- src: ST[ALL].totalTackle m=26 b=15 -->, one of the few counts of the night they won.

<!-- intro: one number (tackles) in close-up, then the chart that widens to the whole team -->
![Team performance radar, each axis normalised to the higher team: Barcelona ahead on possession 80 to 20, shots on target 12 to 2, xG 4.41 to 1, final third entries 63 to 26, duel win 57 to 43 and pass accuracy 94.3 to 74.8; Málaga ahead on tackles 26 to 15](charts/14-team-radar.png)
*Team performance radar. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

That tackle count is not a sign of Málaga winning the ball often. It is a sign of how often they had to try. A team with 20% possession spends the night defending<!-- src: ST[ALL].ballPossession m=20 -->, and the tackle column fills up whether the tackles help or not.

## Pinned to Their Box: The Shape of the Night

On the team sheets, Barça were listed in a 4-3-3 and Málaga in a 4-4-2<!-- src: META.awayFormation 4-3-3, homeFormation 4-4-2 -->. In reality, Flick's side stretched the pitch from touchline to touchline.

<!-- intro: the coach's set-up in prose, then the shape -->
![Average positions on two vertical pitches: Barcelona with Adeyemi wide on the right touchline, Gordon and later Cancelo wide on the left, Fermín and Raphinha between them; Málaga's back line deep with the midfield four close in front](charts/12-average-positions.png)
*Average positions. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Adeyemi held the right touchline<!-- src: AP.b.Karim Adeyemi.Y=19.6 (low Y = right), X=67.4 -->. Anthony Gordon held the left until the 58th minute, and João Cancelo took over that lane when he came on<!-- src: AP.b.Anthony Gordon.Y=79.3; AP.b.João Cancelo.Y=86.8, X=63.6; INC.sub[58] Gordon off, Cancelo on for Fermín -->. Fermín started from midfield, his average position barely past halfway, and arrived late; Raphinha sat higher, between the lines. Behind them Gerard Martín's average position sat on the left of midfield and Koundé's on the right<!-- src: AP.b.Gerard Martín X=43.3,Y=78.6; AP.b.Jules Koundé X=43.9,Y=20.9 -->: full-backs who were really part of the circulation.

What does 80% of the ball look like over 90 minutes?

![Match statistics comparison bars, Barcelona against Málaga: possession 80 to 20, xG 4.41 to 1.00, big chances 7 to 3, total shots 21 to 7, shots on target 12 to 2, goalkeeper saves 2 to 5, passes 897 to 214, touches in the box 41 to 14, tackles 15 to 26, fouls 6 to 15](charts/13-match-statistics.png)
*Match statistics. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

It looks like eight hundred and ninety-seven passes to 214<!-- src: ST[ALL].passes b=897 m=214 -->. Pau Cubarsí completed 110 of his 112 and Koundé 94 of 98<!-- src: LU.b.Pau Cubarsí accuratePass=110 totalPass=112; LU.b.Jules Koundé 94/98 -->. Málaga's goalkeeper completed eight of his 23<!-- src: LU.m.Alfonso Herrero accuratePass=8 totalPass=23 -->, a line that tells you how quickly every Málaga possession went long and came back. Málaga committed 15 fouls to Barça's six and took four yellow cards<!-- src: ST[ALL].fouls m=15 b=6; yellowCards m=4 b=0 -->. That is the ledger of a team chasing shadows.

## The 58th Minute: A Bench That Scored the Second Half

The consequence first again. After 58 minutes Flick took off Fermín, Gordon and Eric García and sent on Cancelo, Gabriel Jesus and Alejandro Balde together<!-- src: INC.sub[58] x3: Cancelo for Fermín López, Gabriel Jesus for Anthony Gordon, Alejandro Balde for Eric García -->. Those three then had a hand in each of the last three goals.

![Goal timeline with substitution rail: Barcelona's step line rises at 15, 33 and 45+4 minutes, then at 76, 80 and 85; substitutions marked below, including the triple Barcelona change at 58 minutes and Málaga's changes at 46, 55, 72 and 79](charts/05-goal-timeline.png)
*Goal timeline. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

<!-- intro: the consequence first -->
0-4, and the substitutes made it. The fourth, in the 76th minute, came from the change. Cubarsí, Koundé and Gerard Martín moved it across the back, Balde played Cancelo in down the left, and Cancelo crossed for Jesus to finish from about eight metres<!-- src: INC.goal[76].footballPassingNetworkAction: Cubarsí pass, Koundé pass, Gerard Martín pass, Balde ball-movement + pass, Cancelo cross isAssist, Gabriel Jesus goal at x=5.5,y=57.9 -> 7.9 m; CD 09.shot_m -->.

![Goal card for Gabriel Jesus's 76th-minute goal: passes across the back from Cubarsí, Koundé and Gerard Martín, Balde to Cancelo on the left, Cancelo's cross and Jesus's right-foot finish from about eight metres, xG 0.38 and xG on target 0.63](charts/09-goal-jesus-76.png)
*Goal 4, Gabriel Jesus 76'. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

<!-- intro: one player in close-up -->
Adeyemi had spent the night on the right touchline, and the fifth, four minutes later, came from exactly there<!-- src: INC.goal[80]; 80-76=4; AP.b.Karim Adeyemi.Y=19.6 -->. Marc Bernal found Olmo, Olmo released Adeyemi, and Adeyemi ran in and squared it for Jesus about nine metres out<!-- src: INC.goal[80].footballPassingNetworkAction: Marc Bernal pass, Dani Olmo pass, Adeyemi ball-movement, Adeyemi pass isAssist, Jesus goal at x=8.4,y=51.2 -> 8.9 m; CD 10.shot_m -->.

![Goal card for Gabriel Jesus's 80th-minute goal: Bernal to Olmo, Olmo releasing Adeyemi on the right, Adeyemi's square pass and Jesus's right-foot finish from about nine metres, xG 0.30 and xG on target 0.61](charts/10-goal-jesus-80.png)
*Goal 5, Gabriel Jesus 80'. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

<!-- intro: what usually happens, then this one -->
Most sides five goals to the good ease off the throttle. Barça kept their foot down, and the sixth, at 85 minutes, came back down the left. Cubarsí, Gerard Martín, Balde and Cancelo worked it up that side, and Balde's pass found Adeyemi, who finished from about 14 metres<!-- src: INC.goal[85].footballPassingNetworkAction: Cubarsí pass, Gerard Martín pass, Balde pass, Cancelo pass, Balde ball-movement + pass isAssist, Adeyemi goal left-foot at x=8.2,y=33.6 -> 14.0 m; CD 11.shot_m -->. Two minutes earlier Adeyemi's 0.65 xG chance had been blocked off the line<!-- src: SM[Karim Adeyemi,83] shotType=blocked-off-line, xg=0.649 -->.

![Goal card for Karim Adeyemi's 85th-minute goal: Cubarsí, Gerard Martín, Balde and Cancelo on the left, Balde's pass and Adeyemi's left-foot finish from about 14 metres, xG 0.30 and xG on target 0.19](charts/11-goal-adeyemi-85.png)
*Goal 6, Karim Adeyemi 85'. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Count the substitutes' contribution and it is two goals and two assists in 32 minutes<!-- src: CD 18 subs_goals=2 (Jesus), subs_assists=2 (Cancelo 76', Balde 85'); LU.b minutesPlayed 32 for Cancelo, Balde, Jesus -->. Jesus had four shots and 0.91 xG<!-- src: LU.b.Gabriel Jesus totalShots=4, expectedGoals=0.91 (0.9136) -->. Balde completed six of eight dribbles and earned the highest rating of the three, 8.7<!-- src: LU.b.Alejandro Balde wonContest=6 totalContest=8 rating=8.7; Jesus 8.4, Cancelo 7.4 -->. Cancelo made three key passes<!-- src: LU.b.João Cancelo keyPass=3 -->.

Who did Flick's bench replace, and what did they bring compared with the men who went off?

<!-- intro: a plain question, answered by the chart -->
![Bench impact bars, xG plus xA for each Barcelona starter taken off against the substitute who replaced him: Rodri 0.12 and Bernal 0.02, Eric García 0.02 and Balde 0.13, Gordon 0.22 and Jesus 0.92, Fermín 1.24 and Cancelo 0.17, Raphinha 0.94 and Gavi 0.01](charts/18-bench-impact.png)
*What came off, what came on. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

The read here needs care, because the comparison is not like for like. Fermín's 1.24 came in 58 minutes; Cancelo's 0.17 came in 32 from the left flank, not as a goalscoring midfielder<!-- src: CD 18 pairs: Fermín off_xg+off_xa=1.2188+0.0207... see CD 18; Fermín 58', Cancelo 32' -->. Jesus for Gordon is the clean one: 0.92 xG plus xA from the substitute against 0.22 from the starter<!-- src: CD 18 pairs Gordon 0.0573+0.1652 ≈ 0.22; Jesus 0.9136+0.0074 ≈ 0.92 -->. Jesus scored twice in half an hour. At 0-3 the pressure was off. It is still two goals.

## Adeyemi's Night, and Martín's Left Side

Flick, speaking to Movistar after the game in comments carried by the Associated Press, put it simply: "Karim today, his speed is unbelievable."<!-- quote: SWEEP #1 (AP via Fox Sports, SNIPPET) https://www.foxsports.com/articles/soccer/barcelona-scoring-machine-routs-malaga-60-psg-wins-derby-with-help-of-teenager-ndjantou --> Speed is what catches the eye. The numbers find the rest.

<!-- intro: a quote, tested by the chart -->
![Percentile pizza for Karim Adeyemi against Barcelona's 15 outfield players who played: goals plus assists 2, xA 0.52, key passes 5, dribbles completed 6, progressive carries 8, duels won 9, xG 0.95, big chances created 1, match rating 9.6](charts/15-adeyemi-pizza.png)
*Karim Adeyemi, 90 minutes. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

A goal and an assist<!-- src: LU.b.Karim Adeyemi goals=1, goalAssist=1 -->. Five key passes and 0.52 xA, the most xA of anyone on the pitch<!-- src: LU.b.Karim Adeyemi keyPass=5, expectedAssists=0.52238; max over all players with minutes (CD 16 xA; LU.m max 0.30 Chupete) -->. Six of nine dribbles completed (joint highest with Balde), and eight progressive carries and nine duels won, the most in the Barça side<!-- src: LU.b.Karim Adeyemi wonContest=6/totalContest=9, progressiveBallCarriesCount=8, duelWon=9; CD 15 percentiles 93/97/97; Balde also 6 dribbles (tie) -->. A 9.6 rating<!-- src: LU.b.Karim Adeyemi rating=9.6; META.playerOfTheMatch Karim Adeyemi 9.6 -->. These are rankings against team-mates in one match, not season percentiles, and the sample is 15 players<!-- src: CD 15.set n=15 -->. Against his team-mates he is first or close to it on almost every measure.

He did not do it alone. Who else made the chances?

<!-- intro: one player in close-up, then the chart that widens to the team -->
![Barcelona creators in three panels: expected assists led by Adeyemi 0.52 and Gerard Martín 0.44, key passes led by Gerard Martín 6 and Adeyemi 5, big chances created one each for Adeyemi, Gerard Martín, Cancelo, Balde, Olmo and Raphinha](charts/16-creators.png)
*Who created for Barça. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Gerard Martín had six key passes and 0.44 xA from left-back, plus the assist for Fermín's header<!-- src: LU.b.Gerard Martín keyPass=6 expectedAssists=0.44 goalAssist=1; INC.goal[33].assist1 -->. Between them, Adeyemi and Martín produced 11 of Barça's 22 key passes and 52% of their xA<!-- src: CD 16 team_keyPass_sum=22, 5+6=11; adeyemi_martin_share_of_team_xA=0.5181 -->. The attack came from the two flanks, one man on each side.

The audit on Martín is that he also lost the ball 11 times<!-- src: LU.b.Gerard Martín possessionLostCtrl=11 -->, which is the cost of a full-back trying the difficult pass this often. Against Málaga it was a good trade.

<!-- intro: the number first, then the chart -->
![Creator versus finisher scatter, expected assists against expected goals for every player: Fermín López high on xG at 1.22 with almost no xA, Karim Adeyemi far right at 0.52 xA and high at 0.95 xG, Gerard Martín far right on xA with no xG, Gabriel Jesus and Raphinha high on xG, Adrián Niño the highest Málaga player on xG](charts/17-creator-finisher.png)
*Creator versus finisher. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Fermín had the most xG on the pitch, 1.22 from five shots<!-- src: LU.b.Fermín López expectedGoals=1.22 (1.2188), totalShots=5 -->. Adeyemi was the only player above 0.3 for both xG and xA<!-- src: CD 17 players: Adeyemi xa 0.522 xg 0.949; no other player with both xa > 0.3 and xg > 0.3 -->.

## What the Scoreline Flatters, and What It Punishes

Now the players the result treats unfairly, in both directions.

Fermín first, because the two goals will carry the headlines. He won two of his 11 duels and lost the ball ten times in 58 minutes<!-- src: LU.b.Fermín López duelWon=2, duelLost=9 (2/11), possessionLostCtrl=10, minutesPlayed=58 -->. Those are not good numbers for a midfielder, and the goals do not cancel them. What they show is a player whose job tonight was to arrive in the box. He did that twice, and the rest of his game was secondary to it.

Dani Olmo is the opposite case: no goal, no assist, and the most complete game of anyone in a Barça shirt.

<!-- intro: one player in close-up (Olmo), then the chart that widens to the whole midfield -->
![Midfield per-90 matrix for Rodri 45 minutes, Bernal 45, Olmo 90, Fermín 58 and Gavi 16: passes, pass accuracy, opposition-half passes, recoveries, tackles, duels won, shots, xA and possession lost per 90](charts/19-midfield-matrix.png)
*The midfield, per 90. Málaga 0-6 Barcelona, LaLiga 26/27, round 16, 12 Dec 2026.*

Olmo had 141 touches, more than anyone on the pitch, completed 113 of his 116 passes, made three tackles, won eight of his 11 duels and took five shots<!-- src: LU.b.Dani Olmo touches=141 (max across both lineups), accuratePass=113 totalPass=116, totalTackle=3, duelWon=8 duelLost=3, totalShots=5 -->. He touched the fifth goal too, releasing Adeyemi<!-- src: INC.goal[80] Dani Olmo pass before Adeyemi -->. Rodri played only the first half, with 78 of 81 passes completed and both of his tackles won<!-- src: LU.b.Rodri minutesPlayed=45, accuratePass=78 totalPass=81, totalTackle=2 wonTackle=2; INC.sub[46] Bernal for Rodri -->, before Bernal replaced him at the break. Gavi's 16 minutes are too few to read in per-90 form.

Anthony Gordon is the one the result punishes from our side. Fifty-eight minutes, two shots worth 0.06 xG, but four tackles and seven duels won out of 11<!-- src: LU.b.Anthony Gordon minutesPlayed=58, totalShots=2, expectedGoals=0.06 (0.0573), totalTackle=4, duelWon=7 duelLost=4 -->. On a night of six goals his work without the ball will be forgotten. It should not be, though he also lost the ball 14 times, more than Fermín, so the audit cuts both ways.

On Málaga's side, Juan Berrocal made six tackles, the most on the pitch<!-- src: LU.m.Juan Berrocal totalTackle=6 (max across both lineups) -->. And Herrero, whose rating will read 4.4 and whose goals-prevented figure reads worse than any other on the night<!-- src: LU.m.Alfonso Herrero rating=4.4, goalsPrevented=-1.8241 -->, also made five saves<!-- src: LU.m.Alfonso Herrero saves=5 -->. The audit on him: goals prevented already allows for how well each shot was struck, and Barça's 4.18 xG on target against six goals still leaves him 1.82 short. Over 12 shots on target in one match that number is noisy. It is not a verdict on a single save.

## The Last Line of the Ledger

So: was it deserved?

Yes, without much argument. Barça had 80% of the ball, 4.41 xG, 12 shots on target and a lead by the 15th minute<!-- src: ST[ALL].ballPossession b=80, expectedGoals b=4.41, shotsOnGoal b=12; INC.goal[15] -->. The finishing ran above the chances, by about a goal and a half, and Málaga's three big chances brought them nothing. Both of those are true and neither changes the result.

![Score card: Málaga 0-6 Barcelona, La Rosaleda, half-time 0-3, Fermín 15' and 33', Raphinha 45+4' penalty, Jesus 76' and 80', Adeyemi 85'; Barcelona xG 4.41, 21 shots, 7 big chances, 80% possession](charts/20-score-card.png)
*Málaga 0-6 Barcelona. LaLiga 26/27, round 16, 12 Dec 2026.*

What the ledger adds is the small print. A spell after the hour when Málaga created most of their chances, the best of them, Niño's shot off the post, on the break at 0-3<!-- src: see "The Spell" section traces -->. A midfielder who scored twice and lost most of his duels. A bench that did more than the starters it replaced in two of five cases<!-- src: CD 18 pairs: Balde 0.13 > Eric García 0.02; Jesus 0.92 > Gordon 0.22; other three subs lower -->. Flick was quoted in the Spanish-language press after the game as saying, in translation, that Barça are "putting pressure on Madrid and Atlético, but the road is long"<!-- quote: SWEEP #4, La Prensa headline (EFE), SNIPPET, translation of «Ponemos presión sobre Madrid y Atlético, pero el camino es largo» https://www.prensa.com/deportes/flick-ponemos-presion-sobre-madrid-y-atletico-pero-el-camino-es-largo/ -->. That is the coach's version of the same ledger.

Next is Real Zaragoza away in the Copa del Rey on Tuesday, then Real Sociedad at home in LaLiga on Saturday<!-- src: NEXT[0] Real Zaragoza v FC Barcelona, Copa del Rey, startTime 2026-12-15T20:00:00Z (Tuesday 21:00 CET); NEXT[1] FC Barcelona v Real Sociedad, LaLiga round 17, 2026-12-19T20:00:00Z (Saturday) -->. Lamine Yamal, Pedri, Frenkie de Jong and Andreas Christensen were all missing here<!-- src: LU.away.missingPlayers includes Lamine Yamal, Pedri, Frenkie de Jong, Andreas Christensen -->, and a cup tie on the road is where the bench's evening becomes an argument for starts. You give Jesus the shirt in Zaragoza. You give Balde the left side. You keep Adeyemi on the right and see whether Zaragoza can stop what Málaga could not.

Six goals in the bank, then, and thoroughly earned. Just read the small print before you hang it in a frame.
