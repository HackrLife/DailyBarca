import json
posts = [
"""🧵 Real Zaragoza 0-3 Barça, Copa del Rey round of 32.

Three goals by the 42nd minute, all headers, all from João Cancelo's deliveries. Then a straight red for Cancelo in the 66th.

One player's evening, start to finish, and Barça are in the last 16.""",
"""How it was won:
→ 66% possession, 667 passes to 333
→ 87 final-third entries to 44
→ 3 big chances, all before half-time, all scored
→ 6 shots on target from 9 shots

Zaragoza had more shots, 14 to 9. Eight came from outside the box and three hit the target.""",
"""The goals:
7' Gabriel Jesus, header (Cancelo cross)
12' Karim Adeyemi, header (Cancelo cross)
42' Gabriel Jesus, header (Cancelo, set piece from the right)

The first two took the same route: worked on the right, switched to the left, crossed into the six-yard area or just beyond it.""",
"""The idea: Cancelo as a left winger, a role reports say Flick first tried him in at Málaga.

In 66 minutes:
→ 3 assists, 3 big chances created
→ 4 key passes
→ 10 crosses, 5 accurate

Barça completed five crosses all night. All five were his. Every big chance Barça made came from him.""",
"""Players:
→ Jesus, rated 8.8: three shots, three on target, two headed goals
→ Eric García, 8.2: eight clearances, 85 of 86 passes
→ Brian Fariñas at right-back: 92 of 94 passes and 113 touches, the most of anyone on the pitch

Joan García made three saves in a clean sheet.""",
"""The caveat. From the 63rd minute to the 87th, the momentum graph was Zaragoza's in every minute, starting just before the red.

Ten of their 14 shots came after half-time, eight of them from the 66th minute on. Barça made no big chance after the break and completed one cross.

At 0-3, ten men held it.""",
"""Next: Barça v Real Sociedad, LaLiga, Saturday 19 Dec, 21:00 CET. The Copa last-16 draw is on Friday.

Reports say a Copa red card is served in the Copa, so Cancelo should be available on Saturday; the length of the ban is still for the competition committee. #CopaDelRey #LaLiga""",
]
for i, p in enumerate(posts, 1):
    print(i, len(p))
json.dump(posts, open('thread-posts.json', 'w'), ensure_ascii=False, indent=1)
