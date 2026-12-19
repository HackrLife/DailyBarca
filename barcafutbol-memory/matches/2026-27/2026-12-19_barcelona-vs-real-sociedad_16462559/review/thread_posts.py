import json
posts = [
"""🧵 Barcelona 3-0 Real Sociedad.

Two goals in the first five minutes, a red card in the 38th, then 52 minutes plus stoppage time with ten men in which Barça still had 59% of the ball after the break.

The night belonged to Rodri: 104 of 108 passes completed, 120 touches and a perfect 10 match rating.""",
"""Act one, eleven against eleven:

→ 1' Raphinha, from Rodri's pass (0.86 xG)
→ 5' Raphinha, direct free kick (0.04 xG)

Before the red card Barça had 11 shots worth 2.26 xG; La Real had 4 worth 0.42.

Adeyemi alone took 4 shots worth 1.12 xG in the first half and did not score.""",
"""38': Gerard Martín sent off after a VAR review.

Second half, ten v eleven:
→ possession 59% v 41%
→ passes 372 v 256
→ shots 5 v 5
→ xG 0.32 v 0.38

Flick's side kept the ball rather than retreating, though La Real got into the final third more often: 29 entries to 18.""",
"""51': João Cancelo, on at half-time for Adeyemi, made it 3-0 from Raphinha's pass.

The shot was worth 0.02 xG. Of Barça's three goals, two came from chances worth 0.04 xG or less.

Álex Remiro finished on -1.08 goals prevented: three conceded from 1.92 xG on target.""",
"""The players:

Rodri → 104/108 passes, 10/11 long balls, 3 key passes, 0.79 xA, the assist for the opener
Raphinha → 2 goals, 1 assist, 8.7 in 72 minutes
Cubarsí → 74/75 passes, 6 clearances, 7.8
Livaković → 3 saves in 27 minutes after Joan García went off injured""",
"""The caveat: La Real had the better of the last quarter of an hour, with 4 shots to 1 from the 76th minute.

Sučić's 78th-minute chance (0.21 xG) was saved by Livaković, and Yangel Herrera hit the post in stoppage time.

And the bill: Gerard Martín's red, Joan García's injury, with Lamine Yamal and Frenkie de Jong already out.""",
"""Barça finish 2026 on 51 points from 18 league games, 17 of them wins, 11 clear of Real Madrid, who have a game in hand.

Next: Espanyol v Barça on 2 January, then Sporting Gijón away in the Copa del Rey round of 16 on 6 January.

#LaLiga""",
]
for i,p in enumerate(posts,1): print(i,len(p))
json.dump(posts, open('thread-posts.json','w'), ensure_ascii=False, indent=1)
