<!-- TRACE KEY: DP = datapoints.json (computed by datapoints.py from raw/). ART = a figure or claim that belongs to the article, not to us. RAW = raw/team-last-next-standings.json. RF = raw/refresh-2026-12-27-TRANSCRIBED.json -->
# Barça's goals against have more than halved since 2 December. The chances against them have not. The week's five best reads

**Standfirst:** No football for a week, so the writers stopped to judge what they had seen. Four of the five are in love, one is worried about the spring, and the numbers give both sides something to use

---

Nobody kicked a ball for Barça this week, and it turned out to be a good week for reading about them. The last match was the 3-0 win over Real Sociedad on 19 December <!-- RF last_finished -->, the next is the derby at Espanyol on 2 January <!-- RF next[0] -->, and in between the Spanish press did what it does every Christmas, which is sit down and decide whether to trust what it has just watched. The table makes a strong case. Barça have 51 points from 18 league games and lead Real Madrid by eight <!-- RF rows: 51, 43, both 18 -->. They have won 23 of 25 in all competitions <!-- RAW: 25 competitive matches, 23 wins; data.json all_competitions -->.

What the five best pieces really argue about is whether this team can now defend. Ramon Besa thinks it has learned. Nick Batlle thinks better forwards have been covering for it. We ran the numbers on both, and they can each claim a point. The other three take on the midfield, the coach and a scoring record that has stood since 2012 <!-- ART El Periódico: 2011-12 season -->.

---

## Has Flick Taught This Team to Defend?

**"El salto de calidad del Barcelona de Flick"** · El País · Ramon Besa · 25 December 2026
https://elpais.com/deportes/futbol/2026-12-25/el-salto-de-calidad-del-barcelona-de-flick.html

Besa has watched every version of Flick's Barça, and his Christmas Day piece describes the third. The first was fun and fast and always ready to trade punches. The second lost some charm and still won the league. This one, he says, has gained consistency and balance, and he puts one man at the centre of it: "Rodri ha sido capital para mejorar la lectura del juego y recuperar las esencias del fútbol azulgrana personificadas en la figura del medio centro." (Our translation: "Rodri has been vital in improving the reading of the game and recovering the essence of Barça's football, embodied in the figure of the holding midfielder.")

He dates the defensive change to the Atlético match at the Camp Nou, when Koundé came back, Gerard Martín moved to left-back and Eric García settled next to Cubarsí. He also likes how many players can now do two jobs, and has the line of the week on one of them: "Olmo puede ser Olmo y también hacer de Pedri". (Our translation: "Olmo can be Olmo and also play the part of Pedri".)

**The BarcaFutbol number.** The date holds up. Before that Atlético match on 2 December, Barça had conceded 23 goals in 19 games, or 1.21 a match <!-- DP all_comps_before -->. In the six since, starting with Atlético, they have conceded three <!-- DP all_comps_since ga 3, n 6 -->. That is one goal every two games, with three clean sheets in six against five in the 19 before <!-- DP cs 3, 5 -->. Six games is a small sample, and one of them was a cup tie at Zaragoza, so nobody should call it a new era yet. It is still their lowest rate of goals conceded in any month this season.

---

## Who Is Letting Them Get Away With It?

**"Is Barcelona gambling on its defense this winter with the Champions League on the line?"** · Barca Blaugranes · Nick Batlle · 23 December 2026
https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/141704/gambling-on-defense-this-winter-with-the-champions-league-on-the-line

Batlle was in this column last week too, and he is back because he is the one writer who declined to join the party. His argument is that Gordon's arrival for Rashford, along with the departures of Lewandowski and Ferran Torres, gave Flick forwards who press properly, and that their work hides a defence with the same old holes: "Opposing teams still know how to attack Barcelona. There continue to be areas behind the back line to exploit. The trouble for them is that it’s been more difficult getting there."

He gives Flick credit for moving Gerard Martín back to full-back. He disagrees with him about Balde, who he thinks will probably leave this winter, and he fears for far less than he is worth. (Three days later the same site was reporting that Flick has blocked a January exit. <!-- Barca Blaugranes headline 'Flick blocks January exit from Barca for Balde', 26 Dec 18:52 UTC, seen on the site's index -->) And he worries about the numbers in reserve: "there isn’t enough depth defensively, and if another injury bug strikes in the spring, Barça could be in trouble".

**The BarcaFutbol number.** Here is where the good month needs a second look. In LaLiga alone, goals conceded fell from 1.14 a match over the first 14 games to 0.50 over the four since 2 December <!-- DP per_match ga -->. The quality of the chances behind them fell much less. Expected goals against, which adds up how likely each shot was to go in, went from 1.06 a match to 0.96 <!-- DP per_match expectedGoals 1.060, 0.964 -->, and opponents still get two big chances a game, down from two and a half <!-- DP bigChanceCreated 2.0, 2.5 -->. They are shooting more often, too: nine times a match against seven <!-- DP totalShotsOnGoal 9.0, 7.0 -->, though Barça played most of the Real Sociedad game with ten men <!-- red card 38': matches/2026-27/2026-12-19 raw incidents -->.

![Barça in LaLiga per match, first 14 games against the last four: goals conceded 1.14 to 0.50, expected goals against 1.06 to 0.96, big chances against 2.5 to 2.0, shots against 7.0 to 9.0](charts/01-goals-and-chances-against.png)
*Barcelona, LaLiga 2026-27, first 14 matches and the four since 2 December*

So Barça are giving up about a fifth fewer big chances and about a tenth less in expected goals <!-- DP xG -9.1%, big chances -20% -->, while the scoreboard says the defence has improved by more than half <!-- DP ga -56.3% -->. Two of the four opponents, Celta and Málaga, are in the bottom four <!-- RAW standings: Celta 17th, Málaga 20th -->, and four games cannot tell us how much of that gap was good goalkeeping and how much was opponents missing. They do tell us that Batlle is not being a spoilsport. If teams keep getting two big chances a night, a good Champions League side will eventually take both.

---

## Has Anyone Won a Midfield Battle Against Rodri?

**"Barcelona squad rankings: With Lamine Yamal and Pedri out, enter Dani Olmo"** · The Athletic · Pol Ballús · 22 December 2026
https://www.nytimes.com/athletic/7882964/2026/12/22/barcelona-lamine-yamal-dani-olmo-squad-rankings/

Ballús sorts the whole squad into tiers, which is a good way to start an argument at a family lunch. Raphinha, Cubarsí and Fermín are in the top one, Yamal and Pedri keep their places there despite their injuries, and Rodri joins them. Olmo moves up a level, and Koundé moves up two after taking back the right-back spot. Balde and Christensen are told to improve, and the paragraph on Gavi, "a solid rotation option, but looks a long way from the first XI", will hurt anyone who remembers what he was at 18.

The boldest line belongs to Rodri: "He has dominated every single midfield battle over the past month." Ballús adds that he outplayed City's new midfield in the Champions League, against the club he left in the summer.

**The BarcaFutbol number.** Rodri has played six matches since 29 November, 410 minutes in all <!-- DP rodri_month_sum --> . He completed 449 of 467 passes, which is 96 per cent, and won 18 of his 26 duels <!-- DP rodri_month_sum: 18 won + 8 lost -->. The interesting one is City. He won only one of his four duels that night <!-- DP rodri_month Man City 1 won 3 lost -->, which looks like a bad evening until you see that he also recovered the ball 11 times, his most in any of the six <!-- DP ballRecovery: 3,5,7,11,6,4 -->. He was not winning collisions. He was getting to the loose ball. "Every single midfield battle" is a columnist's phrase, and we would not swear to it, but the man barely needs to tackle anyone to run a midfield.

---

## Does This Club Belong to Its Stars or Its Coaches?

**"Monumental Flick"** · La Vanguardia · Santiago Segurola · 26 December 2026
https://www.lavanguardia.com/deportes/20261226/11717479/monumental-flick.html

Segurola published the most ambitious piece of the week late on Saturday night. We think of Barça as the club of Cruyff, Maradona, Ronaldinho and Messi, he writes, and that picture is only half right: "Un puñado de entrenadores han marcado a fuego al equipo y la institución." (Our translation: "A handful of coaches have branded the team and the institution with fire.") His list runs from Helenio Herrera to Cruyff to Guardiola, and now Flick, with Luis Enrique deserving a place he did not stay long enough to claim. What links them is that they all arrived in a crisis.

Then he goes back to the squad Flick inherited in 2024, when Raphinha and Pedri were among the most doubted names in it. His case is that Flick lacked legends, so he made some: he shaped the young ones, Lamine, Cubarsí and Fermín, and he lifted Raphinha and Pedri to the top. He closes on a line any culer who lived through that year will feel: "Quién lo habría sospechado en la fúnebre primavera del 24." (Our translation: "Who would have suspected it in the funereal spring of '24.")

**The BarcaFutbol number.** You cannot measure a coach's place in history, but you can measure one of the players he saved. Raphinha has 24 league goals <!-- DP raphinha laliga_goals -->, a third of everything Barça have scored in the competition <!-- DP share 0.338 of 71 -->. Ten of the 20 teams in LaLiga have scored fewer than he has on his own <!-- DP teams_with_fewer: 10; those teams have played 17 matches -->, and that includes Espanyol, next Saturday's opponents, on 19 <!-- RAW standings Espanyol scoresFor 19 -->. In the summer of 2024 plenty of us would have driven him to the airport. My hand is up.

---

## Can Anyone Stop Them Scoring 121?

**"Més gols ara que l’equip de Xavi"** · El Periódico (Catalan edition) · Marcos López · 21 December 2026
https://www.elperiodico.cat/esports/20261221/mes-gols-ara-l-equip-137697607

López starts from a comparison that ought to be a misprint. Flick's team has 71 league goals after 18 games <!-- RF rows[0] -->, and the side Xavi led to the title in 2022-23 scored 70 in all 38 <!-- ART -->. He calls this one "una màquina que voreja la perfecció" (our translation: "a machine that borders on perfection"), and he notes that it does not seem to mind who is missing: "Amb Lamine al camp. O sense ell. Tant li fa: continua guanyant partits". (Our translation: "With Lamine on the pitch. Or without him. It makes no difference: they keep winning matches".)

That leaves one target. Mourinho's Real Madrid scored 121 in 2011-12, and López points out that even Messi, Suárez and Neymar fell short of it, with 116 in 2016-17 <!-- ART both -->.

**The BarcaFutbol number.** Barça need 51 more goals to reach 122 and beat it, with 20 games to play <!-- DP (122-71)/20 -->. That is 2.55 a match, and they are scoring 3.94 <!-- DP pace_now -->. The fair objection is that they are finishing above their chances, and they are: 71 goals from chances worth about 59 <!-- RF expectedGoals 59.32 -->. So assume the hot streak ends tomorrow and they score only what their chances have been worth, 3.30 a match <!-- DP xg_pm -->. They would still finish on about 137 <!-- DP total_if_rest_at_xg_rate 136.9 -->.

![Barça's cumulative league goals: 71 after 18 matches. At the current 3.94 a match they would reach 150, at 3.30 they would reach 137, and 2.55 a match would take them to 122, one past the record of 121](charts/02-goal-chase.png)
*Barcelona, LaLiga 2026-27, league goals after 18 matches and the pace needed over the last 20*

They have scored three or more in 14 of their 18 league games <!-- DP three_plus -->. The record will probably need an injury crisis or a long run in Europe to survive, and the calendar can supply both.

---

Which leads back to the two writers we started with. Besa is right that something changed on 2 December, and Batlle is right that it has changed less than the scores suggest. My own view, and I may be wrong, is that the league can be won with a defence like this one, because a side scoring almost four a game can afford two big chances at the other end. The Champions League is less forgiving. The 4-2 defeat in Paris in October <!-- RAW 16938793 PSG 4-2 Barça, 20 Oct --> came before the change, and the 2-1 win over City <!-- RAW 16938782 --> is the only European test since. January is the month to find out which writer to believe.

---

*Next: Espanyol v Barça, LaLiga, Saturday 2 January at 21:00 CET (Sunday 3 January, 7am in Sydney) <!-- RF next[0] 2027-01-02T20:00Z -->, then Sporting Gijón v Barça in the Copa del Rey round of 16 on Thursday 7 January at 21:00 CET <!-- RF next[1] 2027-01-07T20:00Z -->.*
