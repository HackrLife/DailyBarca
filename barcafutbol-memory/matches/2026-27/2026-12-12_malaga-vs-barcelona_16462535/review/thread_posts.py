import json
posts = [
"""🧵 Málaga 0-6 Barça. The scoreline says rout; the shot data agrees, with one footnote.

Barça: 4.41 xG, 21 shots, 12 on target, seven big chances and six of them scored. Málaga: 1.00 xG, two shots on target, three big chances and none taken.

Eleven points clear at the top after 17 games. Real Madrid have played 16.""",
"""How it was won:
→ 80% possession, 897 passes to 214
→ 41 touches in Málaga's box to 14
→ 2.38 xG to 0.29 before half-time, 0-3 at the break
→ Herrero made five saves and still finished on -1.82 goals prevented

Six goals from 4.41 xG is finishing above the chances. But the chances were there all night.""",
"""The goals:
15' Fermín (Raphinha), 0.55 xG
33' Fermín header (Gerard Martín), 0.52 xG
45+4' Raphinha penalty, 0.79 xG
76' Gabriel Jesus (Cancelo), 0.38 xG
80' Gabriel Jesus (Adeyemi), 0.30 xG
85' Adeyemi (Balde), 0.30 xG

All six from inside the box.""",
"""The 58th minute changed the second half. Flick sent on Jesus, Cancelo and Balde together.

Those three then produced two goals and two assists in 32 minutes. Jesus had four shots and 0.91 xG. Balde completed six of eight dribbles. Cancelo had three key passes.

The game was already decided, but that is what depth looks like.""",
"""Player of the match: Karim Adeyemi, rated 9.6.
→ 1 goal, 1 assist
→ 5 key passes, 0.52 xA
→ 6 of 9 dribbles completed
→ 8 progressive carries

On the other flank, Gerard Martín made 6 key passes and the assist for Fermín's second. Fermín: two goals from five shots and 1.22 xG in 58 minutes.""",
"""The footnote: between the 63rd and 78th minutes Málaga created 0.71 of their 1.00 xG. Niño hit the post with a 0.56 chance at 0-3.

Joan García made two saves and finished on +0.41 goals prevented. Málaga also made 26 tackles to Barça's 15.

At 0-3 it cost nothing. Against a better side, that spell probably costs a goal.""",
"""Next: Real Zaragoza v Barça, Copa del Rey, Tuesday 15 Dec, 21:00 CET.

Then Real Sociedad at home in LaLiga on 19 Dec.

Lamine, Pedri, De Jong and Christensen all missed it, and the bench still had a hand in three of the six goals. #LaLiga #CopaDelRey""",
]
for i,p in enumerate(posts,1): print(i,len(p))
json.dump(posts, open('thread-posts.json','w'), ensure_ascii=False, indent=1)
