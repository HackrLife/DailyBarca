# The Week Barça Answered the Big-Team Question: The Five Best Reads

**Standfirst:** Manchester City beaten, Málaga swept aside, and an October doubt put on trial. The week's best Barça writing, from an analytics column to a City fan's lament, read and tested against the numbers

---

It started in Paris, in October. Barça lost <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json items[0].lastMatches[id=16938793] homeScore/awayScore -->4-2 to PSG, and <!-- src: same file, lastMatches startTimestamp 16938793 (20 Oct) to 16421080 (25 Oct), derived 5 days -->five days later Real Madrid won <!-- src: same file, lastMatches[id=16421080] homeScore/awayScore -->2-1 at our place. From then on, every good night came with an asterisk. Yes, but against whom?

This week the asterisk had to face Manchester City. No Lamine, no Pedri, no De Jong <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].lineups.home.missingPlayers (Lamine Yamal, Pedri, Frenkie de Jong: missing) -->, and still Barça won <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/meta.json items[0].homeScore/awayScore -->2-1. Then Flick picked the same eleven again at La Rosaleda, and Barça won <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json items[0].homeScore/awayScore -->6-0. Fermín scored <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].lineups.away.players[5].statistics.goals -->two, and Gabriel Jesus came off the bench and scored <!-- src: same, lineups.away.players[14].statistics.goals -->two more.

Two wins, one question.

The press spent the week arguing about what City proved. Here are the five pieces that argued it best, and the numbers that test each one.

---

## The Question Asked Before Kick-Off

**"Drawbacks for every Champions League favorite: From Arsenal to Barcelona and PSG"** — ESPN — Ryan O'Hanlon — 8 December 2026
https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern

O'Hanlon goes through the Champions League contenders and gives each one a single weakness. Barça's comes as a question in the heading of its section: does it work against good teams? He takes the attack seriously. The piece projects Barça's scoring rate over a full league season and sets it beside the best totals in the Big Five leagues. He accepts that a leaky defence is a fair price for that against ordinary opponents, where the gap in talent covers the risk.

The trouble starts when the talent evens out. The piece cites the record against PSG, Real Madrid and Atlético, and says that in two of those games Barça were not unlucky but "outplayed". His sentence on the trade-off is the one to keep: "The trade-offs certainly seem worth it when you're the better team, but it's less clear once the talent starts to even out." Then he leaves it hanging, which is the honest thing to do on the day of the City match: "Were those matches just a blip or a sign of an inherent weakness to Barça's lopsided approach?" <!-- quote: sweep.md #1, https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern -->

It is the best piece on this list because it asks the question the week then had to answer.

**The BarcaFutbol number.** Take the four opponents that count as elite this season: PSG, Real Madrid, Atlético and City. Barça have now played them <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json items[0].lastMatches (ids 16938793, 16421080, 16421101, 16462558, 16938782); count derived in datapoints.py -->5 times. They won <!-- src: derived from the same 5 lastMatches -->3 and lost <!-- src: derived from the same 5 lastMatches -->2. Goals: <!-- src: derived, sum of the same 5 lastMatches scores -->9 scored, <!-- src: derived, sum of the same 5 lastMatches scores -->9 conceded. All <!-- src: derived, winning margins [1,1,1] -->three wins were by a single goal.

On Tuesday Barça had <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].statistics[ALL].expectedGoals.home -->1.34 expected goals to City's <!-- src: same, expectedGoals.away -->0.82 and <!-- src: same, statistics[ALL].totalShotsOnGoal.home -->16 shots to <!-- src: same, totalShotsOnGoal.away -->8. That is a better team, not a lucky one. But City hit the woodwork <!-- src: same, statistics[ALL].hitWoodwork.away -->twice. For now the answer to O'Hanlon's question leans towards blip. Over a season, a goal difference of zero against the best is a warning, not a reply.

---

## Won on the Ground, Lost in the Air

**"Barcelona vs Manchester City: The tactics board - Flick's left-side plan and Raphinha's strike sink Maresca"** — GOAL — Moataz Elgammal — published after the match (exact date not shown on the page)
https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc

The most useful match analysis of the week, because it draws the shapes instead of describing the mood. Elgammal's Barça is lopsided by design. Rodri and Olmo sat at the base, Fermín played as the No. 10, Raphinha went up front, and the two full-backs did different jobs. Koundé held his position on the right. Gerard Martín pushed up on the left, and that flank became the main way into City's half.

The piece is just as clear about City. Most of their danger came from dead balls, including the equaliser, and Maresca's changes after the break made them a better side. Elgammal is not writing a victory lap. His verdict is balanced. Barça "were the better team for long spells despite missing three key players, and García's saves outweighed his part in the equaliser." And his summary works as a headline in its own right: "Barcelona won the ground battle and City won the air." <!-- quote: sweep.md #3, https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc -->

**The BarcaFutbol number.** His summary checks out, and the air was the bigger gap. On the ground Barça won <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].statistics[ALL].groundDuelsPercentage.home (44/85) -->44 of <!-- src: same -->85 duels, a narrow edge. In the air they won <!-- src: same, statistics[ALL].aerialDuelsPercentage.home (2/10) -->2 of <!-- src: same -->10, a rout.

The left-side plan is harder to see in the numbers. Against City, Martín made <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].lineups.home.players[4].statistics.keyPass (absent = 0) -->0 key passes and attempted <!-- src: same, players[4].statistics.totalCross -->0 crosses. He won <!-- src: same, players[4].statistics.duelWon -->8 duels, which is a defender's night. His push forward pulled City across and made space for others. Duel and pass counts cannot measure that. Four days later, against a side that let him run, he made <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].lineups.away.players[4].statistics.keyPass -->6 key passes, the most on the pitch, and set up Fermín's headed second goal <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].incidents[goal 33', assist1 Gerard Martín]; shotmap-momentum-averagePositions-bestPlayers.json shotmap[33', bodyPart head] -->. The plan was there both nights. Only one of them was easy to count.

---

## Fermín and Olmo, Together at Last

**"Fermín y Olmo callan bocas y dan la razón a Flick"** — Mundo Deportivo — Fernando Polo — 9 December 2026
https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html

Barça's midfield debate has often been framed as either-or: Fermín or Olmo, never both. Polo's contracrónica argues that Flick has settled it. On Tuesday he started them together. Olmo dropped deeper to sit beside Rodri and Fermín played just behind Raphinha. Polo reports that Flick tried the pairing in the final training session, liked it, and kept faith with it ahead of a Gavi in good form.

His case rests on Olmo, whose technique, Polo argues, let him play as an interior from deeper than usual without losing his effect on the game. Polo frames the result as a reality check for the doubters. When the demands are highest, he writes, "todos los jugadores de calidad, y a estos dos les sobra, son importantes cuando la exigencia es total". In other words, quality players matter most when the stakes are highest, and these two have quality to spare. His conclusion is blunt: "Conclusión final: Olmo y Fermín son compatibles juntos y Flick la clavó al ponerlo en práctica." <!-- quote: sweep.md #4, https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html --> Flick got it right.

**The BarcaFutbol number.** Against City the pairing produced both goals. Fermín scored the first and made <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].lineups.home.players[5].statistics.keyPass -->3 key passes. Olmo laid on Raphinha's winner and created <!-- src: same, lineups.home.players[7].statistics.bigChanceCreated -->2 big chances.

Then came the second test. Flick started all <!-- src: derived in datapoints.py: City XI (statistics.json lineups.home substitute=False) vs Málaga XI (statistics-incidents-lineups.json lineups.away substitute=False), overlap 11/11 -->11 again at Málaga, and the two were even better. Fermín scored <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].lineups.away.players[5].statistics.goals -->twice in <!-- src: same, players[5].statistics.minutesPlayed -->58 minutes from <!-- src: same, players[5].statistics.totalShots -->5 shots worth <!-- src: same, players[5].statistics.expectedGoals 1.216 -->1.22 expected goals. Olmo had <!-- src: same, lineups.away.players[7].statistics.touches -->141 touches, more than anyone on the pitch, and completed <!-- src: same, players[7].statistics.accuratePass -->113 of <!-- src: same, players[7].statistics.totalPass -->116 passes.

The audit: Málaga are bottom of the table and still without a league win after <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json standings.tables[0].rows[Málaga CF].matches (post-match: 16 played, 0 wins) -->16 games. Saturday doesn't prove Polo right. City does. Saturday only shows the pairing was no one-off. And the cost of it has a name. Gavi, the player Polo says was left out in good form, got <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].lineups.away.players[15].statistics.minutesPlayed -->16 minutes at Málaga, coming on for Raphinha. A coach who has found his midfield does not rotate it lightly, which is exactly the worry of the next piece.

---

## Good, Not Yet Excellent

**"Barcelona under Hansi Flick: Europe's most exciting attack and a defence still in progress"** — Barca Blaugranes — Aaditya Shah — 9 December 2026
https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress

Shah zooms out from City to the whole project, and he starts by defending the defence. Given how little the club has spent and how much it relies on La Masia, he says, Flick's back line gets less credit than it deserves. The piece uses league goals-against figures to make the case. Then comes the ledger. On one side, what works: the summer signings (Rodri, Adeyemi, Gordon, Jesus and Cancelo), the attack, and the academy. On the other, what needs work: more rotation to cut the injury count, more caution in the closing minutes, and one specific gap in the squad.

His verdict on the back line is fair: "I think Barca under Flick are still good in defence, but not excellent, which is what we should be striving for." His prescription is just as direct: "Barcelona should have signed a left-footed center-back in the summer when the Julian Alvarez deal didn’t go ahead." <!-- quote: sweep.md #6, https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress --> He never quite explains why a failed move for a striker should have led to a centre-back. Presumably the money was freed up, but he doesn't say so. The point stands anyway.

**The BarcaFutbol number.** Good but not excellent is exactly what the table says. After Málaga, Barça have conceded <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json standings.tables[0].rows[FC Barcelona].scoresAgainst -->18 goals in <!-- src: same, rows[FC Barcelona].matches -->17 league games. Real Madrid have conceded <!-- src: same, rows[Real Madrid].scoresAgainst -->14, and Athletic Club and Espanyol <!-- src: same, rows[Athletic Club].scoresAgainst and rows[Espanyol].scoresAgainst -->16 each, all having played fewer matches.

Even the <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json items[0].homeScore/awayScore -->6-0 had holes. The bottom side created <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].statistics[ALL].bigChanceCreated.home -->3 big chances, missed all <!-- src: same, statistics[ALL].bigChanceMissed.home -->3, hit the woodwork <!-- src: same, statistics[ALL].hitWoodwork.home -->once, and finished on <!-- src: same, statistics[ALL].expectedGoals.home -->1.00 expected goals. A clean sheet, but not a closed door.

On rotation, Flick met Shah halfway. He started the same <!-- src: derived in datapoints.py, XI overlap 11/11 -->eleven <!-- src: derived, City 8 Dec 20:00 UTC to Málaga 12 Dec 17:30 UTC (meta.json startTimestamp, both) -->four days after City, but took Rodri off at half-time <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].incidents[substitution 46', Rodri out]; lineups.away.players[6].statistics.minutesPlayed 45 --> and Fermín, Gordon and Eric García off just before the hour <!-- src: same, incidents[substitution 58', Fermín López, Anthony Gordon, Eric García out] -->. The signings Shah praised then did the rest. Cancelo set up Jesus's first goal, Adeyemi his second, and Balde found Adeyemi for the sixth <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].incidents[goal] assist1: Cancelo (0-4), Adeyemi (0-5), Balde (0-6) -->.

---

## The View From the Other Dressing Room

**"What this Manchester City side isn't stood out against Barcelona"** — Esteemed Kompany (Manchester City fan site, via Yahoo Sports; no individual byline shown) — 10 December 2026
https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html

Every compilation needs one piece written by the people who lost. This one is honest and a little painful. The writer argues that Tuesday showed a gap in technical quality, above all in the first half, when Barça's midfield of Rodri, Olmo and Fermín was simply better on the ball than City's. The conclusion goes beyond one night. Maresca's squad, the piece says, is not built for a possession game: "This City squad isn't built for that." <!-- quote: sweep.md #13, https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html -->

The interesting part is the alternative. City's best spell, the writer notes, came when they stopped trying to out-pass Barça and started pressing and winning duels. Maresca, the piece suggests, should build around that. It is generous to Barça without saying so. And there is an irony in Rodri, a former City midfielder, being one of the three who made the point for him.

**The BarcaFutbol number.** Split the match at half-time and the writer's two halves appear. In the first, Barça had <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json items[0].statistics[1ST].totalShotsOnGoal.home -->10 shots to City's <!-- src: same, [1ST].totalShotsOnGoal.away -->2, and <!-- src: same, [1ST].expectedGoals.home -->0.79 expected goals to <!-- src: same, [1ST].expectedGoals.away -->0.13. In the second, the shots were level at <!-- src: same, [2ND].totalShotsOnGoal.home and .away -->6 each, City edged the expected goals <!-- src: same, [2ND].expectedGoals.away -->0.69 to <!-- src: same, [2ND].expectedGoals.home -->0.55, and they won <!-- src: same, [2ND].duelWonPercent.away -->54% of the duels.

Look at what did not change: possession. Barça had <!-- src: same, [1ST].ballPossession.home -->58% before the break and <!-- src: same, [2ND].ballPossession.home -->57% after it. City got back into the game without getting more of the ball. They did it by contesting it, which is exactly the writer's point.

So the City writer is right about his own team. The worry for us is the second half. City were the better side after the break, and the one moment that decided the night still belonged to Olmo and Raphinha <!-- src: matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json items[0].incidents[goal 78', Raphinha, assist1 Dani Olmo, 2-1] -->.

---

Which brings us back to Paris. The asterisk has not gone away. It has shrunk. <!-- src: derived in datapoints.py from team-2817-postmatch-noSquad.json lastMatches (5 matches v PSG, Real Madrid, Atlético x2, City) -->Five games against the best, level on goals <!-- src: derived, 9-9 -->, and the last <!-- src: derived, the three most recent of the five (8 Nov, 2 Dec, 8 Dec) all won -->three of them won. My reading, and I may be wrong, is that the October nights were a team still learning to manage games, and this week was a team that has learned. The knockout rounds will tell us. For now, Lamine is still out <!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json items[0].lineups.away.missingPlayers (Lamine Yamal: missing) -->, and Barça are still winning.

---

*Next: Real Zaragoza v Barça, Copa del Rey, Tuesday night in Zaragoza (Wednesday morning in Sydney).<!-- src: matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json items[0].nextMatches[0] (15 Dec 20:00 UTC = 16 Dec 07:00 Sydney) -->*
