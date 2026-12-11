# Thom van Bergen wins the ball back like almost no striker in six feeder leagues. Barca's No.9 problem has a name to watch in Groningen

**Standfirst:** One senior specialist striker, a winger turning 30 doing the scoring, and a 22-year-old in the north of the Netherlands who recovers the ball 5.48 times every 90 minutes — a scout report that audits its own numbers

<!-- DATA NOTE: all figures from raw/ (pulled 10 Dec 2026, see raw/runs.md) and derived.json (computed by chart-lib/derive.py; formulas in derived.json.formulas). Pool = 133 strikers (positionsDetailed contains ST, or position F with no detail) with 600+ league minutes in the Eredivisie, Primeira Liga, Belgian Pro League, Austrian Bundesliga, Swiss Super League and Danish Superliga 2026/27, read from 90 club playerStatistics files raw/*-teamstats-*.json. Percentile = (others below + 0.5 x others tied) / 132 x 100. Barça injury flag from matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/lineups-headToHeadMatches.json. Press: sweep.md. -->

On Monday Raphinha turns 30<!-- src: raw/team-2817-squad.json:squad[Raphinha].dateOfBirthTimestamp -> 1996-12-14 -->. He will do it as Barça's top scorer by a distance: 21 LaLiga goals<!-- src: raw/team-2817-playerStatistics-laliga.json:playerStatistics[831005].statistics.goals=21 --> in 1,117 minutes<!-- src: same .minutesPlayed=1117 -->, four of them penalties<!-- src: same .penaltyGoals=4 -->, from 15.45 xG<!-- src: same .expectedGoals=15.4488 -->. That is 21 of the 59 league goals credited to Barça players this season<!-- src: derived.json:barca_laliga_goals_by_players=59 (sum of goals over raw/team-2817-playerStatistics-laliga.json); raphinha_share_of_player_goals_pct=35.6 -->, more than a third.

He is not, on the squad sheet, a centre-forward. He is a left winger who also carries the ST tag<!-- src: raw/team-2817-squad.json:squad[Raphinha].positionsDetailed=["LW","ST"] -->. And the day before his birthday, in the north of the Netherlands, a 22-year-old who carries the same tag is expected to lead the line for FC Groningen against Feyenoord<!-- src: raw/player-1413536-career-ratings-lastMatches.json:lastMatches[-1] FC Groningen v Feyenoord, 2026-12-13T13:30:00Z, round 16, notstarted -->.

Nobody has linked Thom van Bergen with Barcelona, and this piece does not either. Instead, it asks a different question: if you screened every regular striker in six of Europe's best feeder leagues for the profile Hansi Flick's football needs — a No.9 who presses, arrives in the box and shoots — who comes out the other end?

## The Need: One Specialist No.9, and a Winger Turning 30

Four players in Barça's squad are listed as strikers<!-- src: derived.json:barca_st_listed (4 entries; raw/team-2817-squad.json positionsDetailed contains ST) -->. Raphinha is one. Gabriel Jesus is the only senior specialist: 29<!-- src: derived.json:barca_st_listed[Gabriel Jesus].age_on_2026_12_11=29 -->, under contract to June 2029<!-- src: same .contractUntil=2029-06-30 -->, and 308 LaLiga minutes so far<!-- src: raw/team-2817-playerStatistics-laliga.json:playerStatistics[794839].statistics.minutesPlayed=308 -->, three of nine appearances as a starter<!-- src: same .appearances=9, .matchesStarted=3 -->. The other two are 18<!-- src: derived.json:barca_st_listed[Hamza Abdelkarim, Òscar Gistau].age_on_2026_12_11=18 -->. Hamza Abdelkarim has 17 league minutes<!-- src: raw/team-2817-playerStatistics-laliga.json:playerStatistics[1961596].statistics.minutesPlayed=17 --> and a thigh injury expected to keep him out until 10 January<!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/lineups-headToHeadMatches.json:lineups.away.missingPlayers[Hamza Abdelkarim] Thigh Injury, expectedEndDate 2027-01-10 -->. Òscar Gistau has none<!-- src: derived.json:barca_st_listed[Òscar Gistau].laliga_minutes=0 -->.

So the job is being done by a winger in his thirtieth year and covered by a 29-year-old who has started three league games.

![Bar chart of LaLiga minutes, goals and xG for the four players listed as strikers in Barcelona's squad, dominated by Raphinha](charts/01-the-need.png)
*Raphinha 1,117 minutes and 21 goals; the other three ST-listed players 325 minutes and three goals between them. LaLiga 2026/27, data pulled 10 Dec 2026.*
<!-- src: chart-data/01-the-need.json; 308+17+0=325 minutes; 3+0+0=3 goals -->

The Raphinha numbers are the best argument for leaving it alone, and also the reason to worry. If he gets hurt, Barça's No.9 is a player with 1.88 league xG<!-- src: raw/team-2817-playerStatistics-laliga.json:playerStatistics[794839].statistics.expectedGoals=1.8793 -->. Depth at centre-forward is a clear hole in the squad. Not a crisis. A hole.

And the type of hole matters. Jesus's profile lists one strength, High pressing<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=794839].strengths=["High pressing"] -->, which is why he fits the way this team defends from the front. What Barça lack is a younger version of that runner who also shoots like a centre-forward. That is the brief for the screen: under 24, regular minutes, and both halves of the job.

## The Screen: 133 Strikers, Six Leagues, One Name

The screen read the league statistics of all 90 top-flight clubs<!-- src: derived.json:pool.teams_read=90 --> in the Eredivisie, Primeira Liga, Belgian Pro League, Austrian Bundesliga, Swiss Super League and Danish Superliga for 2026/27, and kept every striker with 600 or more league minutes. That left 133<!-- src: derived.json:pool.n=133; by_league Eredivisie 26, Primeira Liga 18, Belgian Pro League 27, Austrian Bundesliga 21, Swiss Super League 19, Danish Superliga 22 -->. Of those, 77 cleared a basic output bar — at least 0.40 xG or 0.50 non-penalty goals per 90<!-- src: derived.json:pool.cleared_output_bar=77, output_bar -->. Of the 77, 34 are aged 18 to 23<!-- src: derived.json:pool.age_band_18_23=34 -->. Five made the shortlist. One is the pick.

![Funnel from 133 strikers with 600+ league minutes to 77 who cleared the output bar, 34 aged 18 to 23, a shortlist of five and one pick](charts/02-the-screen.png)
*From 133 to one. Pool: 133 strikers with 600+ league minutes across the Eredivisie, Primeira Liga, Belgian Pro League, Austrian Bundesliga, Swiss Super League and Danish Superliga, 2026/27.*

One honest line about that screen before going further: ages were only checked for the 77 who cleared the bar<!-- src: derived.json:pool.age_checked=77, not_age_checked=56 -->. A teenager below it was never in the age band. For a No.9 meant to take over from a 21-goal Raphinha, that is a filter I am comfortable with.

Why these six leagues? Because they are where Europe's big clubs actually shop for strikers before the price is set by a top-five league, and because the same per-match data, down to how far a player runs, exists for all six. The cost of that choice is just as real. The top five leagues, Brazil and Argentina were not screened, so the strongest claim this piece can make is "best fit in these six leagues", not "best young striker in the world". Every percentile that follows is measured against those 133 and nobody else.

Two jobs, then. Getting the chances, and getting the ball back. Put every striker in the pool on both and almost all of them choose one.

![Scatter of 133 strikers by ball recoveries per 90 and xG per 90, with Thom van Bergen isolated in the top right, the only striker high on both axes](charts/03-press-and-chances.png)
*Van Bergen sits alone in the top right: 5.48 ball recoveries and 0.75 xG per 90. Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27.*

He is the only striker in the 133 with at least 0.60 xG and 3.50 recoveries per 90<!-- src: derived.json:only_striker_xg060_rec350=["Thom van Bergen"] -->. His 5.48 recoveries<!-- src: derived.json:vb_pool_row.ballRecovery_p90=5.481 (81 x 90 / 1330) --> rank second of 133<!-- src: derived.json:vb_pool_rank.ballRecovery_p90=2 -->, more than double the pool median of 2.47<!-- src: derived.json:pool.median.ballRecovery_p90=2.467 -->. Narrow it to his own league and it holds: of the 26 Eredivisie strikers in the pool, he ranks first for ball recoveries, first for possession won in the final third, and third for xG per 90<!-- src: derived.json:eredivisie_strikers n=26, vb_rank ballRecovery_p90=1, possWonAttThird_p90=1, xG_p90=3 -->.

The one striker above him for recoveries in the full pool, Beveren's Christian Brüls, produces 0.04 xG per 90 — a different job altogether<!-- src: chart-data/03-press-and-chances.json:points[Christian Brüls] x=5.506, y=0.044; raw/bel-teamstats-o10-l1.json:items[id=4859].playerStatistics[player.id=43432] -->.

## Who He Is: Groningen's No.9, Two Years Out of the Second Tier

Thom van Bergen was born on 6 January 2004<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].dateOfBirth=2004-01-06 -->, so he is 22 and turns 23 next month. He is 180cm<!-- src: same .height=180 -->, right-footed<!-- src: same .preferredFoot=Right -->, listed as a striker and attacking midfielder<!-- src: same .positions=["ST","AM"] -->, under contract at Groningen until 30 June 2028<!-- src: same .contractUntil=2028-06-30 --> with an estimated market value of €7.2m<!-- src: same .marketValue=7200000 -->. His profile tags read Positioning, Anchor play and High pressing as strengths, Ball control as the weakness<!-- src: same .strengths, .weaknesses -->.

Three seasons ago he was in the Eerste Divisie, the Dutch second tier: nine goals in 2,473 minutes<!-- src: raw/player-1413536-career-ratings-lastMatches.json:careerStatistics[23/24 Eerste Divisie].goals=9, minutesPlayed=2473 -->. Then two full Eredivisie seasons of 34 appearances each<!-- src: same careerStatistics[24/25, 25/26 VriendenLoterij Eredivisie].appearances=34 -->. Now this: 10 goals and three assists in 15 starts, 1,330 minutes<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics goals=10, assists=3, matchesStarted=15, minutesPlayed=1330 -->, a 7.56 average rating<!-- src: same .rating=7.56 --> that ranks third in the pool<!-- src: derived.json:vb_pool_rank.rating=3 --> and first among the 34 under-24s<!-- src: derived.json:vb_band_rank.rating=1 -->.

In a team that is not good. Groningen have won four, drawn five and lost six of his 15 games<!-- src: derived.json:groningen_record_in_his_games W4 D5 L6 -->, scoring 32 and conceding 33<!-- src: derived.json:groningen_gf_ga_in_his_games=[32,33] -->. He has scored 31.3% of those goals and been directly involved in 40.6%<!-- src: derived.json:vb_share_of_groningen_goals_in_his_games goals_pct=31.3 (10/32 = 31.25, half-up), goals_plus_assists_pct=40.6 (13/32) -->.

![Bar chart of Thom van Bergen's match rating in each of his 15 Eredivisie games in 2026/27, peaking at 8.9 at ADO Den Haag](charts/04-form.png)
*Four games at 8.5 or above, including 8.5 in a 4-3 defeat at AZ. Eredivisie 2026/27, 15 apps, 1,330 min.*
<!-- src: raw/player-1413536-career-ratings-lastMatches.json:seasonRatings: R2 ADO 8.9, R7 PEC 8.8, R12 AZ 8.5, R14 Willem II 8.6 -->

The peaks come against anyone — 8.9 in the 4-1 at ADO Den Haag<!-- src: seasonRatings R2 ADO Den Haag 1-4 FC Groningen rating 8.9 -->, 8.5 in a 4-3 loss at AZ<!-- src: seasonRatings R12 AZ Alkmaar 4-3 FC Groningen rating 8.5 -->. The troughs are the heavy defeats and the dull draws: 6.5 in a 5-1 loss at PSV<!-- src: seasonRatings R3 PSV 5-1 FC Groningen rating 6.5 -->, 6.8 at Telstar last week<!-- src: seasonRatings R15 SC Telstar 1-1 FC Groningen rating 6.8, 2026-12-04 -->.

## How He Plays: The Press Starts With the No.9

Start with the shape of his season against the pool.

![Percentile pizza of Thom van Bergen against 133 strikers: elite for shots, xG, ball recoveries, possession won in the final third and rating; weak for aerial duels](charts/05-pizza.png)
*Ten of twelve slices at the 70th percentile or better; aerial duels at the 20th. Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27.*
<!-- src: derived.json:vb_pool_pct (12 pizza metrics) -->

Shots per 90 at the 98th percentile<!-- src: derived.json:vb_pool_pct.shots_p90=98.5 (4.60 = 68 x 90 / 1330) -->. xG at the 92nd<!-- src: derived.json:vb_pool_pct.xG_p90=92.4 (0.75 = 11.1283 x 90 / 1330) -->. Possession won in the final third and ball recoveries, both the 99th<!-- src: derived.json:vb_pool_pct.possWonAttThird_p90=99.2, ballRecovery_p90=99.2 -->. Ground duels won, the 91st<!-- src: derived.json:vb_pool_pct.groundWonPct=90.9 (52.9%) -->. Among the 34 under-24s, nobody shoots more, nobody wins the ball back more often and nobody wins it higher up the pitch<!-- src: derived.json:vb_band_rank shots_p90=1, ballRecovery_p90=1, possWonAttThird_p90=1 -->.

So a presser who lives on the last defender's shoulder? Not quite. He does not stay up there.

![Side-by-side season heatmaps of Thom van Bergen and Gabriel Jesus, both attacking upward](charts/06-heatmaps.png)
*Van Bergen's touches run from the penalty spot back to both half-spaces and the centre circle; Jesus has fewer touches and leans left. Eredivisie and LaLiga 2026/27.*

There is a hot spot around the penalty spot, which is where the ten goals came from — every one of them inside the box<!-- src: derived.json:vb_season.goalsFromInsideTheBox=10, goalsFromOutsideTheBox=0 -->. But the brightest zone after the centre circle is in the left half-space short of the box, and 30.4% of his heatmap points are in his own half<!-- src: derived.json:heatmap[1413536].own_half_pct=30.4 (x<50 of 876 points) -->. That is the "anchor play" tag in pictures — a No.9 who drops to receive, sets the ball and spins back in. Jesus, on 181 points from 308 minutes, has 22.7% in his own half<!-- src: derived.json:heatmap[794839].points=181, own_half_pct=22.7 -->.

One audit on that pitch. The hot spot in the centre circle is partly kick-offs. Groningen have conceded 33 in his games<!-- src: derived.json:groningen_gf_ga_in_his_games[1]=33 -->; after each one they kick off, and a striker touches the ball at nearly every kick-off. Treat the centre-circle numbers with that in mind.

The press needs legs, and he has them. He covers 10.61km per 90<!-- src: derived.json:vb_season.kilometersCoveredPer90=10.614 --> with 16.7 sprints<!-- src: derived.json:vb_season.numberOfSprintsPer90=16.699 -->, the 84th and 90th percentiles of the pool respectively<!-- src: derived.json:vb_pool_pct.km_p90=84.1, sprints_p90=90.2 -->.

![Scatter of the 133-striker pool by kilometres covered and sprints per 90, with Thom van Bergen in the upper right quadrant](charts/07-engine.png)
*Above both medians, though not alone out there. Physical per-90 figures over his 1,245 tracked minutes of 1,330. Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27.*
<!-- src: derived.json:vb_season.tracked_minutes_implied=1245 (146.83 km / 10.614 x 90) -->

That one is worth being honest about. The running is good, not freakish. Plenty of strikers run more. Very few of them run like that and also take 4.60 shots per 90. His top speed this season is 34.41km/h<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics.topSpeed=34.41 -->, and he has been fouled 38 times<!-- src: same wasFouled=38 -->, about two and a half times per 90<!-- src: 38 x 90 / 1330 = 2.57 -->.

## Ten Goals From 11.13 xG, and Three Seasons Below the Line

Here is where the scouting gets harder, and where the fan in me has to sit down for a minute.

![Thom van Bergen's goals, non-penalty goals, xG and xG on target, with his 68 shots split by outcome and location](charts/08-finishing.png)
*Ten goals from 11.13 xG; 31 of 68 shots on target, 51 from inside the box. Eredivisie 2026/27, 1,330 min.*
<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics goals=10, expectedGoals=11.1283, expectedGoalsOnTarget=12.2324, shotsOnTarget=31, shotsOffTarget=20, blockedShots=17, shotsFromInsideTheBox=51, shotsFromOutsideTheBox=17 -->

This season is fine. Ten goals from 11.13 xG<!-- src: same goals=10, expectedGoals=11.1283; derived.json:vb_season.goals_minus_xG=-1.13 -->, and his shots on target carry 12.23 xG on target<!-- src: same expectedGoalsOnTarget=12.2324 -->, more than the 11.13 his shots were worth before he struck them. In plain terms: he places the ball better than the chance quality suggests, and keepers have been beating him anyway. Four goals with the left foot, six with the right, none with his head<!-- src: same leftFootGoals=4, rightFootGoals=6, headedGoals=0 -->. Twice he has hit the woodwork<!-- src: same hitWoodwork=2 -->.

The shot selection is better than the raw volume suggests, too. His average shot is worth 0.16 xG<!-- src: derived.json:vb_season.xG_per_shot=0.164 (11.1283 / 68) -->, and three in four come from inside the box<!-- src: 51 of 68 = 75% (shotsFromInsideTheBox=51, totalShots=68) -->. The 17 from outside have produced nothing yet<!-- src: shotsFromOutsideTheBox=17, goalsFromOutsideTheBox=0 -->. A coach would take some of those away from him in a week.

Then you widen the lens.

![Thom van Bergen's xG per 90, non-penalty goals per 90, shots per 90 and goals below xG across his last three Eredivisie seasons, 2024/25 to 2026/27](charts/09-three-seasons.png)
*xG per 90 from 0.30 to 0.52 to 0.75; goals below xG in all three seasons, by 8.17 in 2025/26. Eredivisie league games only, 2024/25 to 2026/27.*
<!-- src: derived.json:vb_eredivisie_seasons xG_p90 0.30/0.519/0.753; goals_minus_xG -3.30/-8.17/-1.13 -->

Last season he scored nine goals from 17.17 xG<!-- src: raw/player-1413536-career-ratings-lastMatches.json:careerStatistics[25/26 Eredivisie].goals=9, expectedGoals=17.1672 -->. Across his last three Eredivisie seasons, 24 goals from 36.60 xG<!-- src: derived.json:vb_three_seasons_total goals=24, xG=36.6 -->. That is 12.60 goals left on the pitch<!-- src: derived.json:vb_three_seasons_total.goals_minus_xG=-12.6 -->. And this season he has missed 13 big chances<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics.bigChancesMissed=13 -->, the 13th-highest rate of 133 per 90<!-- src: derived.json:vb_pool_rank.bigChancesMissed_p90=121 (0.88 per 90) -->.

Two readings are possible, and I genuinely do not know which is right. One: he is a chance-getter who will always finish below the line, and Barça would be buying volume to make up for conversion. Two: he is a young striker learning to finish in public — the gap shrank from 8.17 to 1.13 while his chances per 90 rose by almost half<!-- src: derived.json:vb_eredivisie_seasons 25/26 xG_p90 0.519 -> 26/27 0.753 (+45%) -->. Fifteen games do not settle that argument.

Statistics do not put the ball in the net. But they do tell you who keeps getting to where the net is.

## The Barça Fit: Like for Like, Not League for League

Flick's Barça press from the front and want the No.9 to be the first defender, then the man on the end of what the wingers make. Set Van Bergen next to the two players doing that job now, with one rule in your head: per-90s in the Eredivisie are not per-90s in LaLiga. The defences are worse, the games are more open and the shots come cheaper.

![Grouped bars comparing Thom van Bergen, Gabriel Jesus and Raphinha on ten per-90 and percentage metrics from their own 2026/27 league seasons](charts/10-vs-incumbents.png)
*Van Bergen ahead on shots, box touches and ball recoveries; Raphinha far ahead on goals, xG and creation. Eredivisie and LaLiga 2026/27; Jesus on 308 minutes.*
<!-- src: derived.json:incumbents (Van Bergen raw/shortlist-profile-attributes-seasonStatistics.json; Jesus and Raphinha raw/team-2817-playerStatistics-laliga.json) -->

Raphinha is on another planet: 1.37 non-penalty goals and 1.24 xG per 90<!-- src: derived.json:incumbents.Raphinha np_goals_p90=1.369740 ((21-4) x 90 / 1117), xG_p90=1.244756 (15.4488 x 90 / 1117) -->, against Van Bergen's 0.61 and 0.75<!-- src: derived.json:incumbents.Thom van Bergen np_goals_p90=0.609, xG_p90=0.753 -->. Nobody is replacing that. But the defensive work flips the order. Raphinha recovers 1.45 balls per 90<!-- src: derived.json:incumbents.Raphinha.ballRecovery_p90=1.45 -->; Van Bergen 5.48. Jesus wins possession in the final third 2.05 times per 90<!-- src: derived.json:incumbents.Gabriel Jesus.possWonAttThird_p90=2.045 --> — the best of the three, on 308 minutes — and Van Bergen 1.42<!-- src: derived.json:incumbents.Thom van Bergen.possWonAttThird_p90=1.421 -->.

So the fit is specific. You do not sign him to be Raphinha. You sign him to be the No.9 who lets Raphinha go back to the left when Lamine Yamal and the rest are fit, and who presses like Jesus with more shots. Van Bergen takes 4.60 shots per 90 to Jesus's 2.63<!-- src: derived.json:incumbents shots_p90 4.602 vs 2.63 --> and gets 7.04 touches in the box to his 5.55<!-- src: derived.json:incumbents touchesInOppBox_p90 7.038 vs 5.552 -->. Picture it in a real game. You are 1-0 up with twenty minutes left and Raphinha's legs have gone. You do not bring on a holder. You bring on a striker who will chase the centre-backs on every back pass, win the ball high, and still give you four or five shots a game when the space opens. That is the job Van Bergen already does at Groningen, in a side that has conceded 33 goals in his 15 games<!-- src: derived.json:groningen_gf_ga_in_his_games[1]=33 -->.

Discount the Eredivisie numbers by whatever you think the league gap is. The press and the box presence are the parts most likely to travel; the goals are the parts least likely to.

## The Risks: Aerials, First Touch and the Step Up

Four things in the data argue against him.

![Percentile bars for Thom van Bergen's weaker metrics, with ground duels (91st) for contrast, against the 133-striker pool, including aerial duels at the 20th and big chances missed at the 9th](charts/11-risks.png)
*Aerial duels won 30.5%, 20th percentile; big chances missed 0.88 per 90, 9th percentile with the scale inverted. Pool: 133 strikers, 600+ league minutes, six leagues, 2026/27.*

Aerials first. He has won 18 of 59 aerial duels<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.statistics aerialDuelsWon=18, aerialLost=41 -->, 30.5%<!-- src: same aerialDuelsWonPercentage=30.508 -->, against a pool median of 41.0%<!-- src: derived.json:pool.median.aerialWonPct=41.026 -->. For a 180cm No.9 that is not a disaster in itself — Barça do not play to a target man — but it means he is not your answer when a game needs a header.

Then the first touch. Ball control is the weakness on his profile, and the numbers agree: 3.45 unsuccessful touches per 90<!-- src: derived.json:vb_pool_row.unsuccessfulTouches_p90=3.451 (51 x 90 / 1330) -->, the 29th percentile, and dispossessed 1.56 times per 90<!-- src: derived.json:vb_pool_row.dispossessed_p90=1.556 (23 x 90 / 1330) -->, the 28th<!-- src: derived.json:vb_pool_pct unsuccessfulTouches_p90=28.8, dispossessed_p90=28.0 (inverted) -->. In a team that lives on retention, a striker who drops deep and loses it is a counter-attack waiting to happen.

Then the split. Seven of his ten goals have come at home, from 6.55 xG in 705 minutes; three away, from 4.58 xG in 625<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].seasonStatistics.splits home goals=7, expectedGoals=6.5477, minutesPlayed=705; away goals=3, expectedGoals=4.5806, minutesPlayed=625 -->. The chances drop away from home, and the finishing drops further<!-- src: xG per 90 home 6.5477 x 90 / 705 = 0.84, away 4.5806 x 90 / 625 = 0.66 -->. Barça play half their games away from home, too.

Then the sample. 1,330 minutes is the largest among the five shortlisted players<!-- src: chart-data/12-shortlist.json minutes 1330/672/961/766/1025 -->, but it is still 15 games. The percentiles are pool-only: they rank him against 132 other strikers in six leagues, not against LaLiga, and nothing in this data converts one league into another. That conversion is exactly what you are paying a scout to guess.

## Diakité, Ngoura, Stepanov, Tresoldi: Why Not Them

![Matrix of the five shortlisted strikers aged 19 to 22 with per-90 output, pressing numbers, aerial win rate and estimated market value](charts/12-shortlist.png)
*Diakité has the most output, Tresoldi the best aerials, Van Bergen the most pressing. League seasons 2026/27.*

Oumar Diakité of Sturm Graz has the loudest numbers of anyone in the screen — 1.07 non-penalty goals and 1.10 xG per 90<!-- src: chart-data/12-shortlist.json rows[Oumar Diakité] np_goals_p90=1.071, xG_p90=1.096 -->, both top of the pool<!-- src: derived.json:shortlist[Oumar Diakité].pool_pct np_goals_p90=100, xG_p90=100 --> — on only 672 minutes<!-- src: same minutes=672 -->, with ground duels at the 26th percentile<!-- src: derived.json:shortlist[Oumar Diakité].pool_pct.groundWonPct=25.8 --> and a contract to June 2027<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1188191].contractUntil=2027-06-30 -->. Cercle Brugge's Steve Ngoura, 21 and 193cm<!-- src: items[id=1394411].age=21, height=193 -->, gets 0.79 xG per 90<!-- src: chart-data/12-shortlist.json rows[Steve Ngoura].xG_p90=0.792 --> but passes at the 27th percentile<!-- src: derived.json:shortlist[Steve Ngoura].pool_pct.passPct=27.3 -->. Utrecht's Artem Stepanov is the youngest at 19<!-- src: items[id=1489193].age=19 -->, scoring 0.82 non-penalty goals per 90<!-- src: chart-data/12-shortlist.json rows[Artem Stepanov].np_goals_p90=0.822 --> from only 2.23 shots<!-- src: same shots_p90=2.233 -->. Nicolò Tresoldi of Club Brugge is the complete package on paper — 0.91 xG per 90 and 53.7% of aerials won<!-- src: chart-data/12-shortlist.json rows[Nicolò Tresoldi] xG_p90=0.913, aerialWonPct=53.7 --> — and the benchmark rather than the pick for one reason.

![Scatter of 34 strikers aged 18 to 23 by estimated market value and xG per 90, with Tresoldi at the expensive end and Van Bergen in the middle](charts/13-value.png)
*Tresoldi's estimated market value is €38m; Van Bergen's €7.2m. 34 strikers aged 18 to 23 from the pool, December 2026.*
<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1177167].marketValue=38000000; items[id=1413536].marketValue=7200000 -->

Across the wider under-24 screen, six strikers generate more xG per 90 than Van Bergen, and two of them, Diakité and Ngoura, carry lower estimated market values<!-- src: derived.json:band_more_xg_than_vb (6 names: Diakité, Konaté, Tresoldi, Ngoura, Ferri, Meerdink); band_more_xg_and_cheaper_than_vb=[Oumar Diakité, Steve Ngoura] -->. None of them also presses like him.

If the data had pointed elsewhere, this piece would have followed it. Diakité is the one that tempted me: the output is absurd and the contract is short. But 672 minutes is seven and a half games<!-- src: 672 / 90 = 7.47 -->, and a 1.10 xG rate over that span is as likely to be a hot streak as a true baseline. Van Bergen's 1,330 minutes, on top of two full Eredivisie seasons, make him the safer read of the same pressing profile.

## One to Watch, Not Yet One to Buy

The contract matters here as much as the football. Groningen have him until June 2028<!-- src: raw/shortlist-profile-attributes-seasonStatistics.json:items[id=1413536].contractUntil=2028-06-30 -->, which gives them no reason to sell cheaply this winter and every reason to sell next summer, with one year left and a season like this behind him. That is the window to watch.

Meanwhile he has put together the best-rated league season of his career<!-- src: raw/player-1413536-career-ratings-lastMatches.json:careerStatistics league ratings 22/23 Eredivisie 6.65, 23/24 Eerste Divisie 7.02, 24/25 Eredivisie 6.86, 25/26 Eredivisie 6.76, 26/27 Eredivisie 7.56 -->.

My verdict: one to watch. Not a priority signing, and certainly not "not for Barça". The pressing profile is the rarest thing in this screen and it is exactly what Flick's front line demands. His estimated market value is under a fifth of Tresoldi's<!-- src: 7200000 / 38000000 = 18.9% -->. But three seasons of finishing below his chances, an aerial record at the 20th percentile and a first touch that the data flags twice are too much to stake a No.9 slot on after 15 games. Watch the second half of his Eredivisie season. If the conversion holds — if the 1.13 gap stays small while the shots keep coming — he becomes the most interesting cheap striker in these six leagues.

On Sunday Groningen play Feyenoord. On Monday Raphinha turns 30.

One of those dates is the reason to keep watching the other.
