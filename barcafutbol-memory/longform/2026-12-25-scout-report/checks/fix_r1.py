t=open('draft.md').read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a); t=t.replace(a,b)
r("The best passer among them is 23, plays in Amsterdam and has already been linked with Barça, denied by Ajax and asked about it in a mixed zone. The numbers explain the interest, and also the doubts.","The one who does it most is 23 and plays in Amsterdam. He has been linked with Barça, a link Ajax deny and he knows nothing about. The numbers show why he fits, and why we would wait.")
i=t.index("One match is not a crisis"); j=t.index("So this fortnight's scout report")
t=t[:i]+"""One match is not a crisis, and Barça go into it eight points clear. It does draw attention to how few left feet Flick has at the back. Martín is the only left-footer listed at centre-back in the first-team squad, and he is also, much of the time, the left-back. He played there against Atlético and Manchester City this month, with two right-footers, Pau Cubarsí and Eric García, in the middle. [Our profile of him](https://www.barcafutbol.com/gerard-martin-profile-cornella-flick-left-side/) set out how well he does both jobs. He cannot do them at the same time. <!-- src: raw/team-2817-squad.json; standings 51 v 43; lineups 16462558 and 16938782: Koundé, Cubarsí, Eric García, Gerard Martín -->

"""+t[j:]
r("the angle of the first pass decides whether","the angle of the first pass helps decide whether")
r(", and not all of them in the middle: he was at left-back on the night he was sent off. He is the cover for one position and the starter in another, which is a tidy arrangement until he is suspended.",", shared between the two positions. Christensen, the fourth senior option and another right-footer, is injured and expected back in January.")
i=t.index("Fifteen of those we checked are"); j=t.index("![Funnel from")
t=t[:i]+"""We then checked every one of them for foot and age. Forty-two are left-footed or two-footed and under 25, and six made the shortlist. <!-- src: pools 43+85+181=309; leftFootedU25=42; raw profiles 89+93+142 -->

"""+t[j:]
i=t.index("Two limits belong here."); j=t.index("Within the group, he stands out quickly.")
t=t[:i]+"""One limit belongs here. We did not search Spain, England or Italy, where the players are better known and priced accordingly. The claim is that Baas is the best fit in this group, which is a smaller claim than the best in Europe. <!-- src: scrape-log Screen -->

"""+t[j:]
r("Funnel from 309 centre-backs to 15 left- or two-footed players under 25, a shortlist of five and one pick","Funnel from 309 centre-backs to 42 left- or two-footed players under 25, a shortlist of six and one pick")
r("That gave us 309.","That gave us 309. The Dutch, German and French figures were taken on 23 December and the others on 9 and 10 December, so the smaller leagues are a round or two behind.")
r("The versatility will appeal to Flick, who has made a habit of it. Baas sounds less sure. \"You also shouldn't","Flick already uses Martín and Eric García in more than one role, so the versatility would not be wasted. Baas has mixed feelings about the label. \"You also shouldn't")
r("He added that he thinks everyone knows what his position is, which is what players say when they are not certain everyone does.","He added that he does not feel that is happening to him, and that everyone knows what his position is.")
r("up passes whether or not he is any good at them.","up passes almost by default.")
r("The team explains part of it, then, and the player explains the rest.","The team explains part of it, then, though his spells at left-back and in midfield will account for some of the gap as well.")
r("*Three afternoons against teams that sat deep account for much of the total. Eredivisie 2026/27.*","*Three home matches account for more than half of the total. Eredivisie 2026/27.*")
r("Barça play a great many matches that look like Ajax against Willem II, and somebody has to be good at them. A centre-back who can complete 77 passes in the opposition half without getting bored is doing a job Flick needs done most weekends.","Barça also spend most weekends in the other team's half, and Cubarsí's 37.5 passes there show how much of the work falls to the centre-backs. A defender who completes 77 of them in one evening has at least shown he does not get bored.")
r("40% of his touches come in the opposition half","40% of the points on his season map are in the opposition half")
i=t.index("A few figures should interest"); j=t.index("What he would not be is")
t=t[:i]+"""He is also a busier ball-winner than either of them. He recovers the ball 5.24 times per 90, nearly twice as often as Martín or Cubarsí, and wins 63.0% of his duels on the ground, against 55.3% for Martín and 51.2% for Cubarsí. None of that proves he can defend a high line at the Camp Nou with all that grass behind it, and nothing in the Eredivisie would. <!-- src: shortlist recoveries, groundDuelPct -->

"""+t[j:]
r("One good evening in Rotterdam","One good afternoon in Rotterdam")
r("He sits in the bottom half of Eredivisie centre-backs for clearances, interceptions and how often he is dribbled past, though a defender whose team has the ball gets fewer chances to defend.","He sits in the bottom half of Eredivisie centre-backs for clearances and interceptions, and a defender whose team has the ball does get fewer chances at both. He is also in the bottom half for how often he is dribbled past, and possession is no excuse there.")
r("The long passing is harder to excuse. He completes 1.29 long balls per 90, 42nd of the 43, and a team with Raphinha and Lamine Yamal to run behind a defence would like somebody at the back who can find them in one kick.","The long passing is the clearest gap. He completes 1.29 long balls per 90, 42nd of the 43. Martín manages only 1.07, so a second left foot would not bring a longer range with it, and Cubarsí would still be the one to ask.")
r("Barça have had enough experience of hamstrings this year to treat that as more than a footnote.","Anybody thinking of buying a defender would want both.")
r("He is a better defender than Baas on this evidence and a much less adventurous passer","He wins more of his duels than Baas, on the ground and in the air, and is a much less adventurous passer")
r("as [Dutch outlets reported]","as [FCUpdate recalled last week]")
r("Barça would be paying for four months of a new role, with a sore hamstring attached.","Barça would be paying for four months of new numbers, with a sore hamstring attached.")
r("When Laporta was asked about the position this month, he pointed at the academy and said Sergi Mallans can do well as a left-sided centre-back,","When Laporta was asked about the position this month, he praised Martín and Cubarsí, ran through the other defenders and added that Sergi Mallans can do well as a left-sided centre-back,")
r("The passing is good enough for this team today, the recovery work is better than what we have, and he would give Flick a second left foot without disturbing the first. The reasons to wait are the step up, which has gone badly twice, and a sample in which three generous opponents do a lot of the lifting.","The passing is the best we found on a left foot, he wins the ball back often, and he would let Flick pick a left-footed centre-back and Martín in the same team. The reasons to wait are two European campaigns in which his ratings fell, and a sample in which three home matches do a lot of the lifting.")
r("Cubarsí completes 37.6 passes per 90 minutes in the opposition half and Martín 32.3,","Cubarsí completes 37.5 passes per 90 minutes in the opposition half and Martín 32.2,")
r("The coach is now Míchel, formerly of Girona, who","The coach is now Míchel, who")
r("against 43 Eredivisie centre-backs, very high","among 43 Eredivisie centre-backs, very high")
r("long passing against 43 Eredivisie centre-backs","long passing among 43 Eredivisie centre-backs")
r("Against the other centre-backs in his own league, the passing","Among the 43 regular centre-backs in his own league, the passing")
r("first of 43 for passes, for passes in the opposition half,","first for passes attempted, for completed passes in the opposition half,")
r("*League figures for 2026/27, against centre-backs","*League figures for 2026/27, among centre-backs")
r("Within the group, he stands out quickly. Youri Baas completes","Within the group, one name stands out quickly. Youri Baas completes")
i=t.index("Castello Lukeba of RB Leipzig is the established name"); j=t.index("![Table comparing")
t=t[:i]+"""Ruud Nijstad deserves his own paragraph, and may well deserve his own report. He is 18, left-footed, 195cm and already a regular at FC Twente, and he is second to Baas among the 42 for passes in the opposition half, with 32.6 per 90. He has been dribbled past once in 1,125 league minutes. He too has been linked with Barça, by [Relevo as reported in FCUpdate](https://www.fcupdate.nl/voetbalnieuws/2026/11/fc-barcelona-krijgt-concurrentie-gevecht-ruud-nijstad), whose analysis worried about his heading and about the space behind him. The heading we can confirm: he wins 40.7% in the air, a modest return on all that height. He is also out with a knee injury and expected back in January, and his estimated value of €21m is higher than Baas's. He turns 19 next month, which leaves him five years to become the better buy. <!-- src: raw/player-1890313; sweep 38 -->

Castello Lukeba of RB Leipzig is the established name, valued at an estimated €49m, and he plays far fewer passes in the opposition half at 20.9 per 90. Isaak Touré, 206cm tall, wins 78.3% of his aerial duels for Lorient and creates nearly as much as Baas, on only 609 minutes. Ahmetcan Kaplan of NEC wins 69.6% of his duels on the ground and 66.7% in the air, and at 794 minutes he also needs a longer season behind him. <!-- src: shortlist -->

"""+t[j:]
r("Table comparing Baas, Touré, Zabransky, Willemsen and Lukeba on","Table comparing Baas, Nijstad, Kaplan, Zabransky, Touré and Lukeba on")
r("The one we will come back to is Valentin Zabransky of RB Salzburg. He is 19,","The purest defender of the six is Valentin Zabransky of RB Salzburg. He is 19,")
r("Scatter of 15 left- or two-footed","Scatter of 42 left- or two-footed")
i=t.index("*Nobody else in the group"); j=t.index("## Would Ajax sell him")
t=t[:i]+"""*Only Nijstad gets close to him, and he is valued higher. Estimated values, December 2026.*

"""+t[j:]
open('draft.md','w').write(t)
b=open('chart-lib/build.py').read()
for x,y in [("THE STEP UP HAS HURT HIM BEFORE","LOWER MARKS IN EUROPE"),("A DIFFERENT PLAYER SINCE AUGUST","FURTHER UP THE PITCH SINCE AUGUST"),("WHAT A CENTRE-BACK IS SUPPOSED TO DO","THE OTHER HALF OF THE JOB"),("FIVE LEFT FEET","THE SIX ON THE SHORTLIST"),("The shortlist side by side","Left- and two-footed centre-backs side by side"),("Every league touch location this season","Season heatmap points in the league"),("season touch maps","season heatmaps"),("('Passes','passes_p90'","('Passes\\nattempted','passes_p90'"),("'charts/06-positions.png'","'charts/06-positions.png'")]:
    assert x in b,x; b=b.replace(x,y)
b=b.replace("ncol=4,fontsize=9); footer(fig)","ncol=4,fontsize=9); fig.text(.5,.035,'The axis starts at 5.0',ha='center',fontsize=9,color=DIM); footer(fig)")
open('chart-lib/build.py','w').write(b)
