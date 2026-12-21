---
title: "Barça have learned to win without Lamine and Pedri, and lead by eight after 18 games. The week's five best reads"
standfirst: "Three assists and a red card for Cancelo at Zaragoza, fifty-two minutes with ten men against Real Sociedad, and a back four built from centre-backs. The week's best Barça writing, read and tested against the numbers"
slug: barca-weekly-compilation-2026-12-20
date: 2026-12-20
author: Dev Das
---
<!-- TRACE KEY (paths relative to barcafutbol-memory/):
FR = longform/2026-12-20-weekly-compilation/raw
RS = matches/2026-27/2026-12-19_barcelona-vs-real-sociedad_16462559/raw
ZR = matches/2026-27/2026-12-15_real-zaragoza-vs-barcelona_17625402/raw/review
RSstats = RS/statistics-incidents-momentum-shotmap-averagePositions-bestPlayers.json items[0]
RSlu = RS/lineups.json items[0].lineups.home.players[i].statistics (i: 3 Eric García, 4 Gerard Martín, 6 Rodri, 9 Raphinha, 11 Cancelo, 12 Livaković, 14 Pedri)
ZRlu = ZR/lineups.json lineups.away.players[i].statistics (i: 3 Eric García, 10 Cancelo)
Derived figures: see notes.md "Calculations". "article claim" marks a figure that belongs to the outlet, not to us. -->

# Barça have learned to win without Lamine and Pedri, and lead by eight after 18 games. The week's five best reads

**Standfirst:** Three assists and a red card for Cancelo at Zaragoza, fifty-two minutes with ten men against Real Sociedad, and a back four built from centre-backs. The week's best Barça writing, read and tested against the numbers <!-- src: fifty-two = 90 - 38, RSstats.incidents card red time 38; three assists ZRlu[10].goalAssist -->

---

On Saturday night the number most reports printed was eleven. Barça had just beaten Real Sociedad 3-0 <!-- src: RS/details.json items[0].homeScore/awayScore -->, with ten men for most of the night, and the table read 51 points <!-- src: RS/standings-TRANSCRIBED.json total[0].points --> to Real Madrid's 40 <!-- src: RS/standings-TRANSCRIBED.json total[1].points; gap 51-40 = 11, derived -->, with Madrid holding a game in hand <!-- src: RS/standings-TRANSCRIBED.json total[0].matches 18, total[1].matches 17 -->. Every report that said eleven was right when it went to press. Then Madrid won their own game on Sunday, <!-- src: FR/standings-TRANSCRIBED.json rows[1] matches 18, points 43 vs RS/standings-TRANSCRIBED.json total[1] matches 17, points 40: +1 game, +3 points --> and the lead we carry into 2027 is eight, 51 points <!-- src: FR/standings-TRANSCRIBED.json rows[0].points --> to 43 <!-- src: FR/standings-TRANSCRIBED.json rows[1].points; gap 51-43 = 8, derived -->, with both sides on 18 games <!-- src: FR/standings-TRANSCRIBED.json rows[0].matches, rows[1].matches -->. The best writing of the week was about how a side without Lamine Yamal and Pedri had built it.

The week had two games. At Zaragoza in the Copa del Rey, João Cancelo set up all three <!-- src: ZR/incidents.json goals at 7', 12', 42', assist1 João Cancelo --> goals in the first half and was sent off in the second, and Barça won 3-0 <!-- src: ZR/details.json homeScore/awayScore -->. Against Real Sociedad, Raphinha scored twice in the first five minutes <!-- src: RSstats.incidents goals at time 1 and 5, Raphinha -->, Gerard Martín was sent off in the 38th <!-- src: RSstats.incidents card red time 38 -->, and Cancelo came off the bench to score the third. Here are the five pieces that explained them best, each tested with one number of ours.

---

## The Most Mature Barça of the Flick Era

**"¿Por qué el Barça ha sido capaz de mejorar sin Lamine y Pedri?"** · SPORT · Dídac Peyret · 20 December 2026
https://www.sport.es/es/noticias/barca/barca-sido-capaz-mejorar-lamine-137680923

Peyret opens on the surprise itself: "Nadie sospechaba que el Barça fuera capaz de crecer coincidiendo con las ausencias de Lamine y Pedri." (Our translation: "Nobody suspected that Barça would be able to grow at the same time as Lamine and Pedri were out.") The article cites five <!-- article claim, sweep #1 --> straight wins with neither in the starting eleven, at 3.6 goals for and 0.6 against per game <!-- article claim, sweep #1 -->, and gives five reasons.

The first is structural: Gerard Martín at left-back, Eric García beside Cubarsí and Koundé back on the right, four centre-backs in a line that Peyret compares to Guardiola's Champions League-winning City. The rest are players: Olmo simplifying his game in Pedri's role, Adeyemi unbalancing defences on the right while tracking his full-back better than Lamine did, Cancelo as a weapon from the bench, and Rodri doing the work of a whole midfield. The conclusion is that balance is what changed: "Definitivamente, este es el Barça más maduro de la era Flick y ese equilibrio está siendo decisivo para entender cómo el equipo ha logrado incluso crecer en diciembre sin sus dos mayores talentos." (Our translation: "This is definitely the most mature Barça of the Flick era, and that balance is proving decisive to understanding how the team has even managed to grow in December without its two greatest talents.")

**The BarcaFutbol number.** After 18 league games <!-- src: FR/standings-TRANSCRIBED.json rows[0].matches -->, Barça have scored 71 <!-- src: FR/standings-TRANSCRIBED.json rows[0].scoresFor --> from chances worth 59.32 expected goals <!-- src: FR/standings-TRANSCRIBED.json rows[0].expectedGoals -->, 11.68 more than the model predicts <!-- derived: 71 - 59.32, notes.md calc 3 -->. Expected goals (xG) is the probability that an average player scores a given chance, and beating it by almost twelve in half a season is rarely a rate that lasts. The defence is another matter: 18 conceded <!-- src: FR/standings-TRANSCRIBED.json rows[0].scoresAgainst --> against 18.70 expected <!-- src: FR/standings-TRANSCRIBED.json rows[0].expectedGoalsAgainst -->, almost exactly what the chances allowed were worth. Over the season the defence has conceded almost exactly what its chances were worth, so its record is not luck, though that figure covers more than Peyret's December back line. The finishing is the figure most likely to cool. Pedri, meanwhile, is back. He replaced Olmo for the last 18 minutes <!-- src: RSlu[14].minutesPlayed --> against Real Sociedad and completed 37 of his 39 passes <!-- src: RSlu[14].accuratePass / totalPass -->. Lamine was still on the missing list <!-- src: RS/lineups.json items[0].lineups.home.missingPlayers[3] Lamine Yamal, Muscle Injury -->.

---

## Eric García and the Summer Plan, Reversed

**"Eric García, el pilar de la apuesta defensiva de Flick"** · El País · Lorraine Delorenzo · 19 December 2026
https://elpais.com/deportes/futbol/2026-12-19/eric-garcia-el-pilar-de-la-apuesta-defensiva-de-flick.html

Delorenzo starts from a contrast, a settled attack and a defence that is Flick's biggest puzzle, and puts a number on it: "Sin un nuevo central y con los recurrentes problemas físicos de Christensen, Flick ha usado hasta ocho parejas de centrales en los primeros 24 partidos de la temporada." (Our translation: "Without a new centre-back and with Christensen's recurring physical problems, Flick has used as many as eight centre-back pairings in the first 24 games of the season.")

Her argument is that the answer came from turning the summer upside down. The August plan had Eric García at right-back. From the Atlético game in December, Flick did the reverse: "La fórmula que más ha convencido últimamente a Flick invierte los planes del verano." (Our translation: "The formula that has most convinced Flick recently reverses the summer's plans.") Koundé went back to the right, Gerard Martín to the left, and Eric into the middle beside Cubarsí, four pure defenders across the line. Flick kept it against Celta, City and Málaga, and Eric even started in the Copa. With Laporta ruling out a new centre-back in January, as she reports, and Flick saying the squad is fine if nobody leaves, Eric becomes the hinge of the plan. She filed on the morning of the Real Sociedad game, hours before a red card forced Flick to rebuild the back line, with Eric moved to left-back.

**The BarcaFutbol number.** Eric played all 180 minutes <!-- src: ZRlu[3].minutesPlayed 90 + RSlu[3].minutesPlayed 90 --> of the week and completed 165 of his 176 passes <!-- derived: ZRlu[3] 85/86 + RSlu[3] 80/90, notes.md calc 4 -->, 94 per cent <!-- derived: 165/176 = 93.75%, notes.md calc 4 -->. Against Real Sociedad he had 101 touches <!-- src: RSlu[3].touches -->, second on the pitch only to Rodri <!-- src: RS/lineups.json all players' statistics.touches; Rodri 120 highest, Eric 101 second -->, and his average position sits on the left of the defensive line, well wide of Cubarsí <!-- src: RSstats.averagePositions.home Eric García averageY 74.2 vs Pau Cubarsí 45.0; Gerard Martín (left-back) 85.7, Koundé (right-back) 18.3 -->, the map of a centre-back covering a missing left-back. The audit: passing numbers flatter defenders who play behind a team that keeps the ball. They show how secure Eric is in possession, which is a different thing from the defending Delorenzo writes about. For that, the fairer evidence is this week's two clean sheets, though two games are a small sample <!-- src: ZR/details.json homeScore 0; RS/details.json items[0].awayScore 0 -->.

---

## Cancelo, Brilliant and Baffling

**"Three assists and one red card: João Cancelo’s brilliant and baffling night for Barcelona"** · Barca Blaugranes · Nick Batlle · 16 December 2026
https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/141023/three-assists-one-red-card-joao-cancelos-brilliant-baffling

Batlle puts his question in the first line: "What to do with a player like João Cancelo?" He reads the Copa tie at Zaragoza as a test of Flick's experiment with Cancelo as a winger, a role that hides his defensive weaknesses. For a half it worked, with Cancelo making all three goals, two for Gabriel Jesus and one for Adeyemi. Then came the straight red in the 66th minute, which Batlle puts down to Cancelo apparently mocking the referee, and with it went Flick's plans to rotate and possibly to hand Jesse Bisiwu a debut.

His conclusion has two halves. The generous one: "Perhaps Cancelo is not a full-back for the biggest games against the most dangerous opponents, but the Portuguese international can still be a difference-maker in smaller matches, which would help the coach manage rotations through a congested calendar." The stern one is a single sentence: "Second, that talent alone won’t be enough." He backs it with Barça's history of red cards in the Champions League.

**The BarcaFutbol number.** In his 66 minutes <!-- src: ZRlu[10].minutesPlayed --> at Zaragoza, Cancelo had three assists <!-- src: ZRlu[10].goalAssist -->, created three big chances <!-- src: ZRlu[10].bigChanceCreated --> and landed five of his ten crosses <!-- src: ZRlu[10].accurateCross 5, totalCross 10 -->. The match data files his red under "argument" <!-- src: ZR/incidents.json card red time 66, reason "Argument" --> rather than a foul, which fits Batlle's reading. The cost shows in the shots. Up to the 66th minute, Barça led the count seven to six <!-- derived: ZR/shotmap.json shots with time <= 66, away 7, home 6; notes.md calc 5 -->; after it, Zaragoza took eight to Barça's two <!-- derived: ZR/shotmap.json shots with time > 66, home 8, away 2; notes.md calc 5 -->. Three goals up, Barça would have sat deeper anyway, but the rest that lead might have bought was gone. Four days later he played the whole second half against Real Sociedad <!-- src: RSlu[11].minutesPlayed 45; RSstats.incidents substitution time 46, João Cancelo for Karim Adeyemi -->, scored from a chance worth 0.02 xG <!-- src: RSstats.shotmap[9] João Cancelo goal, xg 0.0211 --> and lost six of his seven duels <!-- src: RSlu[11].duelLost 6, duelWon 1 -->. One goal and three assists in 111 minutes <!-- derived: 66 + 45 minutes; goals 0+1, assists 3+0; notes.md calc 6 --> this week, and both halves of Batlle's verdict on show.

---

## Raphinha at Home, and a Red Card Without Bad Faith?

**"A day of demands in the box and on the pitch: the hot takes from Barça-Real Sociedad"** · Ara (English edition) · Toni Padilla · 19 December 2026
https://en.ara.cat/sports/day-of-demands-in-the-box-and-the-pitch-the-hot-takes-from-barca-real-sociedad_1_5949277.html

We read this column in the Catalan paper's English edition, which labels the text an unverified translation; the quotes are as published there. Padilla writes in four short parts. The first defends the club's choices around the match, from its guests in the presidential box to the minute's silence for Pasqual Maragall; the other three are about football.

On Raphinha, his point is that the club spent a summer looking abroad for the striker it already had: "So much searching outside, sounding out Julián Álvarez or dreaming of Haaland, and it turns out the solution was at home." On Gerard Martín's red, he accepts the decision is correct under the rules and asks whether the rule is fair when a player is trying to play the ball: "In actions like these, where the lack of bad faith is evident, is a red card not unfair?" He closes by reading the ten-man win as a warning to their rivals: "Playing like angels with ten men, the team sent a message to their rivals: let the team tremble."

**The BarcaFutbol number.** Raphinha's night is Padilla's main football argument in miniature. His opener came after 34 seconds <!-- src: RSstats.shotmap[30] Raphinha goal, timeSeconds 34 -->, from a chance worth 0.86 xG <!-- src: RSstats.shotmap[30].xg 0.8613 --> set up by Rodri <!-- src: RSstats.incidents goal time 1, assist1 Rodri -->. His second, in the fifth minute <!-- src: RSstats.incidents goal time 5 -->, was a free kick the model rated at 0.04 <!-- src: RSstats.shotmap[28] situation free-kick, xg 0.0352 -->. In 72 minutes <!-- src: RSlu[9].minutesPlayed --> he scored twice <!-- src: RSlu[9].goals --> from 1.20 xG <!-- derived: sum of RSstats.shotmap xg where player Raphinha = 1.1955; notes.md calc 7 --> and set up Cancelo's goal <!-- src: RSstats.incidents goal time 51, assist1 Raphinha -->. On the card, our numbers have little to add. The data records a VAR upgrade <!-- src: RSstats.incidents varDecision cardUpgrade, Gerard Martín --> and a red for a foul <!-- src: RSstats.incidents card red, reason "Foul" -->; intent, which is Padilla's whole question, is not something a match file can measure. What it measures is the price: Martín's night lasted 38 minutes <!-- src: RSlu[4].minutesPlayed -->.

---

## Five at the Back, Ten on the Pitch

**"Las claves de la elogiada gestión táctica de Flick en un Barça con diez"** · Mundo Deportivo · Javier Gascón · 20 December 2026
https://www.mundodeportivo.com/futbol/fc-barcelona/20261220/1004265241/flick-tactico.html

The page shows an update at 14:56 CET on Sunday <!-- sweep.md #6 Date line -->, about an hour after our week closed in Sydney, but it is the clearest tactical account of the ten-man game.

Gascón frames the night as a lesson in handling 52 minutes <!-- article claim, sweep #6 (90 - 38 = 52, consistent with RSstats.incidents card red time 38) --> with ten men, not counting stoppage time. Until half-time, Rodri dropped into the back line and Eric García slid to left-back, with the Cancelo-for-Adeyemi change saved for the interval. Then came a back five: "El alemán sorprendió luego con el planteamiento de la segunda parte: defensa de cinco, con Cubarsí, Rodri y Eric de centrales y Koundé y Cancelo en las bandas, con más libertad para el portugués para subir y claras órdenes al francés de ser más posicional." (Our translation: "The German then surprised everyone with his second-half set-up: a back five with Cubarsí, Rodri and Eric at centre-back and Koundé and Cancelo on the flanks, with more freedom for the Portuguese to get forward and clear orders for the Frenchman to be more positional.")

**The BarcaFutbol number.** With ten men in the second half, Barça had 59 per cent of the ball <!-- src: RSstats.statistics[period=2ND] Ball possession 59% --> and made 372 passes to Real Sociedad's 256 <!-- src: RSstats.statistics[period=2ND] Passes 372 / 256 -->. Rodri, one of its three centre-backs, finished the match with 104 of 108 passes <!-- src: RSlu[6].accuratePass 104, totalPass 108 -->, 10 of 11 long balls <!-- src: RSlu[6].accurateLongBalls 10, totalLongBalls 11 --> and 120 touches <!-- src: RSlu[6].touches -->, the most on the pitch <!-- src: RS/lineups.json all players' statistics.touches, Rodri highest -->. The audit is that possession is not control. In that second half the shots were level at five each <!-- src: RSstats.statistics[period=2ND] Total shots 5 / 5 -->, Real Sociedad edged the expected goals 0.38 to 0.32 <!-- src: RSstats.statistics[period=2ND] Expected goals 0.32 / 0.38 --> and reached the final third more often, 29 times to 18 <!-- src: RSstats.statistics[period=2ND] Final third entries 18 / 29 -->. The line still caught them offside four times <!-- src: RSstats.statistics[period=2ND] Offsides 0 / 4 -->, and Dominik Livaković, on for the injured Joan García, made three saves <!-- src: RSlu[12].saves; RSstats.incidents substitution time 63, incidentClass injury, Livaković for Joan García -->. The shape kept the ball and kept the game quiet, without ever owning it.

---

Which brings us back to eleven and eight. Madrid's Sunday win cut the margin to eight, and the story of the week stands. Peyret tells it head on, a side that lost its two most gifted players and answered with structure, and Delorenzo and Gascón fill in the back line that made it possible. Batlle's is the one warning of the week, about a talented player's discipline, and Padilla's complaint is with the rule rather than the team. My reading, and I may be wrong, is that the finishing will drift back towards the model in 2027 and the structure will not, which is why this December matters more than the eight points. With Pedri back on the pitch and Lamine still to return, the back four built in their absence has earned the right to stay.

---

*Next: Espanyol v Barça, LaLiga, Saturday 2 January at 21:00 CET (Sunday 3 January, 7am in Sydney) <!-- src: FR/team-last-next-TRANSCRIBED.json nextMatches_head[0] startTime 2027-01-02T20:00:00Z -->, then Sporting Gijón v Barça in the Copa del Rey round of 16 on Wednesday 6 January <!-- src: FR/team-last-next-TRANSCRIBED.json nextMatches_head[1] startTime 2027-01-06T11:00:00Z, 12:00 CET, 22:00 Sydney -->.*
