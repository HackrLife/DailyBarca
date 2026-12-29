# Vitinha Runs PSG's Midfield Alone. Would Barça Want Pedri to Do the Same?

**Standfirst:** Luis Enrique once called them the two best in the world. One completes 31 more passes per 90 than the other. The one who completes fewer may still be the one we would miss more, and the reason is standing next to him.

The day before Barça played in Paris in October, Pedri was asked about the match and gave the answer every Barça midfielder is raised to give. "Quien tenga el balón, decantará el partido," he said, on [the club's website](https://www.fcbarcelona.es/es/noticias/4594778/hansi-flick-estamos-preparados). Whoever has the ball will tip the match. <!-- src: sweep D7 -->

Barça had 53% of the ball. PSG won 4-2. Pedri went off after an hour with the score at 1-1, and in the 81st minute Vitinha put a low-percentage shot from outside the box past Joan García for 3-2. The scoring chance was worth 0.03 expected goals, which means a shot like it goes in about three times in a hundred. It was that sort of night, and it was our first defeat of the season. <!-- src: data.json direct_matches[2026-10-20]; raw/match-16938793 -->

The two of them have been bracketed together for a while. "Pedri y Vitinha son, para mí, los dos mejores del mundo," Luis Enrique said after PSG won in Barcelona in October 2025, as quoted by [Soccerway](https://es.soccerway.com/noticias/futbol-champions-league-luis-enrique-hoy-habia-dos-equipos-que-no-juegan-a-dar-patadas/KhV5WMwh). For me, the two best in the world. He has coached both, so he has a better view than most. What he did not say is that he and Hansi Flick ask them to do different jobs, and that the difference explains most of what follows. <!-- src: sweep B1, B6 -->

## Who has more of the ball?

Vitinha does, and it is not close. He completes 111.3 passes per 90 minutes in Ligue 1. Pedri completes 80.1 in LaLiga. To see how far out on their own they are, take every central midfielder in the two leagues with at least 450 minutes, 160 of them: the typical player completes 41.5. Pedri is second in Spain. Vitinha is first in France, and the man behind him, Maxime López of Paris FC, is 22 passes back. <!-- src: derived.json Pedri_league, Vitinha_league, medians.all, ligue1_central -->

![Scatter of completed passes and key passes per 90 for 160 central midfielders in LaLiga and Ligue 1, with Pedri, Vitinha and Rodri highlighted](charts/01-volume-and-invention.png)
*Pedri, Vitinha and the central midfielders of two leagues. LaLiga and Ligue 1 2026/27, 450+ league minutes, to 19 December.*

The league matters here. PSG and Barça do not meet the same opponents every week, and a pass completed against Le Mans is not the same as one completed against Atlético. We will come to the Champions League, where they share a competition. But look at who keeps Vitinha company at that end of the scale. It is Rodri, with 106.6 completed passes per 90 for Barça. The man with Vitinha's workload already plays for us, and he is not Pedri. <!-- src: derived.json trios -->

## Is Pedri even playing the same position?

On paper both are central midfielders. In practice each club has one player through whom the rest is routed, and three or four others who take turns around him.

![Bars of completed passes per 90 for the central midfielders of Barcelona and Paris Saint-Germain, led by Rodri and Vitinha](charts/02-one-hub-each.png)
*The central midfielders of both clubs with 450+ league minutes. LaLiga and Ligue 1 2026/27.*

At PSG that player is Vitinha, and Fabián Ruiz, João Neves and Warren Zaïre-Emery sit between 69 and 74 completed passes. At Barça it is Rodri. Pedri comes next at 80, which makes him busier than any of Vitinha's partners and still 27 passes short of his own. If you are looking for Pedri's opposite number in Paris, Fabián is the closer match: 73.8 completed passes and 2.50 key passes per 90, a midfielder who lets somebody else start the move and turns up for the end of it. Per 90 minutes on the pitch, Vitinha attempts roughly one in six of PSG's passes and Rodri about the same share of Barça's. Pedri attempts one in eight. <!-- src: derived.json trios, share -->

Vitinha knows the job is an odd one for him. "Na maioria das equipas, eu não sou um número seis," he told the Guardian this month, in the Portuguese version printed by [A Bola](https://www.abola.pt/noticias/vitinha-lembra-momento-dificil-e-assume-a-chegada-de-luis-enrique-mudou-tudo-2026120812440190565). In most teams, I am not a number six. He added that his strengths are more attacking than defensive and that he would struggle as a classic holding player elsewhere. Luis Enrique saw a man of 172 centimetres who hardly ever loses the ball and decided that if his holding player had the ball all evening, somebody else could worry about winning it. <!-- src: sweep C1; data.json identity height -->

Pedri has had the opposite year. When Rodri arrived in August, the worry was that the two would want the same pass. Pedri dealt with it in September, after the 5-0 in Valencia. "It has been said that we don't work together, but it's very comfortable playing with Rodri," he said, as reported in English by [GOAL](https://www.goal.com/en/lists/pedri-rodri-barcelona-valencia-demolition/blt382eb63ec9ed01a9). <!-- src: sweep E4 -->

![Heatmaps of where Pedri's and Vitinha's actions were recorded in the league, with shares by third and by lane](charts/03-where-they-play.png)
*Pedri in LaLiga, Vitinha in Ligue 1. League matches 2026/27.*

They cover similar depths, and the split comes from side to side. A third of Pedri's recorded actions, 33.7%, fall in the left lane, and the densest patch sits left of centre just over halfway, where the left-back, the left winger and he can form a triangle. Vitinha's spread is flatter: 27.6% on the left, 26.6% on the right, the rest through the middle. He goes to whichever side the ball is on, because in this PSG the ball is generally on its way to him. <!-- src: data.json heatmap_league_2627_zones -->

## What does Vitinha do that Pedri does not?

He hits it long. Vitinha completes 9.55 long balls per 90, the most of any central midfielder in Ligue 1, at 76.2% accuracy. Pedri completes 2.77 at 67.9%. Their other passing numbers are nowhere near this far apart, except the chipped passes that largely go with it. <!-- src: derived.json; data.json percentiles accurateLongBalls rank 1/71 -->

![Paired bars comparing Pedri and Vitinha on touches, passes by zone, long balls, accuracy and possession lost](charts/04-build-up.png)
*Moving the ball. Pedri in LaLiga and Vitinha in Ligue 1, 2026/27, per 90.*

A long pass from the base of midfield moves the defence from one touchline to the other before it can shuffle across, and it is the pass that gives a winger a full-back to himself. At Barça that supply comes from Rodri, who completes 7.26 per 90, the most of any central midfielder in Spain. Pedri's game is shorter, and the circulation he offers is further up: two-thirds of the passes he attempts are in the opposition half, against 61.4% of Vitinha's. <!-- src: derived.json oppShare, laliga_central longb -->

In the league Vitinha is also the safer of the two. He loses the ball 8.2 times for every 100 touches, Pedri 10.8. Some of that is address. A player who receives behind the play is under less pressure than one who receives between the lines, and Rodri, who lives where Vitinha does, loses it only 5.5 times. <!-- src: derived.json lost100 -->

## And what does Pedri do that Vitinha does not?

He turns possession into something sooner. A key pass is one that leads directly to a shot. Pedri plays one for every 32 passes he attempts, Vitinha one for every 63. Even with far less of the ball, Pedri makes more of them in total: 2.70 per 90 to 1.89. <!-- src: derived.json passesPerShotAssist, keyPasses -->

![Paired bars comparing Pedri and Vitinha on key passes, expected assists, big chances created, dribbles, shots and expected goals](charts/05-creation.png)
*Creating and shooting. Pedri in LaLiga and Vitinha in Ligue 1, 2026/27.*

Now the audit, because that number flatters him a little. Expected assists measure how likely each pass was to become a goal, and there they are level, 0.24 per 90 for Pedri and 0.23 for Vitinha. So Pedri sets up more shots, and Vitinha sets up better ones. Vitinha has created four big chances in the league to Pedri's two. He is also the greater threat himself, with 21 league shots to 12 and two goals to one, although one of the two was a penalty. A midfielder of Pedri's gifts with one goal in 22 league and European matches has left something on the table. <!-- src: data.json seasons totals; combined goals 1 in 22 apps -->

Where he pulls clear is with a man in front of him. Pedri completes a dribble per 90, double Vitinha's rate, and has been fouled 17 times in the league to Vitinha's three. Defenders kick the player they cannot read. <!-- src: data.json totals wasFouled; per90 successfulDribbles -->

## Which of them wins it back?

Vitinha is refreshingly honest about this part of his game. In the same interview he said he was trying to improve his defending but that it would always be something he did less well than others. On duels, the numbers agree with him completely. He wins 1.79 duels per 90, the fewest of the 71 central midfielders in Ligue 1. It is a small miracle of coaching that he plays where he does. <!-- src: sweep C1; data.json percentiles totalDuelsWon rank 71/71 -->

![Paired bars comparing Pedri and Vitinha on recoveries, tackles, interceptions, duels and times dribbled past](charts/06-without-the-ball.png)
*Defending. Pedri in LaLiga and Vitinha in Ligue 1, 2026/27, per 90.*

Pedri recovers the ball 7.94 times per 90, more than any of the 89 central midfielders in LaLiga. A recovery is picking up a loose ball rather than tackling for it, and it rewards the man who has already guessed where the ball will drop. He is near the top of the league for winning possession in the attacking third as well, sixth of 89, which is where Flick's pressing wants it won. <!-- src: data.json percentiles ballRecovery 1/89, possessionWonAttThird 6/89 -->

He is no destroyer, though. He is dribbled past 1.46 times per 90 to Vitinha's 0.50, and he has four interceptions all league season to Vitinha's 12. One man jumps out to press and is sometimes left behind for it. The other holds his ground and waits for the bad pass. Each habit suits the team behind it. <!-- src: data.json per90 dribbledPast; totals interceptions -->

## How rare are they in their own leagues?

Set each against his own division and the two shapes separate. A percentile here is the share of the other central midfielders he beats, so 94 means better than 94 in every 100.

![Two pizza charts of Pedri's and Vitinha's percentile ranks among central midfielders in their own leagues](charts/07-percentiles.png)
*Pedri among LaLiga's central midfielders, Vitinha among Ligue 1's. 450+ league minutes, 2026/27.*

Vitinha ranks first in France for completed passes, final-third passes and long balls, close to last for tackles and last for duels won. He is a specialist, and the specialism is having the ball. Pedri has fewer firsts and fewer holes: 99th percentile for completed passes, 94th for key passes, first for recoveries, and mid-table for tackles. His clearest gap is interceptions, in the fifth. The pools are separate, so none of this says a 99 in Spain is worth more or less than a 100 in France. It does say that very few midfielders in either country are near the top for both passing and winning the ball back. <!-- src: data.json percentiles central_midfielders -->

## Could Pedri do Vitinha's job when Rodri does not start?

This is the question that matters for us, and we have an answer of sorts, because Rodri has not started every game. Pedri has started 18 matches in LaLiga and the Champions League. Rodri started 11 of them with him and did not start the other seven.

![Paired bars of Pedri's per-90 numbers in matches where Rodri also started and matches where Rodri did not](charts/08-with-and-without-rodri.png)
*Pedri's 18 starts, split by whether Rodri started. LaLiga and Champions League 2026/27, to 19 December.*

If Pedri were a Vitinha waiting for the shirt, his passing would jump when Rodri did not start. It barely moves: 74.2 completed passes per 90 in the matches they started together, 77.4 in the others. The long balls do not appear either. What changes is the rest. When Rodri does not start, Pedri wins 4.86 duels per 90 instead of 2.65 and loses the ball less often, 9.2 times instead of 11.9. He passes as much as before and does more of the fighting. <!-- src: derived.json rodri_split -->

It is seven matches and 537 minutes, against opponents who ranged from Sabah to PSG, and Rodri came off the bench in four of them, so nobody should build a theory on it. Two of the seven were among his best days, though: Villarreal, when he set up six shots, and Deportivo, where he completed 109 passes. Flick said after Villarreal that it was one of his best matches of the season, according to [Ara](https://es.ara.cat/deportes/fc-barcelona/motor-funcionar-barca-hansi-flick_1_5919867.html). He can carry a midfield for an afternoon. The evidence that Barça should want him to do it every week is missing. <!-- src: derived.json pedri_log Villarreal keyPass 6, Deportivo accuratePass 109; sweep E1 -->

## What happens when they play in the same competition?

The gap shrinks. In the Champions League, against stronger sides, Vitinha's completed passes fall from 111.3 per 90 to 82.8. Pedri's fall too, but only to 70.8.

![Paired bars comparing Pedri and Vitinha in the Champions League on touches, passes, long balls, key passes and recoveries](charts/09-champions-league.png)
*The one competition they share. Champions League 2026/27, per 90 after six matchdays.*

In Europe, Pedri completes more passes than Vitinha in the opposition half, 45.9 to 43.3, and more in the final third, 23.5 to 18.0. He has created five big chances to Vitinha's two. Even the ball security evens out, with Vitinha losing it 12.3 times per 100 touches and Pedri 11.8. Better opponents push Vitinha back towards his own centre-backs, where he still runs the game, only from further away. <!-- src: derived.json Pedri_ucl, Vitinha_ucl; data.json totals bigChancesCreated -->

Handle this with care. Pedri has 310 European minutes to Vitinha's 524, he missed Manchester City through injury, and the fixture lists differ: Vitinha had City and Villa away as well as Slovan Bratislava at home, Pedri had PSG and Villa but also Sabah and Feyenoord. In Europe he has also lost the edge he has at home in the physical exchanges, with 0.29 dribbles per 90 to Vitinha's 0.69 and 1.16 duels won to 1.89. The ratings do not share the enthusiasm either. Vitinha averages 7.78 out of ten in the competition and Pedri 7.04. <!-- src: data.json seasons UCL 26/27; match ratings -->

They have met twice for these clubs since the autumn of 2025, and Vitinha has won both.

![Table of Pedri's and Vitinha's match totals in Barcelona 1-2 PSG in October 2025 and PSG 4-2 Barcelona in October 2026](charts/10-two-meetings.png)
*Champions League meetings since 2025: 1 October 2025 in Barcelona, 20 October 2026 in Paris.*

In the first, Pedri won nine duels, and it was Vitinha who recovered the ball 11 times, which is usually Pedri's line of work. Vitinha also made an error that led to a goal that evening, and won anyway. In the second, Pedri started beside Bernal with Rodri on the bench, had two mistakes lead to shots, and left at 1-1. Vitinha did not even have an especially dominant evening on the ball. He completed 56 passes, and [CulturePSG](https://www.culturepsg.com/news/match/psg-barca-4-2-les-performances-individuelles/61254) noted that he had not run the game from deep all that often and had moved around a great deal instead. Then he scored. Over 180 minutes across the two matches, he did not play a single key pass, Pedri played three in 139, and PSG have six points from it. <!-- src: data.json direct_matches; sweep D5 -->

## Which of them has been better this season?

Vitinha, and the fan in me has checked twice. He averages 7.70 in the league to Pedri's 7.20, and the more telling figure is the floor. In 18 league and Champions League appearances he has not been rated below 7.1. Pedri has been under 7 in nine of his 22. <!-- src: data.json match_ratings -->

![Line chart of match ratings for Pedri and Vitinha in every league and Champions League appearance this season](charts/11-match-ratings.png)
*Match by match. League and Champions League 2026/27: Pedri to 19 December, Vitinha to 12 December.*

Ratings like men who touch the ball 130 times and seldom lose it, so they are kind to the job as well as the player. Rhythm counts as well. Vitinha's appearances have averaged 79 minutes, Pedri's 67, and Pedri has played the full 90 in only six of 18 starts. He hurt his adductor in December and came back for 18 minutes against Real Sociedad. It is hard to run a match from the bench. <!-- src: 1429/18=79.4; 1478/22=67.2; scrape-log Pedri log; sweep A6, A1 -->

The direction of travel is worth a look too.

![Two dumbbell panels comparing Pedri's and Vitinha's league numbers per 90 last season and this season](charts/12-year-on-year.png)
*Last season against this one, per 90. Pedri in LaLiga, Vitinha in Ligue 1.*

Vitinha does more with the ball than he did: more long balls, 7.38 to 9.55, more key passes, 1.44 to 1.89, and more shots, 1.44 to 2.09. Pedri's passing volume has not moved, 80.4 completed per 90 last season and 80.1 now, although fewer of them are long, 2.77 per 90 against 4.02. He recovers the ball more, dribbles past men less, 1.62 to 1.00, and his league interceptions have dropped from 1.03 to 0.31. The first number is the one Flick will like. The dribbles are the one we would like back. <!-- src: derived/chart-data 12 -->

## So who would you rather have?

They would each take the other. Pedri told AS in the summer that Vitinha was "um dos melhores médios-centro do planeta", in the Portuguese of [A Bola](https://www.abola.pt/noticias/mundial-pedri-fala-sobre-a-espinha-encravada-e-comenta-rivalidade-com-vitinha-2026070511393976254), one of the best central midfielders on the planet, and that he had been surprised by how much he runs. Vitinha put Pedri in his top three in March because "realmente é mágico", he really is magic, as he told Canal 11, quoted by [Maisfutebol](https://maisfutebol.iol.pt/made-in/psg/vitinha-revela-o-top-4-de-medios-nao-gosto-de-dizer-que-sou-o-melhor). <!-- src: sweep B2, B3 -->

If the question is who controls more of a match, it is Vitinha. He has more of the ball, he keeps it better in the league, he moves it further, and he has done it nearly every week. For a team with nobody at the base of midfield, he would be the first name on the list.

Barça are not that team. They have Rodri for the 107 passes and the diagonals, and what they need beside him is the man who arrives where the ball drops and finds the pass before the shot. In those jobs Pedri is ahead of Vitinha, and among LaLiga's central midfielders he is first for recoveries and sixth for key passes. Asking him to be Vitinha would mean moving our best recoverer of the ball away from the places where he recovers it, to do work somebody else already does.

The more useful request is a smaller one. Pedri has one goal and 1.11 expected goals from 22 matches, and Vitinha, from deeper, has twice his shots. A few more arrivals inside the box, where the chances are better than the one that beat us in Paris, would cost the team little. The other request is to Flick, and it is about minutes. Frenkie de Jong is still out with his calf injury, the derby at Espanyol is on Saturday, and there are Copa and league matches in the week that follows. <!-- src: data.json combined goals/xG/shots 16 v 31 (1.95 v 0.97 per 90); raw/refresh-30dec squad; team run aKA6OC09RRkNcwABz nextMatches -->

PSG could be waiting again in the spring. Luis Enrique has already said he would rather watch Barça than play them, according to [CulturePSG](https://www.culturepsg.com/news/club/mercato-vivre-a-paris-barca-etc-les-dernieres-confessions-de-luis-enrique-de-l-annee-2026/62010). If it comes to that, we would like Rodri on the pitch from the start this time, and Pedri still on it at the end.
