# Fermín López has 14 goal involvements in 934 LaLiga minutes. The chances behind them say Barça's No. 7 is very good, and running hot

**Standfirst:** Eight goals, six assists, a 9.6 against Alavés and the opener against Manchester City — the season of a No. 10 who lives in the right half-space, measured against his own dressing room and audited honestly

<!-- DATA NOTE: season figures are LaLiga 26/27 to 5 Dec 2026 (raw/season-career-ratings.json, raw/identity-heatmap-rest.json, raw/profile.json; comparison set raw/barca-squad-season-stats.json; Alavés raw/match-16421091-incidents.json). The City paragraph cites matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/data.json. Derived figures: derived.json, computed by chart-lib/build.py (per 90 = value / minutes x 90). -->

Thirty-four minutes into Barcelona against Manchester City<!-- src: City data.json:incidents[goal,34].scorer=Fermín López -->, the one player in the team who has spent this autumn arriving in the box at exactly the right second did it again. Fermín López headed the opener<!-- src: City data.json:incidents[type=goal,minute=34].scoreAfter=1-0; buildUp[0].bodyPart=head -->, City equalised through Erling Haaland on 73 minutes<!-- src: City data.json:incidents[goal,73] -->, and Raphinha won it 2-1 on 78<!-- src: City data.json:incidents[goal,78].scorer=Raphinha, assist=Dani Olmo; match.score 2-1 -->. Fermín was withdrawn on 84 minutes<!-- src: City data.json:incidents[substitution,84] in=Alejandro Balde out=Fermín López --> with a 7.3 match rating<!-- src: City data.json:players[Fermín López].rating=7.3 -->.

A goal against City in December would be a headline for most players. For him it is the latest line in a pattern.

Everything else in this piece runs to Celta at home on 5 December<!-- src: raw/season-career-ratings.json:seasonRatings[eventId=16462494].startTimestamp=1796500800 (2026-12-05 20:00 UTC) -->, the last LaLiga game in the data. That is enough to see the shape of his season, and enough to see where it will have to change.

## Fourteen Goal Involvements in 934 LaLiga Minutes, After a Summer Lost to Surgery

Fermín is 23<!-- src: raw/profile.json:items[0].age=23 -->, wears the No. 7<!-- src: raw/profile.json:items[0].shirtNumber=7 -->, and is listed as an attacking and central midfielder<!-- src: raw/profile.json:items[0].positions=["AM","MC"] -->. He is under contract until 30 June 2031<!-- src: raw/profile.json:items[0].contractUntil=2031-06-30 -->, and his estimated market value is €113m<!-- src: raw/profile.json:items[0].marketValue=113000000 EUR -->. Those are the facts on the card. The football is better than the card.

In LaLiga he has 8 goals and 6 assists<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.goals=8, assists=6 --> from 13 appearances, 11 of them starts<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.appearances=13, matchesStarted=11 -->, in 934 minutes<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.minutesPlayed=934 -->. That is 1.35 goals plus assists per 90<!-- src: derived.json:laliga2627_per90.goalsAssistsSum=1.349 (14/934*90) -->. His average match rating is 7.60<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.rating=7.6 -->, and the eight goals already equal his best LaLiga tally, the 8 he scored in 23/24<!-- src: raw/season-career-ratings.json:careerStatistics[23/24 LaLiga].goals=8 --> across 1,451 minutes<!-- src: raw/season-career-ratings.json:careerStatistics[23/24 LaLiga].minutesPlayed=1451 -->.

Why now is simple. This is the season after the worst summer of his career. A fractured fifth metatarsal in his right foot in May required surgery and cost him the World Cup, as Ara and the club's medical update reported at the time, and he later told Catalunya Ràdio, in an interview reported by 3Cat, that it had been the worst summer of his life. He came back with a new shirt number — the club's official 2026/27 squad-number list moved him from 16 to 7 — and a new job description.

The form line is not smooth, and it should not be read as if it were.

![Fermín López's match rating in each of his 13 LaLiga appearances in 2026/27, peaking at 9.6 against Alavés](charts/01-season-form.png)
*Thirteen LaLiga games, thirteen ratings: three peaks above 8.5, three troughs below 7. LaLiga 26/27, data to 5 Dec 2026.*

Three games carry the line up: 8.6 at Elche in his first league game of the season<!-- src: raw/season-career-ratings.json:seasonRatings[16416311].rating=8.6 -->, 8.9 at Valencia<!-- src: raw/season-career-ratings.json:seasonRatings[16416325].rating=8.9 -->, and 9.6 against Alavés<!-- src: raw/season-career-ratings.json:seasonRatings[16421091].rating=9.6 -->. Then 8.3 in the 2-1 win at Atlético Madrid on 8 November<!-- src: raw/season-career-ratings.json:seasonRatings[16421101].rating=8.3; event score Atlético Madrid 1-2 FC Barcelona; 2026-11-08 -->. The troughs matter as much: 6.2 at Sevilla<!-- src: raw/season-career-ratings.json:seasonRatings[16416349].rating=6.2 -->, 6.6 at Levante<!-- src: raw/season-career-ratings.json:seasonRatings[16416329].rating=6.6 --> and 6.4 in the 2-1 home defeat to Real Madrid<!-- src: raw/season-career-ratings.json:seasonRatings[16421080].rating=6.4; event FC Barcelona 1-2 Real Madrid -->. He is a player of big nights and quiet ones, and the big nights have been very big.

## A No. 10 Who Lives on Lamine's Side

On paper he is a central or attacking midfielder. His touches say something more precise.

![Season heatmap of Fermín López in LaLiga 2026/27, concentrated in the right half-space between the centre circle and the box](charts/02-heatmap.png)
*Where his touches happened across 13 LaLiga matches. Barcelona attack upward; lanes split the pitch width into thirds.*

His busiest zone is the right half-space, just inside the opposition half, bleeding towards the edge of the box. Half of his touch weight, 50.4%<!-- src: derived.json:heatmap.right_lane_y_lt_33.3=50.4 (sum of counts with y<33.3 / 815) -->, falls in the right-hand third of the pitch's width. The central lane takes 31.9%<!-- src: derived.json:heatmap.central_lane=31.9 --> and the left only 17.7%<!-- src: derived.json:heatmap.left_lane_y_ge_66.7=17.7 -->. By depth, 40.1% of his activity is in the final third<!-- src: derived.json:heatmap.final_third_x_ge_66.7=40.1 -->, 47.4% in the middle third<!-- src: derived.json:heatmap.middle_third=47.4 --> and just 12.5% in his own third<!-- src: derived.json:heatmap.defensive_third=12.5 -->.

So the No. 10 is really a right-sided No. 8 with a licence to finish. He plays inside Lamine Yamal's touchline, close enough to combine, far enough infield to run beyond. One caveat on the method: these are touch locations, not a positional map, and they count where the ball was, not where he stood when Barcelona did not have it.

Fermín himself has a view on this. In a summer interview with Ara he said he still considers attacking midfield his best position, while saying he was open to playing as a false nine. The data agrees with the first half of that sentence. Before City, SPORT reported, via Barça Universal, that Flick was considering him as a false right winger who would step inside. The heatmap suggests that is less a new idea than a description of what he already does.

## Club and Country, and Four LaLiga Seasons

He has had a full autumn — with an asterisk for the red card we will come to.

![Fermín López's 2026/27 minutes, appearances, goals, assists and average rating in LaLiga, the Champions League and the Nations League](charts/03-competitions.png)
*2026/27 to 5 December: LaLiga, Champions League and Nations League with Spain.*

LaLiga is where the weight is. In the Champions League he has 5 appearances, 3 of them starts<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 UEFA Champions League].appearances=5, matchesStarted=3 -->, 324 minutes<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 UCL].minutesPlayed=324 -->, one goal and two assists<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 UCL].goals=1, assists=2 --> and a 7.06 average<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 UCL].rating=7.06 -->, all before City. For Spain in the Nations League he has played 226 minutes over 5 appearances<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 UEFA Nations League, Spain].minutesPlayed=226, appearances=5 --> without a goal or an assist<!-- src: raw/season-career-ratings.json:careerStatistics[26/27 Nations League].goals=0, assists=0 -->. For Barcelona, all competitions in the data, it adds up to 9 goals and 8 assists in 1,258 minutes<!-- src: derived.json:club2627_totals goals=9, assists=8, minutesPlayed=1258 (LaLiga + UCL) -->.

The more revealing comparison is with himself.

![Goals plus assists per 90 against expected goals plus expected assists per 90 in each of Fermín López's four LaLiga seasons](charts/04-four-seasons.png)
*Per 90, LaLiga only: what he produced against what his chances were worth.*

His output has gone from 0.50 goals plus assists per 90 in 23/24<!-- src: derived.json:laliga_four_seasons[23/24].ga_per90=0.496 -->, to 0.79 in 24/25<!-- src: derived.json:laliga_four_seasons[24/25].ga_per90=0.789 -->, 0.75 last season<!-- src: derived.json:laliga_four_seasons[25/26].ga_per90=0.751 -->, and now 1.35<!-- src: derived.json:laliga_four_seasons[26/27].ga_per90=1.349 -->. It is up 80% in a year<!-- src: derived: 1.349/0.751 = 1.796 (ga_per90 26/27 over 25/26) -->.

The chances tell a calmer story. Expected goals plus expected assists per 90 has climbed from 0.57 last season<!-- src: derived.json:laliga_four_seasons[25/26].xgxa_per90=0.574 --> to 0.69<!-- src: derived.json:laliga_four_seasons[26/27].xgxa_per90=0.692 -->. That is a recovery rather than a breakthrough: back to roughly his 24/25 level of 0.71<!-- src: derived.json:laliga_four_seasons[24/25].xgxa_per90=0.713 --> after last season's dip. A step, not a leap.

The gap between the two is where this season lives.

![Goals minus expected goals and assists minus expected assists for each of Fermín López's LaLiga seasons](charts/05-finishing-audit.png)
*Actual minus expected, per LaLiga season. Above zero means beating the model.*

This season he is 3.38 goals ahead of his expected goals<!-- src: derived.json:goals_minus_xg=3.38 (8 - 4.6151) --> and 3.44 assists ahead of his expected assists<!-- src: derived.json:assists_minus_xa=3.44 (6 - 2.5620859) -->. Last season was the mirror image in front of goal: 0.98 goals below expected<!-- src: derived.json:laliga_four_seasons[25/26].g_minus_xg=-0.98 (6 - 6.9835) -->, with only the assists running ahead, by 4.53<!-- src: derived.json:laliga_four_seasons[25/26].a_minus_xa=4.53 (9 - 4.47029896) -->. His shot conversion has gone from 8.8% in 25/26<!-- src: raw/season-career-ratings.json:careerStatistics[25/26 LaLiga].goalConversionPercentage=8.8235 --> to 26.7%<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.goalConversionPercentage=26.6667 -->: 8 goals from 30 shots<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.totalShots=30 -->, 16 of them on target<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.shotsOnTarget=16 -->.

There is good finishing in that — all eight goals came from inside the box<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.goalsFromInsideTheBox=8 -->, four with each foot<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.leftFootGoals=4, rightFootGoals=4 -->. There is also a hot streak in it. A model does not know how well a player strikes a ball, but over 30 shots<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.totalShots=30 --> it is a better guide to next season than the conversion rate is.

## Fermín Against Barça's Own Attack

A full LaLiga comparison table was not readable in this data pull, so the benchmark here is closer to home and, frankly, harder: his own team-mates. The set is every player in our pull of eleven Barcelona attacking and central players with at least 450 LaLiga minutes — Lamine Yamal, Raphinha, Pedri, Anthony Gordon, Rodri, Karim Adeyemi, Dani Olmo and Marc Bernal, making nine with Fermín<!-- src: raw/barca-squad-season-stats.json: 11 players pulled; minutesPlayed >= 450 for 9 -->. Gavi and Frenkie de Jong fall below the threshold<!-- src: raw/barca-squad-season-stats.json:Gavi minutesPlayed=261; Frenkie de Jong minutesPlayed=298 -->. Gabriel Jesus, Roony Bardghji and Òscar Gistau were not in the pull<!-- src: raw/team-2817-squad.json lists them (F); not in raw/barca-squad-season-stats.json. Also not pulled: Hamza Abdelkarim, Jesse Bisiwu, Brian Fariñas -->. Every figure is per 90; each percentile is the share of the other eight he beats.

![Percentile pizza of Fermín López per 90 against eight Barcelona team-mates with at least 450 LaLiga minutes in 2026/27](charts/06-pizza.png)
*Per 90 percentile within nine Barcelona attacking and central players with 450+ LaLiga minutes. Set: Lamine, Raphinha, Pedri, Gordon, Rodri, Adeyemi, Olmo, Bernal.*

Three numbers put him near the top of the dressing room, and one of them is not about the ball going into the net. He ranks third of nine for goals per 90, at 0.77<!-- src: derived.json:pizza[goals].per90=0.77, rank=3 -->, behind Raphinha and Lamine<!-- src: derived.json:set_per90 Raphinha goals=1.69, Lamine Yamal goals=0.87 -->. He is third for assists per 90 too, at 0.58<!-- src: derived.json:pizza[assists].per90=0.58, rank=3 -->. And he is second for possession won in the attacking third, at 0.87 per 90<!-- src: derived.json:pizza[possessionWonAttThird].per90=0.867 (9/934*90), rank=2 -->, behind only Lamine<!-- src: derived.json:set_per90 Lamine Yamal possessionWonAttThird=0.946 --> — though Olmo, Adeyemi and Pedri are all on 0.86<!-- src: raw/barca-squad-season-stats.json possessionWonAttThird/minutes*90: Olmo 5/525=0.857, Adeyemi 6/630=0.857, Pedri 11/1150=0.861 -->, so it is a near tie built on nine regains<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.possessionWonAttThird=9 -->.

That last one is the Flick number. In a side that presses high, the attacking midfielder who wins the ball back near the opposition box is worth more than his assists suggest.

The rest is more ordinary. He is fourth for expected goals per 90 (0.44<!-- src: derived.json:pizza[expectedGoals].per90=0.44, rank=4 -->), fourth for expected assists (0.25<!-- src: derived.json:pizza[expectedAssists].per90=0.25, rank=4 -->) and fourth for big chances created (0.96<!-- src: derived.json:pizza[bigChancesCreated].per90=0.96, rank=4 -->). He sits sixth of nine for shots (2.89<!-- src: derived.json:pizza[totalShots].per90=2.89, rank=6 -->) and for accurate final-third passes (13.97<!-- src: derived.json:pizza[accurateFinalThirdPasses].per90=13.97, rank=6 -->). Against a dressing room that holds Lamine and Raphinha, sitting mid-table on volume and top three on output tells the hot-streak story again, just in a different way.

A quick note on the method, because it cuts both ways. Nine players is a small set, and it mixes wingers, attacking midfielders and deeper midfielders. Being fourth for xG behind Raphinha, Adeyemi and Lamine<!-- src: derived.json:set_per90 expectedGoals Raphinha=1.2447, Karim Adeyemi=0.9105, Lamine Yamal=0.72 --> is hardly a weakness for a midfielder. Against LaLiga's attacking midfielders as a group, these percentiles would look different.

The comparison that matters most for selection is narrower still.

![Per 90 comparison of Fermín López and Dani Olmo in LaLiga 2026/27 across ten attacking and defensive metrics](charts/07-fermin-vs-olmo.png)
*Fermín v Olmo, per 90, LaLiga 26/27. Fermín 934 minutes, Olmo 525.*

Fermín against Dani Olmo gives you two different players for one shirt. Olmo creates more: 0.43 expected assists per 90 to Fermín's 0.25<!-- src: raw/barca-squad-season-stats.json → derived.json:set_per90 Dani Olmo expectedAssists=0.43; Fermín 0.247 -->, 3.77 key passes to 2.51<!-- src: derived.json:set_per90 Dani Olmo keyPasses=3.771; Fermín 2.505 -->, and nearly twice the accurate final-third passes, at 26.4 to 14.0<!-- src: chart-data/07: Olmo 26.4, Fermín 13.972 -->. Fermín arrives more: 0.77 goals per 90 to Olmo's 0.34<!-- src: chart-data/07: fermin 0.771, olmo 0.343 -->, 0.44 xG to 0.32<!-- src: chart-data/07: fermin 0.4447, olmo 0.316 (4.6151/934*90; 1.842/525*90) -->, and slightly more touches in the box, at 5.30 to 4.97<!-- src: chart-data/07: fermin 5.3, olmo 4.971 -->. Olmo actually shoots more often, 3.60 times per 90 to 2.89<!-- src: chart-data/07: olmo 3.6 (21/525*90), fermin 2.891 (30/934*90) -->, but Fermín's shots are worth more: 0.15 expected goals each against Olmo's 0.09<!-- src: raw/barca-squad-season-stats.json: Fermín 4.6151/30=0.154; Olmo 1.842/21=0.088 -->. Olmo's 525 minutes<!-- src: raw/barca-squad-season-stats.json:Dani Olmo minutesPlayed=525 --> form a smaller sample, which is worth remembering before anyone declares the debate settled. Fichajes.net had Olmo back in the side in September; El Gol Digital had Fermín in front by October — and the numbers explain why: Flick is choosing between a passer and a runner.

## Barcelona 6-1 Alavés: The Half That Explains Him

If you want one evening that explains the profile, take Alavés at home<!-- src: raw/match-16421091-incidents.json:items[0] id=16421091, date=2026-10-31, FC Barcelona 6-1 Deportivo Alavés, round 11 -->. His 9.6 rating is the highest of his league season<!-- src: raw/season-career-ratings.json:seasonRatings[16421091].rating=9.6 (max of 13) -->, and the reason is visible in the first 45 minutes.

![Fermín López's goal, two assists, interception and pre-assist pass in Barcelona's 6-1 win over Alavés, plotted on the pitch](charts/08-alaves-actions.png)
*Barcelona 6-1 Alavés, LaLiga 26/27 round 11, 31 Oct 2026. Barcelona attack left to right.*

On 8 minutes he received high on the left side of the box and slid the ball across for Raphinha to score: 1-0<!-- src: raw/match-16421091-incidents.json:incidents[goal,time=8] scorer Raphinha, assist1 Fermín López; Fermín pass from x91.7,y72.6 to x94.2,y48.3 -->. On 23 minutes he popped up on the other side, in the right channel of the box, when Lamine's pass arrived, and he finished from a tight angle: 2-0<!-- src: raw/match-16421091-incidents.json:incidents[goal,time=23] scorer Fermín López, assist1 Lamine Yamal; shot from x96.2,y30.4 -->. That chance was worth 0.05 expected goals<!-- src: raw/match-16421091-incidents.json:incidents[goal,23].footballPassingNetworkAction[goal].xg=0.0534 -->, capturing the hot streak in a single frame.

On 41 minutes he intercepted the ball just past halfway<!-- src: raw/match-16421091-incidents.json:incidents[goal,41].footballPassingNetworkAction[0] eventType=interception, x=54 --> and played Raphinha in for 3-0<!-- src: raw/match-16421091-incidents.json:incidents[goal,41] scorer Raphinha, assist1 Fermín López -->. That is the hunger to win the ball back, turned directly into a goal. And in first-half stoppage time his pass on the right found João Cancelo, who set up Lamine for 4-0<!-- src: raw/match-16421091-incidents.json:incidents[goal,time=45,addedTime=1] scorer Lamine Yamal, assist1 João Cancelo; Fermín pass x84,y25.1 to x85.1,y40.6 -->.

A goal, two assists, a steal and a pre-assist, all before half-time, across both sides of the box.

Barcelona went in 4-0 up<!-- src: raw/match-16421091-incidents.json:incidents[period HT] homeScore=4, awayScore=0 --> and finished 6-1<!-- src: raw/match-16421091-incidents.json:items[0].homeScore=6, awayScore=1 -->. Credit to Alavés's Mariano Díaz for the consolation on 84 minutes<!-- src: raw/match-16421091-incidents.json:incidents[goal,84] scorer Mariano Díaz -->, and spare a thought for Antonio Sivera, beaten six times in the Alavés goal<!-- src: raw/match-16421091-incidents.json:goalkeeper on all six Barcelona goals = Antonio Sivera -->.

## Hot Finishing, Lost Balls and a Red Card

The comforting part comes first.

![Fermín López's home and away LaLiga numbers in 2026/27: goals plus assists, key passes and shots per 90, rating, pass and long-ball accuracy](charts/09-home-away.png)
*Home v away, LaLiga 26/27. Exactly 467 minutes each.*

The split is unusually clean: 467 minutes at home and 467 away<!-- src: raw/season-career-ratings.json:seasonStatistics.splits.home.minutesPlayed=467, away.minutesPlayed=467 -->. He has actually been more productive on the road — 1.54 goals plus assists per 90 away against 1.16 at home<!-- src: derived.json:splits.away.ga_per90=1.542, home.ga_per90=1.156 -->, and a 7.65 rating away against 7.56<!-- src: raw/season-career-ratings.json:splits.away.rating=7.65, home.rating=7.5571 -->. The one red flag is his long passing away from home: 33.3% of his long balls found a team-mate away<!-- src: raw/season-career-ratings.json:splits.away.accurateLongBallsPercentage=33.33 (4/12) -->, against 84.6% at home<!-- src: raw/season-career-ratings.json:splits.home.accurateLongBallsPercentage=84.62 (11/13) -->. That is 4 from 12<!-- src: raw/season-career-ratings.json:splits.away.accurateLongBalls=4, totalLongBalls=12 -->, a small sample, but worth watching for a player whose listed strengths include long balls<!-- src: raw/profile.json:items[0].strengths includes "Long balls" -->.

Now the costs.

![Possession lost per 90, pass accuracy and ball recoveries per 90 for nine Barcelona attacking and central players with 450+ LaLiga minutes](charts/10-the-cost.png)
*Ball losses, pass accuracy and recoveries, LaLiga 26/27. Sorted by possession lost per 90.*

He loses the ball 13.9 times per 90<!-- src: derived.json:laliga2627_per90.possessionLost=13.876 (144/934*90) -->, third-most of the nine, behind Lamine and Adeyemi<!-- src: derived.json:fermin_rank_possessionLost_most=3; set_per90 Lamine 22.63, Adeyemi 15.57 -->. His pass accuracy of 85.8%<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.accuratePassesPercentage=85.83 --> ranks sixth<!-- src: derived.json:fermin_rank_passPct_highest=6 -->, and his 2.79 ball recoveries per 90<!-- src: derived.json:laliga2627_per90.ballRecovery=2.794 --> sit with the wide forwards, nowhere near Pedri's 7.83<!-- src: derived.json:set_per90 Pedri ballRecovery=7.83 --> or Rodri's 6.22<!-- src: derived.json:set_per90 Rodri ballRecovery=6.22 -->. He wins 44.8% of his duels<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.totalDuelsWonPercentage=44.83 -->, has been dispossessed 17 times<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.dispossessed=17 --> and has committed 24 fouls<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.fouls=24 -->.

Some of that is the job. A player who tries the forward pass and the run into the box will lose the ball more than one who recycles it. Some of it is not.

The discipline is the part that cost him. He has four yellow cards and a red in LaLiga<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.yellowCards=4, directRedCards=1 -->. The red came from the bench against Villarreal on 22 November, after he had been substituted, for protesting to the fourth official, as Goal reported, and it brought a two-match domestic ban, which stood after the Competition Committee rejected the club's appeal, according to SI. His match list shows the gap: after Villarreal<!-- src: raw/season-career-ratings.json:seasonRatings[16421113] 2026-11-22 --> his next LaLiga game was Celta on 5 December<!-- src: raw/identity-heatmap-rest.json:lastMatches — after 16421113 the next LaLiga match listed is 16462494, 2026-12-05 -->, with only the Champions League trip to Sabah in between<!-- src: raw/identity-heatmap-rest.json:lastMatches id=16939014, 2026-11-25, Sabah FK 1-4 FC Barcelona -->. It cost him two league games, both of which Barcelona won without him.

His one error leading to a goal<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.errorLeadToGoal=1 --> belongs here too, in fairness. And one more lens, from a different kind of number.

![Fermín López's five attribute scores now, last year and two years ago, against the average midfielder](charts/11-attributes.png)
*Attribute scores out of 100: now, last year and two years ago, with the average midfielder for reference.*

The attribute scores sketch the same player from a different angle. Creativity has climbed from 58 two years ago to 75 last year and 83 now<!-- src: raw/profile.json:attributes.playerAttributeOverviews creativity yearShift2=58, yearShift1=75, yearShift0=83 -->; technical from 57 to 69 to 77<!-- src: raw/profile.json:attributes technical 57, 69, 77 -->. Tactical sits at 51<!-- src: raw/profile.json:attributes tactical yearShift0=51 --> and defending at 35<!-- src: raw/profile.json:attributes defending yearShift0=35 -->, below the average midfielder's 41<!-- src: raw/profile.json:attributes.averageAttributeOverviews defending=41 -->. It is a composite score, built on the same event data, so treat it as a summary rather than independent evidence. But the summary agrees: the attacking game has grown every year; the defensive one has not been asked to.

## Lamine's Partner, Raphinha's Supplier, Olmo's Rival

Picture the attack as a map of what each player's chances are worth.

![Expected goals per 90 against expected assists per 90 for nine Barcelona attacking and central players with 450+ LaLiga minutes](charts/12-creator-finisher.png)
*xG per 90 against xA per 90, nine Barcelona attacking and central players with 450+ LaLiga minutes, LaLiga 26/27.*

Raphinha is the finisher, on 1.24 xG per 90<!-- src: raw/barca-squad-season-stats.json Raphinha expectedGoals 15.4488/1117*90=1.2447 -->. Lamine and Olmo are the creators, on 0.44 and 0.43 xA per 90<!-- src: derived.json:set_per90 Lamine expectedAssists=0.44, Olmo 0.43 -->. Rodri creates little of either, as a controller should, and Pedri barely shoots (0.06 xG per 90), though his 0.24 xA per 90 is almost level with Fermín's 0.25. Fermín is in between: 0.44 xG and 0.25 xA per 90<!-- src: derived.json:laliga2627_per90.expectedGoals=0.4447 (4.6151/934*90), expectedAssists=0.2469 -->, neither a pure finisher nor a pure creator.

That balance is his fit. With Lamine on the right touchline he becomes the second runner, the man arriving in the box when Lamine's pass comes in, which is exactly how the second goal against Alavés was made. With Raphinha he becomes a supplier — both of his assists in that game went to the Brazilian<!-- src: raw/match-16421091-incidents.json:incidents[goal 8, goal 41] assist1 Fermín López, scorer Raphinha -->. And behind him sit the set's two leading ball-winners, Pedri and Rodri, on 7.83 and 6.22 recoveries per 90<!-- src: derived.json:set_per90 Pedri ballRecovery=7.826, Rodri 6.224 (ranks 1-2 of 9) -->: the cover that makes his 13.9 losses per 90<!-- src: derived.json:laliga2627_per90.possessionLost=13.876 --> affordable.

Who he is not is Olmo. If Barcelona need a No. 10 to unpick a low block with passes, Olmo's numbers make the stronger case. If they need someone to break a game open by arriving, Fermín's do. Against City, Flick's answer was both. Fermín and Olmo started together<!-- src: City data.json:players[Fermín López].starter=true; players[Dani Olmo].starter=true -->; Fermín scored the first goal and Olmo made the winner<!-- src: City data.json:incidents[goal,78].assist=Dani Olmo -->. My reading, and I may be wrong, is that the best answer to the Olmo question is not to ask it every week.

## The Finishing, the Olmo Question and a Contract to 2031

Three things to watch.

The first is the finishing. A 26.7% conversion rate<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.goalConversionPercentage=26.67 --> is more than three times last season's 8.8%<!-- src: raw/season-career-ratings.json:careerStatistics[25/26 LaLiga].goalConversionPercentage=8.82 -->, and it will not hold. What should hold is the 0.69 expected goals plus assists per 90<!-- src: derived.json:laliga2627_per90.xg_plus_xa=0.692 -->, up from 0.57 last season<!-- src: derived.json:laliga_four_seasons[25/26].xgxa_per90=0.574 --> and close to his 24/25 level<!-- src: derived.json:laliga_four_seasons[24/25].xgxa_per90=0.713 -->. If he keeps arriving in those spaces, the goals will keep coming, just not quite at this rate. Expect a cooler January and do not panic when it arrives.

The second is the role. Flick has a passer and a runner for one position, and SPORT's pre-City report had him considering Fermín wider, as a right-sided midfielder stepping inside. The heatmap says that is where he already lives. The question is whether Flick trusts him to defend that flank when the ball is lost, because that remains the weakest part of his game in this data.

The third is the long view. His contract runs to 2031<!-- src: raw/profile.json:items[0].contractUntil=2031-06-30 -->. Two summers ago, Flick said, as Grada3 reported, that he was convinced Fermín would stay. In that summer interview with Ara he also said he wants to win the Champions League with Barça. On the evidence of 8 December, he intends to be right in the middle of that attempt.

Thirty-four minutes against City<!-- src: City data.json:incidents[goal,34] -->. Fourteen goal involvements in 934 LaLiga minutes<!-- src: raw/season-career-ratings.json:seasonStatistics.statistics.goalsAssistsSum=14, minutesPlayed=934 -->. Some of it is luck, and most of it is not.
